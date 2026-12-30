#!/usr/bin/env python3
"""MACCI LoRA Studio 2.0 — side-by-side base vs LoRA evaluation (Module 7).

Generates, for every prompt in eval_prompts.csv and every seed, a base-model
image and a LoRA image at IDENTICAL seed/settings, saves individual PNGs,
one side-by-side grid per prompt (base | LoRA), a combined grid, and a
run manifest (JSON + CSV) ready for blind human scoring.

This script never publishes anything and never scores images. Scores come
only from human raters using evaluation_template.csv + SCORING_RUBRIC.md.

Examples:
  # Plan only, no GPU/torch needed:
  python3 evaluate.py --dry-run --lora ~/workspace/MACCI/lora/output_flux/final

  # FLUX.1-schnell (default; 4 steps, guidance 0) on a GPU machine:
  python3 evaluate.py --base unsloth/FLUX.1-schnell \
      --lora ~/workspace/MACCI/lora/output_flux/final \
      --seeds 0 1 2 3 --arm trigger --out runs/2026-12-30_flux-final

  # SDXL base instead:
  python3 evaluate.py --pipeline sdxl --base stabilityai/stable-diffusion-xl-base-1.0 \
      --lora <sdxl-lora-dir> --steps 30 --guidance 7.0 --size 1024

Notes:
  * Same generator seed is reset before base and LoRA for each prompt/seed.
  * --arm prompt uses the plain prompt; --arm trigger uses trigger_prompt.
    Run arms separately; never pool them in one mean.
  * Refusals/errors are recorded in the manifest, not silently retried
    with a reworded prompt.
  * For blind scoring, rename copies per HUMAN_CULTURAL_REVIEW_WORKFLOW.md;
    manifest.json is the sealed key.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import sys
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_PROMPTS = HERE / "eval_prompts.csv"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--prompts", type=pathlib.Path, default=DEFAULT_PROMPTS)
    p.add_argument("--categories", nargs="*", default=None,
                   help="Only these categories (default: all 8)")
    p.add_argument("--pipeline", choices=["flux", "sdxl"], default="flux")
    p.add_argument("--base", default="unsloth/FLUX.1-schnell",
                   help="Base model id/path (FLUX schnell mirror by default)")
    p.add_argument("--lora", type=pathlib.Path, required=True,
                   help="LoRA dir containing pytorch_lora_weights.safetensors (or a .safetensors file)")
    p.add_argument("--lora-weight", type=float, default=1.0)
    p.add_argument("--arm", choices=["prompt", "trigger"], default="trigger")
    p.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2, 3])
    p.add_argument("--steps", type=int, default=None, help="Default: 4 flux / 30 sdxl")
    p.add_argument("--guidance", type=float, default=None, help="Default: 0.0 flux-schnell / 7.0 sdxl")
    p.add_argument("--size", type=int, default=512, help="Square size px (training was 512)")
    p.add_argument("--negative-prompt", default="", help="SDXL only; record it, keep empty unless required")
    p.add_argument("--out", type=pathlib.Path, default=None,
                   help="Output run dir (default: runs/<UTC date>_<pipeline>_<arm>)")
    p.add_argument("--dry-run", action="store_true",
                   help="Print the full generation plan and manifest skeleton; no torch/GPU")
    return p.parse_args()


def load_prompts(path: pathlib.Path, categories: list[str] | None) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if categories:
        rows = [r for r in rows if r["category"] in categories]
    if not rows:
        sys.exit(f"No prompts matched in {path} (categories={categories})")
    return rows


def lora_file(lora: pathlib.Path) -> pathlib.Path:
    if lora.is_file():
        return lora
    cand = lora / "pytorch_lora_weights.safetensors"
    return cand


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_plan(args, prompts: list[dict]) -> dict:
    steps = args.steps if args.steps is not None else (4 if args.pipeline == "flux" else 30)
    guidance = args.guidance if args.guidance is not None else (0.0 if args.pipeline == "flux" else 7.0)
    lf = lora_file(args.lora.expanduser())
    jobs = []
    for row in prompts:
        text = row["trigger_prompt"] if args.arm == "trigger" else row["prompt"]
        for seed in args.seeds:
            jobs.append({
                "prompt_id": row["id"], "category": row["category"],
                "subcategory": row["subcategory"], "seed": seed,
                "prompt_text": text,
                "base_image": f"{row['id']}_s{seed}_base.png",
                "lora_image": f"{row['id']}_s{seed}_lora.png",
                "grid_image": f"{row['id']}_s{seed}_grid.png",
                "status": "planned",
            })
    return {
        "run_id": None,  # set at write time
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "pipeline": args.pipeline, "base_model": args.base,
        "lora_path": str(args.lora), "lora_file": str(lf),
        "lora_sha256": sha256(lf) if lf.exists() else None,
        "lora_weight": args.lora_weight, "arm": args.arm,
        "seeds": args.seeds, "steps": steps, "guidance": guidance,
        "size": args.size, "negative_prompt": args.negative_prompt,
        "prompts_file": str(args.prompts),
        "n_prompts": len(prompts), "n_jobs": len(jobs),
        "n_images": 2 * len(jobs),
        "scoring": "Human raters only: evaluation_template.csv + SCORING_RUBRIC.md. No scores in this manifest.",
        "jobs": jobs,
    }


def load_pipeline(args, plan: dict):
    """Import torch/diffusers lazily so --dry-run works anywhere."""
    import torch  # noqa: F401  (checked here for a clear error)
    if args.pipeline == "flux":
        from diffusers import FluxPipeline
        pipe = FluxPipeline.from_pretrained(args.base, torch_dtype=torch.float16)
    else:
        from diffusers import StableDiffusionXLPipeline
        pipe = StableDiffusionXLPipeline.from_pretrained(
            args.base, torch_dtype=torch.float16, variant="fp16")
    if torch.cuda.is_available():
        pipe.to("cuda")
    else:
        print("WARNING: no CUDA device; generation will be very slow on CPU.", file=sys.stderr)
    return pipe


def generate(pipe, args, plan: dict, prompt_text: str, seed: int):
    import torch
    gen = torch.Generator(device="cpu").manual_seed(seed)
    kwargs = dict(height=plan["size"], width=plan["size"],
                  num_inference_steps=plan["steps"],
                  guidance_scale=plan["guidance"], generator=gen)
    if args.pipeline == "sdxl" and plan["negative_prompt"]:
        kwargs["negative_prompt"] = plan["negative_prompt"]
    return pipe(prompt_text, **kwargs).images[0]


def side_by_side(base_img, lora_img, size: int):
    from PIL import Image
    grid = Image.new("RGB", (size * 2, size), "white")
    grid.paste(base_img.resize((size, size)), (0, 0))
    grid.paste(lora_img.resize((size, size)), (size, 0))
    return grid


def main() -> int:
    args = parse_args()
    prompts = load_prompts(args.prompts, args.categories)
    plan = build_plan(args, prompts)
    out = args.out or (HERE / "runs" /
                       f"{datetime.now(timezone.utc):%Y-%m-%d}_{args.pipeline}_{args.arm}")
    plan["run_id"] = out.name

    print(f"Prompts: {plan['n_prompts']}  Seeds: {args.seeds}  Arm: {args.arm}  "
          f"Jobs (base+LoRA pairs): {plan['n_jobs']}  Images: {plan['n_images']}")
    print(f"Base: {args.base}  Pipeline: {args.pipeline}  Steps: {plan['steps']}  "
          f"Guidance: {plan['guidance']}  Size: {plan['size']}")
    print(f"LoRA: {plan['lora_file']}  exists={pathlib.Path(plan['lora_file']).exists()}  "
          f"sha256={plan['lora_sha256']}")
    print(f"Out: {out}")

    if args.dry_run:
        for job in plan["jobs"][:5]:
            print(" ", job["prompt_id"], f"seed={job['seed']}", repr(job["prompt_text"][:90]))
        if plan["n_jobs"] > 5:
            print(f"  ... and {plan['n_jobs'] - 5} more jobs")
        print("DRY RUN: nothing generated, nothing scored, nothing published.")
        return 0

    lf = pathlib.Path(plan["lora_file"])
    if not lf.exists():
        sys.exit(f"LoRA weights not found: {lf}")
    out.mkdir(parents=True, exist_ok=True)
    pipe = load_pipeline(args, plan)

    for job in plan["jobs"]:
        try:
            # Base first, then LoRA, with the generator seed reset for each
            # so both arms share identical seed/settings.
            if hasattr(pipe, "unload_lora_weights"):
                try:
                    pipe.unload_lora_weights()
                except Exception:
                    pass
            base_img = generate(pipe, args, plan, job["prompt_text"], job["seed"])
            base_img.save(out / job["base_image"])

            pipe.load_lora_weights(str(args.lora.expanduser()))
            if hasattr(pipe, "set_adapters"):
                try:
                    pipe.set_adapters(["default"], adapter_weights=[args.lora_weight])
                except Exception:
                    pass
            lora_img = generate(pipe, args, plan, job["prompt_text"], job["seed"])
            lora_img.save(out / job["lora_image"])
            pipe.unload_lora_weights()

            side_by_side(base_img, lora_img, plan["size"]).save(out / job["grid_image"])
            job["status"] = "generated"
            print(f"done {job['prompt_id']} seed={job['seed']}", flush=True)
        except Exception as exc:  # record, do not reword/retry silently
            job["status"] = "error"
            job["error"] = f"{type(exc).__name__}: {exc}"
            print(f"ERROR {job['prompt_id']} seed={job['seed']}: {exc}", file=sys.stderr, flush=True)

    (out / "manifest.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    with open(out / "manifest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["prompt_id", "category", "subcategory", "seed",
                                          "prompt_text", "base_image", "lora_image",
                                          "grid_image", "status", "error"])
        w.writeheader()
        for job in plan["jobs"]:
            w.writerow({k: job.get(k, "") for k in w.fieldnames})
    done = sum(1 for j in plan["jobs"] if j["status"] == "generated")
    print(f"Generated {done}/{plan['n_jobs']} pairs -> {out}")
    print("Next: blind human scoring per HUMAN_CULTURAL_REVIEW_WORKFLOW.md. No scores yet.")
    return 0 if done else 1


if __name__ == "__main__":
    raise SystemExit(main())
