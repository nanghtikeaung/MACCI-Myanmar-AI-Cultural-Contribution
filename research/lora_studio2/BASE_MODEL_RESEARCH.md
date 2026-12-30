# MACCI LoRA Studio 2.0 — Module 2: Base Model Research

Founder / creator: **Nang Htike Aung** (MACCI — Myanmar AI Cultural Contribution Initiative)
Date: 2026-12-30 · Status: research + framework only. **No training run was started for this module and no weights are published.**
Dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset · DOI: 10.5281/zenodo.25744373

> **Licence gate (applies to every row below):** the MACCI clothing training set (237 images) is majority
> CC BY-SA (106× CC BY-SA 4.0, 31× 3.0, 19× 2.0 = 156/237). Whether LoRA weights are a derivative work of
> training images is legally unsettled. The clothing LoRA licence decision is **pending** — do not publish
> clothing weights, commercially or otherwise, until Nang Htike Aung decides (options in the existing
> `../lora/README.md`: release full-set LoRA under CC BY-SA with full attribution, or retrain on the
> PD/CC0/CC BY subset only, 81 images). Architecture set (400 images) contains no ShareAlike material.
> This document is not legal advice; verify the licence text attached to the exact weights you download.

## MACCI history that constrains the choice

| Run | Base | Config | Outcome |
|---|---|---|---|
| SDXL LoRA (2026-12-30) | SDXL 1.0 | 237 clothing images | Poor — Myanmar clothing did not come out in samples; judged not acceptable by the founder |
| FLUX LoRA v1–v3 (2026-12-30) | FLUX.1-schnell via `unsloth/FLUX.1-schnell` (ungated mirror; original repo gated, 401 on Kaggle) | Kaggle T4 16 GB, rank 16, alpha 16, lr 5e-5, 8 epochs, 512 px, 4-bit NF4 transformer, gradient checkpointing | Trained; checkpoints epoch 1–8 + final in `../lora/output_flux/` (~90 MB final adapter). Awaiting evaluation/licence decision — **not published** |

Lesson carried into Studio 2.0: SDXL is not retried as primary for clothing; FLUX-class prompt adherence
and garment detail are the requirement, but only a licence-clean FLUX variant may be the primary.

## Comparison

VRAM figures are practical LoRA-training estimates (batch 1, gradient checkpointing, frozen text encoders,
8-bit AdamW where noted), not vendor guarantees. Inference VRAM is lower. T4 = 16 GB, no native BF16
(Turing) — FP16 path; A100/L4/4090-class cards support BF16.

| | SDXL 1.0 | FLUX.1-dev | FLUX.1-schnell | SD 3.5 Medium / Large | Qwen-Image |
|---|---|---|---|---|---|
| Repo | `stabilityai/stable-diffusion-xl-base-1.0` | `black-forest-labs/FLUX.1-dev` (gated) | `black-forest-labs/FLUX.1-schnell` (gated; `unsloth/FLUX.1-schnell` ungated mirror used by MACCI) | `stabilityai/stable-diffusion-3.5-medium` / `-large` (gated) | `Qwen/Qwen-Image` |
| Architecture | Latent diffusion, convolutional UNet (~2.6 B) + VAE; dual text encoders CLIP ViT-L + OpenCLIP ViT-bigG; size/crop conditioning | 12 B rectified-flow (flow-matching) MMDiT: double-stream + single-stream blocks; CLIP-L + T5-XXL text encoders; 16-channel VAE; guidance-distilled | Same 12 B MMDiT as dev, additionally step-distilled (1–4 steps); no guidance embedding | MMDiT (Medium ~2.5 B, MMDiT-X; Large 8.1 B); CLIP-L + OpenCLIP-G + T5-XXL; flow matching | 20 B MMDiT + Qwen2.5-VL-7B text encoder (~28 B pipeline); flow matching; strong text rendering |
| Native resolution | 1024×1024 | ~1024×1024 (0.1–2 MP range) | ~1024×1024 | Medium 0.25–2 MP; Large ~1 MP | ~1328×1328 / 1.76 MP aspect ratios |
| Inference steps | 25–40, CFG ~7 | ~50 in reference examples (20–30 usable), guidance ~3.5 | 1–4, guidance 0 | Medium ~40, Large ~28 (Turbo 4) | ~50 (Lightning LoRAs reduce) |
| LoRA training VRAM (512 px) | ~12–16 GB FP16 (fits T4) | >40 GB naive full-component rank-16 per Diffusers README; ~16 GB only with 4-bit NF4 + frozen encoders + checkpointing; 24 GB comfortable at 512–768 px | Same as dev (identical size) — MACCI proved T4 16 GB with NF4 at 512 px | Medium ~16–24 GB; Large 24 GB+ (quantisation helps) | 24 GB only heavily quantised/offloaded; 40–80 GB (A100) realistic |
| LoRA training VRAM (1024 px) | ~16–24 GB | 24 GB tight, 40 GB comfortable | Same as dev | Medium 24 GB; Large 40 GB | A100 40/80 GB |
| LoRA support | Most mature ecosystem: Diffusers, kohya sd-scripts, ai-toolkit, ComfyUI/A1111; largest community LoRA library; PEFT `to_q/to_k/to_v/to_out.0` | Diffusers `train_dreambooth_lora_flux.py` + PEFT, ai-toolkit, kohya (sd3/flux branches); ComfyUI native | Same tooling as dev, but fewer community LoRAs target schnell specifically (dev LoRAs often still load, quality varies because schnell is distilled) | Diffusers + ai-toolkit; smaller LoRA ecosystem than SDXL/FLUX | Diffusers `QwenImagePipeline`, ai-toolkit, DiffSynth-Studio; growing LoRA ecosystem |
| Licence (weights) | CreativeML Open RAIL++-M | FLUX.1-dev Non-Commercial License | **Apache-2.0** | Stability AI Community License | **Apache-2.0** |
| Commercial use | Allowed under OpenRAIL++-M use restrictions (no revenue cap; prohibited-use list applies; derivatives must carry restrictions) | **Not allowed** under the non-commercial licence (research/personal/non-production testing only); outputs may be used commercially per licence text, but using the model/derivatives commercially needs a paid BFL commercial licence | Allowed, incl. selling outputs and shipping products, with Apache-2.0 attribution/notice duties | Free for research, non-commercial, and commercial use under US$1M total annual revenue (registration required for commercial use); Enterprise licence at/above US$1M | Allowed under Apache-2.0 with attribution/notice duties |
| Derivative / LoRA redistribution | Allowed with licence + use restrictions passed on | LoRA trained on dev inherits the non-commercial constraint in practice — cannot be offered for commercial use without BFL licence; do not assume a dev LoRA is licence-clean | LoRA may be redistributed under a licence MACCI chooses, subject to training-data licences (CC BY-SA question above) | Derivatives/LoRAs may be distributed under Community License terms while under the revenue threshold | Same as schnell: MACCI chooses adapter licence, subject to data licences |
| Strengths for MACCI | Cheap, fast, fits free T4 at 1024 px, huge tooling | Best prompt adherence/detail of the FLUX.1 pair; reference quality ceiling | Licence-clean, 4-step inference (cheap eval grids), already proven on MACCI's Kaggle T4 route; same architecture knowledge as dev | Medium is a genuine T4/24 GB option with modern MMDiT; good typography | Licence-clean and highest ceiling; multilingual text encoder may help Burmese-adjacent prompts (unverified for Burmese script — test before claiming) |
| Weaknesses for MACCI | **Already failed the clothing test** — garment structure (longyi wrap, acheik pattern, thanaka) did not emerge; weakest prompt adherence here | Licence blocks the commercial/research-distribution path MACCI wants; gated download (401 hit on Kaggle) | Distillation can make LoRA learning less responsive than dev (needs careful lr/steps; avoid overcooking); 512 px training on T4 limits fine pattern detail | Revenue-threshold licence is a future cliff; gated; ecosystem smaller; untested on MACCI data | Too big for free T4/Kaggle/Colab tiers MACCI actually uses; slow iteration; untested on MACCI data |

Sources checked 2026-12-30: Black Forest Labs official FLUX repo (licence table: schnell Apache-2.0, dev
Non-Commercial) https://github.com/black-forest-labs/flux · SDXL OpenRAIL++-M licence as referenced on
the SDXL model card · Stability AI SD 3.5 model cards / Community License summary (free under US$1M
revenue) · Qwen-Image Apache-2.0 / 20 B MMDiT model documentation · Diffusers FLUX DreamBooth-LoRA
README memory note (rank-16 all-component training can exceed 40 GB). Re-verify licences at download
time; licence texts change.

## Recommendation

**Primary: FLUX.1-schnell** (`unsloth/FLUX.1-schnell` mirror for ungated download, weights unmodified,
Apache-2.0; or the gated original with a Hugging Face token).
Why: it is the only FLUX.1 variant whose licence permits commercial use and free redistribution of a
MACCI LoRA; MACCI already has a working T4 recipe and checkpoints for it; 4-step inference makes
evaluation grids cheap; and SDXL has already failed the garment test. Its distillation weakness is
managed through the Module 5 experiment matrix (rank/lr sweep, checkpoint-per-epoch selection) rather
than by switching to a licence-blocked base.

**Fallback: SDXL 1.0** (`stabilityai/stable-diffusion-xl-base-1.0`).
Why: if FLUX training is unavailable (no T4-with-quantisation route, Kaggle quota exhausted), SDXL
trains at native 1024 px on a free T4 with the most mature tooling and a commercial-permitting licence.
Accept the known quality ceiling: use it for architecture/style experiments and pipeline testing, not as
the clothing flagship, and label outputs accordingly.

**Explicitly not primary:** FLUX.1-dev (non-commercial weights licence — usable only for private
quality-ceiling comparisons, never for a distributable MACCI LoRA without a BFL commercial licence);
SD 3.5 (revenue-threshold licence + gated + untested — revisit only if schnell quality plateaus);
Qwen-Image (Apache-2.0 and promising, but needs A100-class hardware MACCI does not currently have —
revisit when a 40 GB+ route exists; do not claim Burmese-script ability without a test).

## Decision rules for future runs

1. Any LoRA intended for release or commercial use trains on schnell (or another Apache-2.0/OpenRAIL base) only.
2. Dev-base experiments, if any, stay private, are labelled `dev-noncommercial`, and never mix checkpoints with schnell runs.
3. Base-model licence never overrides training-data licence: clothing weights stay unpublished until the CC BY-SA decision is made, whatever base is used.
4. Record base repo + revision, rank/alpha/lr/steps/seed, and data manifest hash in every run folder (see `training_config.yaml` logging section).
