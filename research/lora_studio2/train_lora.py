#!/usr/bin/env python3
"""MACCI LoRA Studio 2.0 — configurable LoRA trainer (Module 5).

Founder: Nang Htike Aung (MACCI — Myanmar AI Cultural Contribution Initiative).

Diffusers + PEFT LoRA training for two base families:
  * flux  — FLUX.1-schnell (primary, Apache-2.0; flow matching, optional 4-bit NF4
            transformer so it fits a Kaggle/Colab T4 16GB, as in the MACCI v3 run)
  * sdxl  — Stable Diffusion XL 1.0 (fallback, OpenRAIL++-M; epsilon/v-prediction)

Text encoders stay frozen (VRAM); only the denoiser (FLUX transformer / SDXL UNet)
carries LoRA adapters. Everything is driven by training_config.yaml with CLI overrides:

    python train_lora.py --config training_config.yaml --dry-run
    python train_lora.py --config training_config.yaml --rank 32 --learning-rate 1e-4
    python train_lora.py --config training_config.yaml --resume latest

--dry-run validates the config and dataset and prints the resolved plan without
importing torch or loading any model. Heavy imports are lazy for that reason.

Licence gate: the MACCI clothing set is majority CC BY-SA and the LoRA licence
decision is pending. This script never uploads or publishes weights; checkpoints
stay in the local output directory.
"""

from __future__ import annotations

import argparse
import copy
import json
import logging
import math
import os
import random
import shutil
import sys
import time
from pathlib import Path

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

DEFAULTS = {
    "run": {"name": "macci_lora_run", "seed": 42, "output_dir": "./runs/macci_lora_run"},
    "model": {
        "family": "flux",
        "base_model": "unsloth/FLUX.1-schnell",
        "revision": None,
        "quantization": "nf4",
        "train_text_encoder": False,
    },
    "data": {
        "train_dir": "../lora/clothing",
        "manifest_csv": None,
        "trigger_token": "macci_myanmar_clothing",
        "resolution": 512,
        "center_crop": True,
        "random_flip": False,
        "caption_dropout": 0.0,
        "shuffle_captions": False,
        "num_workers": 2,
    },
    "lora": {
        "rank": 16,
        "alpha": 16,
        "dropout": 0.0,
        "target_modules": ["to_q", "to_k", "to_v", "to_out.0"],
    },
    "training": {
        "epochs": 8,
        "max_train_steps": 0,
        "train_batch_size": 1,
        "gradient_accumulation_steps": 4,
        "learning_rate": 5e-5,
        "lr_scheduler": "cosine",
        "lr_warmup_steps": 20,
        "optimizer": "adamw8bit",
        "adam_beta1": 0.9,
        "adam_beta2": 0.999,
        "adam_weight_decay": 0.01,
        "adam_epsilon": 1e-8,
        "max_grad_norm": 1.0,
        "mixed_precision": "auto",
        "gradient_checkpointing": True,
        "enable_xformers": False,
        "snr_gamma": None,
        "weighting_scheme": "logit_normal",
        "logit_mean": 0.0,
        "logit_std": 1.0,
        "mode_scale": 1.29,
        "max_sequence_length": 512,
    },
    "checkpointing": {
        "save_every_epochs": 1,
        "save_final": True,
        "resume_from_checkpoint": None,
        "keep_last_checkpoints": 0,
    },
    "logging": {"log_every_steps": 10, "log_with": "none"},
}


# --------------------------------------------------------------------------- config
def deep_merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = deep_merge(out[key], value)
        elif value is not None or key not in out:
            out[key] = value
    return out


def load_config(path: str | None) -> dict:
    cfg = copy.deepcopy(DEFAULTS)
    if path:
        try:
            import yaml
        except ImportError as exc:  # pragma: no cover
            raise SystemExit("PyYAML is required to read --config: pip install PyYAML") from exc
        with open(path, encoding="utf-8") as fh:
            cfg = deep_merge(cfg, yaml.safe_load(fh) or {})
    return cfg


def apply_cli_overrides(cfg: dict, args: argparse.Namespace) -> dict:
    mapping = {
        "family": ("model", "family"),
        "base_model": ("model", "base_model"),
        "quantization": ("model", "quantization"),
        "train_dir": ("data", "train_dir"),
        "trigger_token": ("data", "trigger_token"),
        "resolution": ("data", "resolution"),
        "rank": ("lora", "rank"),
        "alpha": ("lora", "alpha"),
        "epochs": ("training", "epochs"),
        "max_train_steps": ("training", "max_train_steps"),
        "learning_rate": ("training", "learning_rate"),
        "train_batch_size": ("training", "train_batch_size"),
        "gradient_accumulation_steps": ("training", "gradient_accumulation_steps"),
        "mixed_precision": ("training", "mixed_precision"),
        "seed": ("run", "seed"),
        "output_dir": ("run", "output_dir"),
        "run_name": ("run", "name"),
        "resume": ("checkpointing", "resume_from_checkpoint"),
    }
    for attr, (section, key) in mapping.items():
        value = getattr(args, attr, None)
        if value is not None:
            cfg[section][key] = value
    if args.no_gradient_checkpointing:
        cfg["training"]["gradient_checkpointing"] = False
    return cfg


def validate_config(cfg: dict) -> list[str]:
    errors = []
    if cfg["model"]["family"] not in ("flux", "sdxl"):
        errors.append(f"model.family must be flux|sdxl, got {cfg['model']['family']!r}")
    if cfg["model"]["quantization"] not in ("none", "nf4"):
        errors.append("model.quantization must be none|nf4")
    if cfg["model"].get("train_text_encoder"):
        errors.append("train_text_encoder=true is not supported in Studio 2.0 (frozen encoders by design)")
    if cfg["lora"]["rank"] < 1 or cfg["lora"]["alpha"] < 1:
        errors.append("lora.rank and lora.alpha must be >= 1")
    if cfg["training"]["learning_rate"] <= 0:
        errors.append("training.learning_rate must be > 0")
    if cfg["training"]["mixed_precision"] not in ("auto", "bf16", "fp16", "no"):
        errors.append("training.mixed_precision must be auto|bf16|fp16|no")
    if cfg["data"]["resolution"] % 16 != 0:
        errors.append("data.resolution should be a multiple of 16 (VAE + patch packing)")
    if not Path(cfg["data"]["train_dir"]).is_dir():
        errors.append(f"data.train_dir not found: {cfg['data']['train_dir']}")
    return errors


def scan_dataset(train_dir: str) -> list[tuple[Path, Path]]:
    pairs = []
    for img in sorted(Path(train_dir).iterdir()):
        if img.suffix.lower() in IMAGE_EXTS:
            caption = img.with_suffix(".txt")
            if caption.is_file():
                pairs.append((img, caption))
    return pairs


def plan_steps(cfg: dict, num_images: int) -> dict:
    accum = cfg["training"]["gradient_accumulation_steps"]
    eff_batch = cfg["training"]["train_batch_size"] * accum
    micro_per_epoch = math.ceil(num_images / cfg["training"]["train_batch_size"])
    # Remainder micro-batches carry across epoch boundaries in the training loop.
    total = cfg["training"]["max_train_steps"] or max(
        1, micro_per_epoch * cfg["training"]["epochs"] // accum)
    return {"effective_batch": eff_batch, "micro_batches_per_epoch": micro_per_epoch,
            "optimizer_steps_per_epoch": round(micro_per_epoch / accum, 2),
            "total_optimizer_steps": total}


# --------------------------------------------------------------------------- runtime helpers
def resolve_precision(requested: str) -> tuple[str, "object"]:
    """auto -> bf16 when the GPU supports it, else fp16 on CUDA, else fp32.

    T4 (Turing) has no native BF16, so MACCI's Kaggle route resolves to fp16;
    A100/L4/4090-class cards resolve to bf16. Returns (name, torch dtype).
    """
    import torch

    if requested == "auto":
        if torch.cuda.is_available() and torch.cuda.is_bf16_supported():
            requested = "bf16"
        elif torch.cuda.is_available():
            requested = "fp16"
        else:
            requested = "no"
    dtype = {"bf16": torch.bfloat16, "fp16": torch.float16, "no": torch.float32}[requested]
    return requested, dtype


def seed_everything(seed: int) -> None:
    import numpy as np
    import torch

    random.seed(seed)
    np.random.seed(seed % (2**32))
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def setup_logging(output_dir: Path) -> logging.Logger:
    output_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("macci_lora_studio2")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    for handler in (logging.StreamHandler(sys.stdout),
                    logging.FileHandler(output_dir / "train.log", encoding="utf-8")):
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    return logger


def build_dataset(cfg: dict, pairs):
    import torch
    from PIL import Image
    from torch.utils.data import Dataset
    from torchvision import transforms

    res = cfg["data"]["resolution"]
    trigger = cfg["data"]["trigger_token"]
    dropout = float(cfg["data"]["caption_dropout"])
    flip = bool(cfg["data"]["random_flip"])

    class CaptionDataset(Dataset):
        def __len__(self):
            return len(pairs)

        def __getitem__(self, idx):
            img_path, cap_path = pairs[idx]
            image = Image.open(img_path).convert("RGB")
            if cfg["data"]["center_crop"]:
                image = transforms.CenterCrop(min(image.size))(image)
            image = image.resize((res, res), Image.LANCZOS)
            if flip and random.random() < 0.5:
                image = image.transpose(Image.FLIP_LEFT_RIGHT)
            pixel = transforms.ToTensor()(image) * 2.0 - 1.0
            caption = cap_path.read_text(encoding="utf-8").strip()
            if trigger and trigger not in caption:
                caption = f"{trigger}, {caption}" if caption else trigger
            if dropout and random.random() < dropout:
                caption = trigger or ""
            return {"pixel_values": pixel, "caption": caption}

    def collate(batch):
        return {
            "pixel_values": torch.stack([b["pixel_values"] for b in batch]),
            "captions": [b["caption"] for b in batch],
        }

    return CaptionDataset(), collate


def make_optimizer(cfg: dict, params, logger):
    import torch

    kwargs = dict(
        lr=cfg["training"]["learning_rate"],
        betas=(cfg["training"]["adam_beta1"], cfg["training"]["adam_beta2"]),
        weight_decay=cfg["training"]["adam_weight_decay"],
        eps=cfg["training"]["adam_epsilon"],
    )
    if cfg["training"]["optimizer"] == "adamw8bit":
        try:
            import bitsandbytes as bnb

            return bnb.optim.AdamW8bit(params, **kwargs)
        except Exception as exc:  # noqa: BLE001 - fall back loudly, never silently change LR etc.
            logger.warning("bitsandbytes unavailable (%s); falling back to torch AdamW", exc)
    return torch.optim.AdamW(params, **kwargs)


def add_lora(model, cfg: dict, logger):
    from peft import LoraConfig

    lora_cfg = LoraConfig(
        r=cfg["lora"]["rank"],
        lora_alpha=cfg["lora"]["alpha"],
        lora_dropout=cfg["lora"]["dropout"],
        init_lora_weights="gaussian",
        target_modules=cfg["lora"]["target_modules"],
    )
    model.add_adapter(lora_cfg)
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    logger.info("LoRA rank=%s alpha=%s trainable params=%s", cfg["lora"]["rank"],
                cfg["lora"]["alpha"], f"{trainable:,}")
    return model


def enable_checkpointing(model, cfg: dict) -> None:
    if cfg["training"]["gradient_checkpointing"]:
        try:
            model.enable_gradient_checkpointing(gradient_checkpointing_kwargs={"use_reentrant": False})
        except TypeError:
            model.enable_gradient_checkpointing()
    if cfg["training"].get("enable_xformers"):
        try:
            model.enable_xformers_memory_efficient_attention()
        except Exception:  # noqa: BLE001 - SDPA remains the path
            pass


# --------------------------------------------------------------------------- checkpointing
def save_checkpoint(ckpt_dir: Path, model, optimizer, scheduler, epoch: int,
                    global_step: int, cfg: dict, logger) -> None:
    """Save adapter (raw PEFT state for exact resume) + optimizer/scheduler/RNG state."""
    import torch
    from peft import get_peft_model_state_dict
    from safetensors.torch import save_file

    ckpt_dir.mkdir(parents=True, exist_ok=True)
    state = {k: v.detach().cpu().contiguous() for k, v in get_peft_model_state_dict(model).items()}
    save_file(state, str(ckpt_dir / "adapter_state.safetensors"), metadata={"format": "pt"})
    torch.save({"optimizer": optimizer.state_dict(), "scheduler": scheduler.state_dict(),
                "epoch": epoch, "global_step": global_step,
                "rng": {"python": random.getstate(), "torch": torch.get_rng_state()}},
               ckpt_dir / "training_state.pt")
    (ckpt_dir / "checkpoint.json").write_text(json.dumps(
        {"epoch": epoch, "global_step": global_step, "family": cfg["model"]["family"],
         "base_model": cfg["model"]["base_model"], "rank": cfg["lora"]["rank"],
         "alpha": cfg["lora"]["alpha"], "learning_rate": cfg["training"]["learning_rate"],
         "seed": cfg["run"]["seed"], "saved_at": time.strftime("%Y-%m-%dT%H:%M:%S")},
        indent=2), encoding="utf-8")
    logger.info("saved checkpoint %s (epoch %s, step %s)", ckpt_dir, epoch, global_step)


def export_final(output_dir: Path, model, cfg: dict, logger) -> None:
    """Export in Diffusers load_lora_weights format (pytorch_lora_weights.safetensors)."""
    from peft import get_peft_model_state_dict

    final_dir = output_dir / "final"
    final_dir.mkdir(parents=True, exist_ok=True)
    state = get_peft_model_state_dict(model)
    if cfg["model"]["family"] == "flux":
        from diffusers import FluxPipeline

        FluxPipeline.save_lora_weights(str(final_dir), transformer_lora_layers=state,
                                       safe_serialization=True)
    else:
        from diffusers import StableDiffusionXLPipeline

        StableDiffusionXLPipeline.save_lora_weights(str(final_dir), unet_lora_layers=state,
                                                    safe_serialization=True)
    logger.info("exported final LoRA to %s (local only, not published)", final_dir)


def find_resume_dir(cfg: dict, output_dir: Path) -> Path | None:
    resume = cfg["checkpointing"]["resume_from_checkpoint"]
    if not resume:
        return None
    if resume == "latest":
        ckpts = sorted(output_dir.glob("checkpoint-epoch*"),
                       key=lambda p: int(p.name.rsplit("epoch", 1)[-1]) if p.name.rsplit("epoch", 1)[-1].isdigit() else -1)
        return ckpts[-1] if ckpts else None
    return Path(resume)


def load_resume(ckpt_dir: Path, model, optimizer, scheduler, logger) -> tuple[int, int]:
    import torch
    from peft import set_peft_model_state_dict
    from safetensors.torch import load_file

    set_peft_model_state_dict(model, load_file(str(ckpt_dir / "adapter_state.safetensors")))
    state = torch.load(ckpt_dir / "training_state.pt", map_location="cpu", weights_only=False)
    optimizer.load_state_dict(state["optimizer"])
    scheduler.load_state_dict(state["scheduler"])
    random.setstate(state["rng"]["python"])
    torch.set_rng_state(state["rng"]["torch"])
    logger.info("resumed from %s at epoch %s step %s", ckpt_dir, state["epoch"], state["global_step"])
    return state["epoch"], state["global_step"]


def prune_checkpoints(output_dir: Path, keep: int) -> None:
    if keep <= 0:
        return
    ckpts = sorted(output_dir.glob("checkpoint-epoch*"),
                   key=lambda p: int(p.name.rsplit("epoch", 1)[-1]) if p.name.rsplit("epoch", 1)[-1].isdigit() else -1)
    for old in ckpts[:-keep]:
        shutil.rmtree(old, ignore_errors=True)


# --------------------------------------------------------------------------- FLUX
def train_flux(cfg, pairs, output_dir, logger, precision, dtype):
    import torch
    import torch.nn.functional as F
    from diffusers import (AutoencoderKL, FlowMatchEulerDiscreteScheduler,
                           FluxTransformer2DModel)
    from diffusers.training_utils import compute_density_for_timestep_sampling
    from torch.utils.data import DataLoader
    from transformers import (CLIPTextModel, CLIPTokenizer, T5EncoderModel,
                              T5TokenizerFast)

    base, revision = cfg["model"]["base_model"], cfg["model"]["revision"]
    device = "cuda" if torch.cuda.is_available() else "cpu"

    quant_kwargs = {}
    if cfg["model"]["quantization"] == "nf4":
        from transformers import BitsAndBytesConfig

        quant_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=dtype, bnb_4bit_use_double_quant=True)
    transformer = FluxTransformer2DModel.from_pretrained(
        base, subfolder="transformer", revision=revision, torch_dtype=dtype, **quant_kwargs)
    if cfg["model"]["quantization"] == "nf4":
        from peft import prepare_model_for_kbit_training

        transformer = prepare_model_for_kbit_training(
            transformer, use_gradient_checkpointing=cfg["training"]["gradient_checkpointing"])
    vae = AutoencoderKL.from_pretrained(base, subfolder="vae", revision=revision, torch_dtype=dtype)
    tokenizer = CLIPTokenizer.from_pretrained(base, subfolder="tokenizer", revision=revision)
    tokenizer_2 = T5TokenizerFast.from_pretrained(base, subfolder="tokenizer_2", revision=revision)
    text_encoder = CLIPTextModel.from_pretrained(
        base, subfolder="text_encoder", revision=revision, torch_dtype=dtype)
    text_encoder_2 = T5EncoderModel.from_pretrained(
        base, subfolder="text_encoder_2", revision=revision, torch_dtype=dtype)
    scheduler = FlowMatchEulerDiscreteScheduler.from_pretrained(
        base, subfolder="scheduler", revision=revision)

    for frozen in (vae, text_encoder, text_encoder_2):
        frozen.requires_grad_(False)
        frozen.eval()
    vae.to(device)
    text_encoder.to(device)
    text_encoder_2.to(device)
    if cfg["model"]["quantization"] != "nf4":
        transformer.to(device)
    transformer = add_lora(transformer, cfg, logger)
    enable_checkpointing(transformer, cfg)
    transformer.train()

    def encode_prompts(captions):
        with torch.no_grad():
            clip_ids = tokenizer(captions, padding="max_length", max_length=77,
                                 truncation=True, return_tensors="pt").input_ids.to(device)
            pooled = text_encoder(clip_ids, output_hidden_states=False).pooler_output
            t5_ids = tokenizer_2(captions, padding="max_length",
                                 max_length=cfg["training"]["max_sequence_length"],
                                 truncation=True, return_tensors="pt").input_ids.to(device)
            embeds = text_encoder_2(t5_ids)[0]
        return embeds.to(dtype), pooled.to(dtype)

    def pack_latents(latents):
        b, c, h, w = latents.shape
        latents = latents.view(b, c, h // 2, 2, w // 2, 2)
        latents = latents.permute(0, 2, 4, 1, 3, 5).reshape(b, (h // 2) * (w // 2), c * 4)
        ids = torch.zeros(h // 2, w // 2, 3)
        ids[..., 1] = torch.arange(h // 2)[:, None]
        ids[..., 2] = torch.arange(w // 2)[None, :]
        return latents, ids.reshape((h // 2) * (w // 2), 3).to(device=device, dtype=dtype)

    dataset, collate = build_dataset(cfg, pairs)
    loader = DataLoader(dataset, batch_size=cfg["training"]["train_batch_size"], shuffle=True,
                        collate_fn=collate, num_workers=cfg["data"]["num_workers"],
                        generator=torch.Generator().manual_seed(cfg["run"]["seed"]))
    return _run_loop(cfg, loader, transformer, output_dir, logger, precision,
                     step_fn=lambda batch: _flux_step(
                         batch, cfg, vae, transformer, scheduler, encode_prompts,
                         pack_latents, compute_density_for_timestep_sampling,
                         device, dtype, F, torch))


def _flux_step(batch, cfg, vae, transformer, scheduler, encode_prompts, pack_latents,
               compute_density, device, dtype, F, torch):
    pixels = batch["pixel_values"].to(device=device, dtype=dtype)
    with torch.no_grad():
        latents = vae.encode(pixels).latent_dist.sample()
        latents = (latents - vae.config.shift_factor) * vae.config.scaling_factor
    embeds, pooled = encode_prompts(batch["captions"])
    noise = torch.randn_like(latents)
    bsz = latents.shape[0]
    u = compute_density(
        weighting_scheme=cfg["training"]["weighting_scheme"], batch_size=bsz,
        logit_mean=cfg["training"]["logit_mean"], logit_std=cfg["training"]["logit_std"],
        mode_scale=cfg["training"]["mode_scale"])
    indices = (u * scheduler.config.num_train_timesteps).long().clamp(
        0, scheduler.config.num_train_timesteps - 1)
    timesteps = scheduler.timesteps[indices].to(device)
    sigmas = scheduler.sigmas[indices].to(device=device, dtype=dtype).view(-1, 1, 1, 1)
    noisy = (1.0 - sigmas) * latents + sigmas * noise
    packed, latent_ids = pack_latents(noisy)
    text_ids = torch.zeros(embeds.shape[1], 3, device=device, dtype=dtype)
    guidance = None
    if getattr(transformer.config, "guidance_embeds", False):
        guidance = torch.full((bsz,), 3.5, device=device, dtype=dtype)
    pred = transformer(hidden_states=packed, timestep=timesteps / 1000.0,
                       guidance=guidance, pooled_projections=pooled,
                       encoder_hidden_states=embeds, txt_ids=text_ids,
                       img_ids=latent_ids, return_dict=False)[0]
    # Unpack prediction back to latent shape; flow-matching target is (noise - latents).
    _, c, h, w = latents.shape
    pred = pred.view(bsz, h // 2, w // 2, c, 2, 2).permute(0, 3, 1, 4, 2, 5)
    pred = pred.reshape(bsz, c, h, w)
    return F.mse_loss(pred.float(), (noise - latents).float(), reduction="mean")


# --------------------------------------------------------------------------- SDXL
def train_sdxl(cfg, pairs, output_dir, logger, precision, dtype):
    import torch
    import torch.nn.functional as F
    from diffusers import AutoencoderKL, DDPMScheduler, UNet2DConditionModel
    from torch.utils.data import DataLoader
    from transformers import CLIPTextModel, CLIPTextModelWithProjection, CLIPTokenizer

    base, revision = cfg["model"]["base_model"], cfg["model"]["revision"]
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if cfg["model"]["quantization"] == "nf4":
        logger.warning("nf4 quantisation is a FLUX/T4 path; SDXL UNet loads unquantised "
                       "(set quantization: none to silence). SDXL fits T4 at 512-1024px in fp16.")
    tokenizer = CLIPTokenizer.from_pretrained(base, subfolder="tokenizer", revision=revision)
    tokenizer_2 = CLIPTokenizer.from_pretrained(base, subfolder="tokenizer_2", revision=revision)
    text_encoder = CLIPTextModel.from_pretrained(
        base, subfolder="text_encoder", revision=revision, torch_dtype=dtype)
    text_encoder_2 = CLIPTextModelWithProjection.from_pretrained(
        base, subfolder="text_encoder_2", revision=revision, torch_dtype=dtype)
    vae = AutoencoderKL.from_pretrained(base, subfolder="vae", revision=revision, torch_dtype=dtype)
    unet = UNet2DConditionModel.from_pretrained(
        base, subfolder="unet", revision=revision, torch_dtype=dtype)
    scheduler = DDPMScheduler.from_pretrained(base, subfolder="scheduler", revision=revision)

    for frozen in (vae, text_encoder, text_encoder_2):
        frozen.requires_grad_(False)
        frozen.eval()
        frozen.to(device)
    unet.to(device)
    unet = add_lora(unet, cfg, logger)
    enable_checkpointing(unet, cfg)
    unet.train()

    def encode_prompts(captions):
        with torch.no_grad():
            embeds_list, pooled = [], None
            for tok, enc in ((tokenizer, text_encoder), (tokenizer_2, text_encoder_2)):
                ids = tok(captions, padding="max_length", max_length=tok.model_max_length,
                          truncation=True, return_tensors="pt").input_ids.to(device)
                out = enc(ids, output_hidden_states=True)
                embeds_list.append(out.hidden_states[-2])
                pooled = getattr(out, "text_embeds", pooled)
            embeds = torch.cat(embeds_list, dim=-1)
        return embeds.to(dtype), pooled.to(dtype)

    dataset, collate = build_dataset(cfg, pairs)
    loader = DataLoader(dataset, batch_size=cfg["training"]["train_batch_size"], shuffle=True,
                        collate_fn=collate, num_workers=cfg["data"]["num_workers"],
                        generator=torch.Generator().manual_seed(cfg["run"]["seed"]))
    return _run_loop(cfg, loader, unet, output_dir, logger, precision,
                     step_fn=lambda batch: _sdxl_step(
                         batch, cfg, vae, unet, scheduler, encode_prompts,
                         device, dtype, F, torch))


def _sdxl_step(batch, cfg, vae, unet, scheduler, encode_prompts, device, dtype, F, torch):
    pixels = batch["pixel_values"].to(device=device, dtype=dtype)
    with torch.no_grad():
        latents = vae.encode(pixels).latent_dist.sample() * vae.config.scaling_factor
    embeds, pooled = encode_prompts(batch["captions"])
    noise = torch.randn_like(latents)
    bsz = latents.shape[0]
    timesteps = torch.randint(0, scheduler.config.num_train_timesteps, (bsz,),
                              device=device).long()
    noisy = scheduler.add_noise(latents, noise, timesteps)
    res = cfg["data"]["resolution"]
    time_ids = torch.tensor([[res, res, 0, 0, res, res]] * bsz, device=device, dtype=dtype)
    pred = unet(noisy, timesteps, encoder_hidden_states=embeds,
                added_cond_kwargs={"text_embeds": pooled, "time_ids": time_ids},
                return_dict=False)[0]
    target = scheduler.get_velocity(latents, noise, timesteps) \
        if scheduler.config.prediction_type == "v_prediction" else noise
    if cfg["training"].get("snr_gamma"):
        from diffusers.training_utils import compute_snr

        snr = compute_snr(scheduler, timesteps)
        weights = torch.stack([snr, cfg["training"]["snr_gamma"] * torch.ones_like(snr)],
                              dim=1).min(dim=1)[0] / snr
        loss = F.mse_loss(pred.float(), target.float(), reduction="none")
        return (loss.mean(dim=list(range(1, loss.ndim))) * weights).mean()
    return F.mse_loss(pred.float(), target.float(), reduction="mean")


# --------------------------------------------------------------------------- shared loop
def _run_loop(cfg, loader, model, output_dir, logger, precision, step_fn):
    import torch
    from diffusers.optimization import get_scheduler

    plan = plan_steps(cfg, len(loader.dataset))
    total_steps = plan["total_optimizer_steps"]
    accum = cfg["training"]["gradient_accumulation_steps"]
    params = [p for p in model.parameters() if p.requires_grad]
    optimizer = make_optimizer(cfg, params, logger)
    scheduler = get_scheduler(cfg["training"]["lr_scheduler"], optimizer=optimizer,
                              num_warmup_steps=cfg["training"]["lr_warmup_steps"],
                              num_training_steps=total_steps)

    start_epoch, global_step = 0, 0
    resume_dir = find_resume_dir(cfg, output_dir)
    if resume_dir is not None:
        if not resume_dir.is_dir():
            raise SystemExit(f"resume checkpoint not found: {resume_dir}")
        # checkpoint stores completed-epoch count, which is the next epoch index
        start_epoch, global_step = load_resume(resume_dir, model, optimizer, scheduler, logger)

    writer = None
    if cfg["logging"]["log_with"] == "tensorboard":
        from torch.utils.tensorboard import SummaryWriter

        writer = SummaryWriter(log_dir=str(output_dir / "tensorboard"))

    metrics_path = output_dir / "metrics.jsonl"
    autocast_dtype = {"bf16": torch.bfloat16, "fp16": torch.float16}.get(precision)
    scaler = torch.amp.GradScaler("cuda", enabled=(precision == "fp16"
                                                    and torch.cuda.is_available()))
    logger.info("plan: %s | precision=%s | epochs %s..%s", plan, precision,
                start_epoch, cfg["training"]["epochs"] - 1)
    micro = 0
    done = False
    for epoch in range(start_epoch, cfg["training"]["epochs"]):
        if done:
            break
        running, seen = 0.0, 0
        for batch in loader:
            ctx = (torch.autocast("cuda", dtype=autocast_dtype)
                   if autocast_dtype is not None and torch.cuda.is_available()
                   else _nullcontext())
            with ctx:
                loss = step_fn(batch) / accum
            scaler.scale(loss).backward()
            running += loss.item() * accum
            seen += 1
            micro += 1
            if micro % accum != 0:
                continue
            scaler.unscale_(optimizer)
            torch.nn.utils.clip_grad_norm_(params, cfg["training"]["max_grad_norm"])
            scaler.step(optimizer)
            scaler.update()
            scheduler.step()
            optimizer.zero_grad(set_to_none=True)
            global_step += 1
            if global_step % cfg["logging"]["log_every_steps"] == 0 or global_step == 1:
                record = {"epoch": epoch, "step": global_step, "loss": running / max(seen, 1),
                          "lr": scheduler.get_last_lr()[0], "time": time.time()}
                logger.info("epoch %s step %s/%s loss %.4f lr %.2e", epoch, global_step,
                            total_steps, record["loss"], record["lr"])
                with open(metrics_path, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(record) + "\n")
                if writer:
                    writer.add_scalar("train/loss", record["loss"], global_step)
                    writer.add_scalar("train/lr", record["lr"], global_step)
                running, seen = 0.0, 0
            if global_step >= total_steps:
                done = True
                break
        if (epoch + 1) % cfg["checkpointing"]["save_every_epochs"] == 0 or done:
            save_checkpoint(output_dir / f"checkpoint-epoch{epoch + 1}", model, optimizer,
                            scheduler, epoch + 1, global_step, cfg, logger)
            prune_checkpoints(output_dir, cfg["checkpointing"]["keep_last_checkpoints"])
    if cfg["checkpointing"]["save_final"]:
        export_final(output_dir, model, cfg, logger)
    if writer:
        writer.close()
    logger.info("training finished at step %s; checkpoints in %s (local only)", global_step, output_dir)
    return global_step


class _nullcontext:
    def __enter__(self):
        return None

    def __exit__(self, *exc):
        return False


# --------------------------------------------------------------------------- main
def parse_args(argv=None):
    p = argparse.ArgumentParser(description="MACCI LoRA Studio 2.0 trainer (FLUX schnell / SDXL)")
    p.add_argument("--config", default="training_config.yaml")
    p.add_argument("--dry-run", action="store_true",
                   help="validate config + dataset and print the plan; loads no model")
    p.add_argument("--family", choices=["flux", "sdxl"])
    p.add_argument("--base-model")
    p.add_argument("--quantization", choices=["none", "nf4"])
    p.add_argument("--train-dir")
    p.add_argument("--trigger-token")
    p.add_argument("--resolution", type=int)
    p.add_argument("--rank", type=int)
    p.add_argument("--alpha", type=int)
    p.add_argument("--epochs", type=int)
    p.add_argument("--max-train-steps", type=int)
    p.add_argument("--learning-rate", type=float)
    p.add_argument("--train-batch-size", type=int)
    p.add_argument("--gradient-accumulation-steps", type=int)
    p.add_argument("--mixed-precision", choices=["auto", "bf16", "fp16", "no"])
    p.add_argument("--no-gradient-checkpointing", action="store_true")
    p.add_argument("--seed", type=int)
    p.add_argument("--output-dir")
    p.add_argument("--run-name")
    p.add_argument("--resume", help="'latest' or path to checkpoint-epoch<N>")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    cfg = apply_cli_overrides(load_config(args.config if Path(args.config).is_file() else None), args)
    errors = validate_config(cfg)
    pairs = scan_dataset(cfg["data"]["train_dir"]) if Path(cfg["data"]["train_dir"]).is_dir() else []
    if not pairs:
        errors.append(f"no image+caption pairs found in {cfg['data']['train_dir']}")
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 2

    plan = plan_steps(cfg, len(pairs))
    print(json.dumps({"run": cfg["run"]["name"], "family": cfg["model"]["family"],
                      "base_model": cfg["model"]["base_model"],
                      "quantization": cfg["model"]["quantization"],
                      "images": len(pairs), "trigger": cfg["data"]["trigger_token"],
                      "resolution": cfg["data"]["resolution"],
                      "rank": cfg["lora"]["rank"], "alpha": cfg["lora"]["alpha"],
                      "learning_rate": cfg["training"]["learning_rate"],
                      "epochs": cfg["training"]["epochs"], **plan,
                      "output_dir": cfg["run"]["output_dir"]}, indent=2))
    if args.dry_run:
        print("dry-run OK: config and dataset valid; no model loaded, no training started.")
        return 0

    output_dir = Path(cfg["run"]["output_dir"])
    logger = setup_logging(output_dir)
    try:
        import yaml

        (output_dir / "resolved_config.yaml").write_text(
            yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")
    except ImportError:
        (output_dir / "resolved_config.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    seed_everything(cfg["run"]["seed"])
    precision, dtype = resolve_precision(cfg["training"]["mixed_precision"])
    logger.info("MACCI LoRA Studio 2.0 run %s | family=%s base=%s precision=%s seed=%s",
                cfg["run"]["name"], cfg["model"]["family"], cfg["model"]["base_model"],
                precision, cfg["run"]["seed"])
    logger.info("licence gate: checkpoints stay local; clothing weights are not published "
                "until the CC BY-SA decision is made by Nang Htike Aung.")
    if cfg["model"]["family"] == "flux":
        train_flux(cfg, pairs, output_dir, logger, precision, dtype)
    else:
        train_sdxl(cfg, pairs, output_dir, logger, precision, dtype)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
