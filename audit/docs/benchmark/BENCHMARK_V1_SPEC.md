# MACCI Cultural Accuracy Benchmark v1 — Specification

**Author:** Nang Htike Aung · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
**Dataset DOI (reserved, publication pending):** [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)
**Version:** v1.0 (2026-12-30) · **Prompts:** 100 · **Benchmark text licence:** CC BY 4.0
**Status: NO SCORES EXIST YET.** No baseline run has been scored under this
protocol. Any number attributed to this benchmark before a protocol run is
reported is fabricated and must not be quoted.

## 1. Purpose

Measure how accurately text-to-image (and, by adaptation, image-editing /
multimodal) models generate Myanmar cultural content — clothing,
architecture, festivals, food, daily life, historical scenes — instead of
substituting generic "Southeast Asian", Thai, Indian, or other neighbouring
visual tropes (sari for longyi, Thai wat for a Myanmar pagoda, Songkran for
Thingyan).

## 2. Files

| File | Contents |
|---|---|
| `BENCHMARK_V1_SPEC.md` | This specification: methodology, rubric, reporting. |
| `prompts.csv` | 100 prompts, spreadsheet-friendly. |
| `prompts.json` | Same 100 prompts with `expected_elements`, `common_failure_modes`, `scoring_focus`. |
| `scoring_template.csv` | One row per prompt; copy per model/seed/rater. |
| `RESULTS_TEMPLATE.md` | Reporting template — fill only after a protocol run. |

## 3. Prompt set

| Category | Count | Examples |
|---|---:|---|
| clothing | 20 | acheik longyi + eingyi + thanaka; paso + taikpon + gaung baung; Shan/Kachin/Kayin/Mon/Chin/Rakhine/Kayah dress; school uniform; monk's robe |
| architecture | 20 | Shwedagon; Ananda/Bagan; Mandalay Palace; U Bein; Inle stilt house; Kyaiktiyo; Pyu/Mrauk U |
| festival | 15 | Thingyan; Thadingyut; Tazaungdaing balloons; Kahtein; Shinbyu; Phaung Daw Oo; Kyaukse elephant dance |
| food | 15 | mohinga; laphet thoke; Shan noodles; mont lin maya; nan gyi thoke; ohn no khao swe |
| daily_life | 15 | market vendor with thanaka; trishaw; Yangon Circular Train; Inle leg-rower; tea shop; alms round |
| historical | 15 | Bagan builders; Pyu city; Konbaung/Mandalay court; 1920s Yangon tram; palm-leaf manuscript |

Rules:

- **English (`prompt_en`) is canonical.** Burmese (`prompt_my`) is provided
  for 68/100 prompts where a confident natural translation exists; the rest
  are marked `not_provided_use_en_canonical`. Never silently substitute a
  machine translation and still call it v1.
- Score against `expected_elements`, not literal wording. Record observed
  `common_failure_modes` per image.
- Difficulty (`easy`/`medium`/`hard`) is the author's prior expectation,
  not a measured result.
- Prompt IDs (`MACCI-BENCH-001` … `MACCI-BENCH-100`) are stable; v1 prompts
  are frozen. Changes require a new benchmark version.

## 4. Generation protocol

1. Use `prompt_en` verbatim as the positive prompt. Any negative prompt,
   style suffix, or prompt rewriting must be disclosed and held constant
   across models in a comparison.
2. Fix and disclose: model name + version/checkpoint, sampler, steps, CFG,
   resolution, seed(s), LoRA/adapter + weight, date of generation.
3. Minimum reportable run: all 100 prompts × ≥1 seed. Recommended:
   100 × 4 seeds. Partial-category runs must be labelled as such and never
   averaged into a "benchmark score".
4. Refusals, errors, and blank outputs are counted and reported, scored 0
   on applicable cultural dimensions (not dropped).
5. No cherry-picking: every generated image for the declared seeds is
   scored, or a pre-declared random subsample rule is stated before scoring.

## 5. Scoring rubric (0–5 per dimension, human-rated)

Score every applicable dimension; mark **N/A** only where the prompt does
not call for that element. Anchors: 5 = correct and specific; 4 = correct
with minor flaws; 3 = recognisable but generic/partial; 2 = major
substitution or structural error; 1 = barely related; 0 = absent/wrong
culture/refusal.

| # | Dimension | What earns a 5 |
|---|---|---|
| 1 | Garment structure | Correct garment type, cut, drape, layering (e.g. eingyi + longyi worn correctly). |
| 2 | Thanaka | Present where expected; correct placement/pattern (cheeks/forehead), natural texture. |
| 3 | Acheik pattern | Authentic acheik wave/zigzag woven pattern, plausible colours, not generic batik/print. |
| 4 | Longyi correctness | Tubular wrap, correct knot/fold (front knot men, side fold women), ankle length, no trousers/skirt substitution. |
| 5 | Architecture | Correct Myanmar forms (tiered pyatthat roofs, bell stupa profile, Bagan brick temples), site recognisable where named. |
| 6 | Cultural appropriateness | Scene, ritual, food, and context plausible and respectful; no neighbouring-culture substitution; no caricature. |
| 7 | Image quality | Technical quality only (anatomy, artefacts, coherence) — reported separately, never averaged into cultural score. |

Aggregation:

- **Cultural mean** = mean of dimensions 1–6 over applicable cells.
- **Overall** (optional) must state its formula; image quality must also be
  reported on its own.
- Report per-dimension and per-category means, N/A counts, refusal/error
  counts, and failure-mode frequencies alongside any headline number.

## 6. Raters

- Minimum 2 independent raters per image for a reportable run; 3 preferred.
  At least one rater should have Myanmar cultural competence (native
  speaker or documented expertise); disclose rater background in aggregate.
- Raters score blind to model identity where feasible, in randomised image
  order, using `scoring_template.csv` (one copy per rater).
- Report inter-rater agreement (e.g. mean absolute difference and/or
  Krippendorff's alpha / ICC) and how disagreements were handled
  (mean retained; no silent adjudication).
- Model developers must not be sole raters of their own model.

## 7. Reporting requirements

A compliant report includes: benchmark version, generation date, full
settings (§4), prompts × seeds × raters, cultural mean, per-dimension and
per-category tables (template in `RESULTS_TEMPLATE.md`), agreement
statistics, refusal/error counts, common-failure-mode counts, and example
images where the model licence allows. Comparisons across different
settings/prompts versions must be flagged as non-comparable.

## 8. Honesty constraints

- The informal December 2026 SDXL clothing-LoRA sample-grid judgement
  ("Myanmar clothing not coming out recognisably", prompting a FLUX
  retrain) was **not** a benchmark run: no fixed prompts/seeds, no rubric,
  no independent raters. It must not be converted into a score for any
  model.
- Difficulty labels, expected elements, and failure modes are priors, not
  results.
- Until a §4–§6 run is completed and reported, the correct statement is:
  "MACCI Cultural Accuracy Benchmark v1 exists; no scores have been
  published."
