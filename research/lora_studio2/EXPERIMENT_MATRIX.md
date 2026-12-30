# MACCI LoRA Studio 2.0 — Module 5: Experiment Matrix (rank × learning rate)

Founder: Nang Htike Aung · Date: 2026-12-30 · **Design only — no run in this matrix has been started.**
Primary base: FLUX.1-schnell (Apache-2.0, `unsloth/FLUX.1-schnell` mirror), per `BASE_MODEL_RESEARCH.md`.
Clothing weights stay unpublished until the CC BY-SA licence decision is made, whatever wins here.

## Question

The first FLUX clothing run (rank 16, alpha 16, lr 5e-5, 8 epochs, 512 px, T4 NF4) is a single point.
Was it under-trained, over-cooked, or about right — and does capacity (rank) or step size (lr) matter
more for Myanmar garment structure (longyi wrap, acheik wave, thanaka placement) on 237 images?

## Matrix: 3 ranks × 3 learning rates = 9 runs

Held constant in every cell: base model + revision, dataset (237 clothing image/caption pairs,
trigger `macci_myanmar_clothing`), resolution 512, batch 1 × grad-accum 4 (effective batch 4),
8 epochs = 474 optimizer steps, cosine schedule, warmup 20, AdamW8bit, NF4 transformer,
gradient checkpointing, frozen text encoders, seed 42, alpha = rank (so LoRA scale alpha/rank = 1
in every cell and lr is the only step-size variable), target modules `to_q/to_k/to_v/to_out.0`.

| Run | Rank | Alpha | LR | Hypothesis | Command (from this folder) |
|---|---|---|---|---|---|
| R8-L25 | 8 | 8 | 2.5e-5 | Gentlest: style hint only, likely underfit | `python train_lora.py --rank 8 --alpha 8 --learning-rate 2.5e-5 --run-name r8_lr2p5e5 --output-dir runs/r8_lr2p5e5` |
| R8-L50 | 8 | 8 | 5e-5 | Small adapter, baseline lr | `python train_lora.py --rank 8 --alpha 8 --learning-rate 5e-5 --run-name r8_lr5e5 --output-dir runs/r8_lr5e5` |
| R8-L100 | 8 | 8 | 1e-4 | Can lr compensate for low rank? | `python train_lora.py --rank 8 --alpha 8 --learning-rate 1e-4 --run-name r8_lr1e4 --output-dir runs/r8_lr1e4` |
| R16-L25 | 16 | 16 | 2.5e-5 | Baseline capacity, softer steps | `python train_lora.py --rank 16 --alpha 16 --learning-rate 2.5e-5 --run-name r16_lr2p5e5 --output-dir runs/r16_lr2p5e5` |
| R16-L50 | 16 | 16 | 5e-5 | **Centre = existing MACCI run config** (reference cell; reuse `../lora/output_flux/` instead of retraining if data order/seed match is not required) | `python train_lora.py --rank 16 --alpha 16 --learning-rate 5e-5 --run-name r16_lr5e5 --output-dir runs/r16_lr5e5` |
| R16-L100 | 16 | 16 | 1e-4 | Baseline capacity, hot steps — watch for fried contrast/overfit | `python train_lora.py --rank 16 --alpha 16 --learning-rate 1e-4 --run-name r16_lr1e4 --output-dir runs/r16_lr1e4` |
| R32-L25 | 32 | 32 | 2.5e-5 | More capacity, gentle steps — often the sweet spot for detail | `python train_lora.py --rank 32 --alpha 32 --learning-rate 2.5e-5 --run-name r32_lr2p5e5 --output-dir runs/r32_lr2p5e5` |
| R32-L50 | 32 | 32 | 5e-5 | More capacity at baseline lr | `python train_lora.py --rank 32 --alpha 32 --learning-rate 5e-5 --run-name r32_lr5e5 --output-dir runs/r32_lr5e5` |
| R32-L100 | 32 | 32 | 1e-4 | Hottest cell: memorisation/overcook risk on 237 images | `python train_lora.py --rank 32 --alpha 32 --learning-rate 1e-4 --run-name r32_lr1e4 --output-dir runs/r32_lr1e4` |

Controls (no training): base model with no LoRA, and the existing epoch-8 checkpoint, rendered with
the identical prompt/seed set. Without the base control, "improvement" cannot be claimed.

## Staged execution (quota-aware)

Free Kaggle/Colab T4 time is the binding constraint, so do not run all 9 blindly:

1. **Phase 1 — cross (5 runs):** R16-L25, R16-L50 (or reuse existing), R16-L100, R8-L50, R32-L50.
   This isolates the lr effect at fixed rank and the rank effect at fixed lr.
2. **Phase 2 — corners (up to 4 runs):** only the corners adjacent to the Phase-1 winner
   (e.g. if R32-L50 wins, run R32-L25 and R32-L100; skip the R8 row if rank 8 clearly underfits).
3. **Stop rule:** if two adjacent cells are visually indistinguishable on the fixed grid, stop
   sweeping that axis and spend remaining quota on resolution (768 px) or more verified data —
   both matter more than a fourth lr point.
4. Every run saves `checkpoint-epoch<N>` each epoch; evaluate epochs 4, 6 and 8 (not only final),
   because on 237 images the best epoch is often before the last. Epoch is a free axis — use it.

Relative cost: all cells cost the same wall-clock (rank changes adapter size, not step count);
Phase 1 ≈ 5× one baseline run. Record actual minutes/step from `metrics.jsonl` in Phase 1 before
committing Phase 2 quota. Do not run matrix cells on FLUX.1-dev: non-commercial licence, and
results would not transfer cleanly to the distilled schnell.

## Evaluation protocol (identical for every cell)

- Prompts/seeds: the fixed set in `inference_config.yaml` (4 clothing prompts), seeds 42/43/44,
  512×512, 4 steps, guidance 0, LoRA scale 1.0; then scale 0.6/0.8 on the winning cell only.
- Render base-vs-LoRA pairs side by side; score blind where possible (shuffle cell labels).
- Rubric per image (0 = absent/wrong, 1 = present but flawed, 2 = correct):
  longyi/htamein wrap and silhouette · acheik wave pattern fidelity · thanaka placement ·
  gaung baung shape (men's prompt) · period separation (historical ≠ modern dress) ·
  prompt adherence (subject/setting as asked) · no stereotyping/caricature · image quality
  (hands, faces, fried contrast = overcook signal).
- Also log: final train loss, loss at epoch 4/6/8, adapter file size, minutes/step.
  Loss alone never selects the winner — lowest loss on 237 images usually means memorisation.
- Winner = highest rubric total with no zero on garment structure; ties go to the lower rank /
  lower lr (smaller, gentler adapter generalises better and is cheaper to ship).
- Sanity checks before declaring a winner: trigger ablation (prompt without
  `macci_myanmar_clothing` should weaken the effect), unseen-setting prompt, 768 px render.

## Follow-ups the matrix deliberately excludes

- Alpha ≠ rank (e.g. rank 32 / alpha 16) — one run after the winner is known, if updates look hot.
- Resolution 768/1024 — needs 24 GB-class GPU for FLUX; separate decision, not a matrix cell.
- Architecture set (400 images, trigger `macci_myanmar_architecture`, 800 optimizer steps at the
  same settings): rerun only the winning cell + one neighbour; do not repeat the full 9.
  Verify architecture captions first — see `MODULE6_SPECIALIZATION.md` (0/400 human-verified).
- SDXL fallback cells: only if the FLUX route is unavailable; SDXL already failed the clothing
  garment test, so an SDXL matrix is pipeline testing, not a flagship search.
