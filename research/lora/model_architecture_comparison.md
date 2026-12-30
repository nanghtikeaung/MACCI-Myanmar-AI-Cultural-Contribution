# MACCI LoRA — Model Architecture Comparison

Founder: Nang Htike Aung · Date: 2026-12-30. Builds on
`~/workspace/MACCI/lora_studio2/BASE_MODEL_RESEARCH.md` (checked 2026-12-30);
re-verify licence text at download time — licences change. This is not legal
advice. VRAM = practical LoRA-training estimates (batch 1, gradient
checkpointing, frozen text encoders, 8-bit AdamW/quantisation where noted),
not vendor guarantees.

**Licence gate for all rows:** MACCI clothing data is majority CC BY-SA
(213/422 eligible; 156/237 in the old set). Whether LoRA weights are a
derivative of training images is unsettled; clothing-weight release terms
are pending founder decision regardless of base model.

| | SDXL 1.0 | FLUX.1-schnell | FLUX.1-dev | Z-Image (Turbo/Base) | Qwen-Image |
|---|---|---|---|---|---|
| Architecture | Latent diffusion UNet ~2.6B, dual CLIP encoders | 12B rectified-flow MMDiT, CLIP-L + T5-XXL, step-distilled 1–4 steps | Same 12B MMDiT, guidance-distilled, ~20–50 steps | ~6B efficient DiT (Tongyi/Alibaba), Turbo is step-distilled | 20B MMDiT + Qwen2.5-VL-7B encoder (~28B pipeline) |
| Native res | 1024² | ~1024² (0.1–2MP) | ~1024² | ~1024² class | ~1328² / 1.76MP |
| LoRA train VRAM 512px | ~12–16GB (fits T4 16GB) | ~16GB only with 4-bit NF4 + frozen encoders (MACCI-proven on Kaggle T4); 24GB comfortable | Same size as schnell | Lower than FLUX class by design; verify with actual trainer — estimate 16–24GB | 24GB only heavily quantised/offloaded; 40–80GB realistic |
| LoRA train VRAM 1024px | ~16–24GB | 24GB tight, 40GB comfortable | Same | Estimate 24GB class; verify | A100 40/80GB |
| Licence (weights) | CreativeML Open RAIL++-M | **Apache-2.0** | Non-Commercial | Apache-2.0 reported for Z-Image-Turbo — **verify exact repo licence before any use** | **Apache-2.0** |
| Commercial / LoRA redistribution | Allowed under OpenRAIL use restrictions, passed to derivatives | Allowed; MACCI chooses adapter licence (subject to data licences) | Not allowed commercially without paid BFL licence; dev LoRA inherits constraint | If Apache-2.0 confirmed: as schnell. Until verified: treat as unknown | Allowed; as schnell |
| MACCI track record | **Failed clothing test** (237 imgs, founder: not acceptable) | Trained (rank16, lr5e-5, 8ep, 512px, T4 NF4); **unevaluated** | Not used (licence) | Not tested | Not tested (hardware) |
| Strengths | Cheapest, mature tooling, T4 at 1024px | Licence-clean, 4-step eval grids, working MACCI recipe | Quality ceiling of FLUX.1 pair | Small/fast, potentially T4-friendly at higher res than FLUX, licence promising if verified | Highest ceiling, licence-clean, multilingual encoder (Burmese ability unverified — test, don't claim) |
| Weaknesses | Weak garment structure/prompt adherence for this domain | Distillation → less LoRA-responsive; 512px on T4 limits acheik detail | Licence blocks distribution path; gated | Newer ecosystem, LoRA tooling maturity + licence to verify; untested on MACCI data | Needs A100-class hardware MACCI doesn't currently have; slow iteration |

## Recommendation
1. **Primary: FLUX.1-schnell** — only FLUX.1 variant permitting commercial
   use + free LoRA redistribution; recipe and checkpoints already exist.
   Next step is scoring, not retraining.
2. **Watchlist: Z-Image** — if Apache-2.0 and trainer support verify, its
   smaller footprint could allow 768–1024px training on free-tier GPUs,
   directly addressing the acheik-detail limit (F03/F10/F14). Verify licence
   from the official repo/model card first; run the 75-prompt benchmark
   base-vs-LoRA before adopting.
3. **Fallback: SDXL** — pipeline/architecture experiments only; known
   clothing-quality ceiling.
4. **Not primary:** FLUX.1-dev (non-commercial; private ceiling comparisons
   only, labelled, never mixed with schnell checkpoints), Qwen-Image
   (revisit with 40GB+ hardware access).

## Decision rules
- Release-intended LoRAs train only on licence-clean bases (schnell, or
  Z-Image/Qwen-Image once verified/feasible).
- Base licence never overrides training-data licence.
- Every run records base repo + revision, rank/alpha/lr/steps/seed, and data
  manifest hash.
