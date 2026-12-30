# Final Report — MACCI LoRA Studio 2.0 (Modules 7 + 9 + 10) — SKELETON

**Founder:** Nang Htike Aung · ORCID 0009-0006-4711-4533
**Date:** 2026-12-30 · **Publication readiness: NOT READY**

> Not ready pending, in order: (1) scored evaluation of the FLUX
> checkpoints, (2) licence decision (per-record ShareAlike majority +
> base-model licence), (3) explicit founder approval. No weights have
> been published and none are published by this report. No scores are
> reported because no protocol run has been scored — anything else
> would be fabrication.

## 1. What exists

- **Dataset:** MACCI on Hugging Face, 10,455 images / clothing 508
  (reported 2026-12-30; verify live revision before release).
  Per-record licences/provenance; DOI 10.5281/zenodo.25744373 reserved,
  not yet published.
- **Benchmark:** 100 prompts, `~/workspace/MACCI/benchmark/` v1.0,
  unscored.
- **Evaluation suite (this pack):** 40 prompts × 8 categories,
  0–5 rubric, blind human-review workflow, `evaluate.py` same-seed
  base-vs-LoRA generator, failure taxonomy.
- **SDXL clothing LoRA:** trained (237 images), small base-vs-LoRA grid
  in `~/workspace/MACCI/lora/output/`; founder judgement: **poor / not
  acceptable** — Myanmar clothing not recognisable in samples.
  Qualitative only; not a benchmark score; not a release candidate.
- **FLUX clothing LoRA:** checkpoints epoch 1–8 + `final/` in
  `~/workspace/MACCI/lora/output_flux/` (rank/alpha 16, lr 5e-5,
  8 epochs, 512px, FLUX.1-schnell mirror). **Checked 2026-12-30:
  `output_flux/` contains only `pytorch_lora_weights.safetensors`
  files — no eval grid, no sample PNGs. Evaluation is pending; quality
  is unknown, not assumed better than SDXL.**

## 2. Known weaknesses (observed)

1. SDXL adapter did not produce recognisable Myanmar clothing
   (washed-out/generic garments vs correct longyi/acheik structure).
2. FLUX adapter quality is simply unmeasured — no grid, no scores,
   no checkpoint comparison (epoch 1 vs 8 vs final unknown).
3. Training subset (237 clothing) is far smaller than the dataset
   clothing pool (508) and tiny vs the base model's prior; ethnic
   dress coverage within it is uneven and unverified per group.
4. Captions/metadata were curated from source metadata; caption
   specificity (garment parts, pattern names, ethnic attribution)
   has not been audited against the terminology prompts.
5. 512px training limits fine acheik weave detail at generation time.
6. Licence: clothing subset is majority CC BY-SA (156/237) — release
   terms unresolved (see `release/LICENSE.md`).

## 3. Root-cause hypotheses (to test, not findings)

| # | Hypothesis | Cheapest test |
|---|---|---|
| H1 | Too few / too homogeneous clothing images; base prior (sari, chut thai, generic SE-Asian dress) overwhelms adapter | Score FLUX final vs base on garment/pattern categories; inspect per-category Δ |
| H2 | Captions under-specify structure (wrap, knot, waves), so adapter learns "colourful cloth" not longyi/acheik | Terminology arm (EVAL-TM01–05) + caption audit sample |
| H3 | Rank/lr/epochs under- or over-fit (SDXL run; FLUX unknown) | Compare FLUX epoch checkpoints 2/4/6/8 on same seeds before any retrain |
| H4 | Trigger-token dependence: concept bound to `macci_myanmar_clothing`, plain prompts unchanged | prompt arm vs trigger arm Δ (F13) |
| H5 | Ethnic dress blended because per-group counts are small and captions may not name the group | Ethnic category scores + manifest count by group (no inferred ethnicity) |
| H6 | Resolution/texture: acheik waves collapse to paisley/checks at 512px | Pattern close-ups EVAL-P01/P02 at 512 vs 1024 generation |

## 4. Limitations (even after a good eval)

- Approximation, not representation: outputs must not be presented as
  authoritative ethnic/religious dress or as real people/events.
- Historical accuracy is bounded by source imagery; period blending
  is expected (F09).
- Human scoring is judgement with inter-rater variance; report
  agreement and N with any number.
- Dataset is rights-screened open sources, not a complete survey of
  Myanmar culture; absence in data → absence/generic output.
- Face/identity generation is out of scope by design.

## 5. Publication readiness checklist

- [ ] `evaluate.py` run: base vs FLUX checkpoint(s), both arms, ≥4 seeds
- [ ] Blind human scoring (≥2 raters) + reconciliation + ethnic review
- [ ] `release/evaluation_report.md` filled from reconciled scores
- [ ] Failure analysis completed; pass gates judged (founder-confirmed)
- [ ] Licence decided + attribution/NOTICE generated (see `release/LICENSE.md`)
- [ ] Model card/README TBDs replaced with verified values; example
      images cleared under base-model output terms
- [ ] Dataset revision + DOI status verified live
- [ ] **Founder approval to publish weights, recorded here with date: ____**

Until all boxes are checked: **NOT READY — do not publish weights,
do not quote scores, do not claim improvement over base.**

## 6. Recommended next step (single cheapest informative action)

Run `evaluation/evaluate.py` on a GPU against
`output_flux/final` (and epoch 4 for contrast), trigger arm, seeds
0–3, then blind-score. That one run converts every hypothesis above
from speculation into evidence and decides iterate-vs-release-prep.
