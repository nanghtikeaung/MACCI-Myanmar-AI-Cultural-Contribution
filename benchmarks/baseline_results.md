# Baseline results — MACCI Myanmar Cultural Generation Benchmark v1.0

**Status as of 2026-12-30: NO BASELINE RUN HAS BEEN SCORED YET.**

This file is a placeholder and reporting template. There are no benchmark
scores to quote from this release, and none should be invented or inferred
from the qualitative note below.

## Prior qualitative observation (not a benchmark result)

During MACCI LoRA work in December 2026, an SDXL clothing LoRA trained on
MACCI clothing images was evaluated informally with a small base-vs-LoRA
sample grid. The author's judgement was that it was **not acceptable**:
Myanmar clothing was not coming out recognisably in the samples (washed-out /
generic garments rather than correct longyi/acheik structure), so work moved
to a FLUX-based retrain instead. That was a small qualitative check, not a
run of these 100 prompts, with no rubric scores, no fixed seeds, and no
independent raters — it must not be reported as a benchmark score for SDXL,
for the LoRA, or for any other model.

## Results template (fill in only after a protocol run)

| Model | Version / checkpoint | Settings (size, steps/CFG, LoRA+weight) | Prompts × seeds × raters | Cultural mean (dims 1–6) | Image quality | Overall |
|---|---|---|---|---:|---:|---:|
| _TBD_ | | | | | | |

Per-dimension means (0–5, N/A excluded):

| Model | Garment | Thanaka | Acheik | Longyi | Architecture | Cultural appropriateness | Image quality |
|---|---:|---:|---:|---:|---:|---:|---:|
| _TBD_ | | | | | | | |

Per-category means (0–5):

| Model | Clothing (20) | Architecture (20) | Festival (15) | Food (15) | Daily life (15) | Historical (15) |
|---|---:|---:|---:|---:|---:|---:|
| _TBD_ | | | | | | |

Also report with any filled table: generation date, exact prompts version,
negative prompt (if any), inter-rater agreement, refusal/error count,
common-failure-mode counts, and example images where the model licence allows.
