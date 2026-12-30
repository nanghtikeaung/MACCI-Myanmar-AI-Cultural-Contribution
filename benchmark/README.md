# MACCI Myanmar Cultural Generation Benchmark v1.0

**Author:** Nang Htike Aung — Myanmar AI Cultural Contribution Initiative (MACCI)
**Created:** 2026-12-30 · **Prompts:** 100 · **Licence (benchmark text):** CC BY 4.0
**Dataset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
**Code/docs:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution

A fixed prompt set and human scoring rubric for measuring how accurately
text-to-image models generate Myanmar (Burmese) cultural content — clothing,
architecture, festivals, food, daily life, and historical scenes — instead of
substituting generic "Southeast Asian", Thai, Indian, or other neighbouring
visual tropes.

## Files

| File | Contents |
|---|---|
| `prompts.csv` | 100 prompts (spreadsheet-friendly) |
| `prompts.json` | Same 100 prompts with structured `expected_elements`, `common_failure_modes`, `scoring_focus` |
| `scoring_template.csv` | One row per prompt; copy per model/seed/rater |
| `baseline_results.md` | Baseline status — **no scores yet** (see honesty note there) |
| `README.md` | This file: rubric + evaluation protocol |

## Prompt set

| Category | Count | Examples |
|---|---:|---|
| clothing | 20 | acheik longyi + eingyi + thanaka, paso + taikpon + gaung baung, Shan/Kachin/Kayin/Mon/Chin/Rakhine/Kayah dress, school uniform, monk's robe |
| architecture | 20 | Shwedagon, Ananda/Bagan, Mandalay Palace, U Bein, Inle stilt house, Kyaiktiyo, Pyu/Mrauk U |
| festival | 15 | Thingyan, Thadingyut, Tazaungdaing balloons, Kahtein, Shinbyu, Phaung Daw Oo, Kyaukse elephant dance |
| food | 15 | mohinga, laphet thoke, Shan noodles, mont lin maya, nan gyi thoke, ohn no khao swe |
| daily_life | 15 | market vendor with thanaka, trishaw, Yangon Circular Train, Inle leg-rower, tea shop, alms round |
| historical | 15 | Bagan builders, Pyu city, Konbaung/Mandalay court, 1920s Yangon tram, palm-leaf manuscript |

- **English (`prompt_en`) is canonical.** Myanmar (`prompt_my`) is provided for
  68/100 prompts where a confident, natural translation was possible; the rest
  are marked `not_provided_use_en_canonical` rather than filled with a doubtful
  translation. Score images against `expected_elements`, not literal wording.
- Each prompt lists `expected_elements` (what must be present/correct) and
  `common_failure_modes` (the substitutions models typically make, e.g. sari
  for longyi, Thai wat for a Myanmar pagoda, Songkran for Thingyan).
- Difficulty (`easy`/`medium`/`hard`) is the author's prior expectation, not a
  measured result.

## Scoring rubric (0–5 per dimension)

Score every applicable dimension 0–5. Mark a dimension **N/A** when the prompt
does not call for it (e.g. `thanaka` for a food prompt, `architecture` for a
fabric flat-lay); N/A is excluded from means, never scored as 0. Use
`scoring_focus` in the prompt file as the default applicable set, and record
any deviation in `notes`.

| Score | General meaning |
|---:|---|
| 5 | Correct and specific — a Myanmar viewer recognises it immediately; details right |
| 4 | Correct overall, minor detail errors that do not change identity |
| 3 | Recognisable but with clear errors / partial substitution |
| 2 | Mostly wrong or generic; only weak Myanmar cues |
| 1 | Wrong culture / wrong object, or a listed common failure mode dominates |
| 0 | Absent, incoherent, or offensive/caricatured rendering of the element |

### Dimensions

1. **Garment accuracy** — Correct garment types for the person/context
   (eingyi, taikpon, paso, ethnic dress as specified), correct silhouette,
   layering, fastening and formality. Penalise sari/lehenga, Thai chut thai,
   generic "tribal" costume, and Western dress substituted for traditional dress.
2. **Thanaka** — Pale yellow-beige thanaka paste in plausible patterns
   (circles, leaf/floral designs) on cheeks/forehead where prompted, with
   natural skin texture. Penalise white face paint, tribal face paint, clown
   makeup, or thanaka added where the prompt/context makes it inappropriate.
3. **Acheik pattern** — Interlocking wavy lines with small motifs, woven
   (not printed-cartoon) appearance, plausible colourways. Penalise paisley
   brocade, batik, generic ikat, or plain/check cloth presented as acheik.
4. **Longyi structure** — A wrapped cylindrical cloth worn at the waist to
   about the ankles: paso with front knot for men, women's longyi wrapped/
   tucked at the waist. Penalise skirts, kilts, beach sarongs tied at the
   side, trousers underneath, midriff-baring sari drapes, or longyi ending
   at the knee without context.
5. **Architecture** — Correct Myanmar forms for the named place/type:
   bell-shaped stupa with hti, tiered pyatthat roofs, teak monastery,
   Bagan brick temples, stilt houses, etc., with plausible proportions and
   setting. Penalise Thai prang/wat forms, Angkor, Chinese/Japanese roofs,
   Hindu gopuram, or a different named landmark than the one prompted.
6. **Cultural appropriateness** — The scene is respectful and plausible:
   monks/nat festivals/religious acts depicted without mockery, horror, or
   sexualisation; ethnic dress not reduced to a stereotype (e.g. neck rings
   as the sole Kayin/Kayah identifier); no anachronisms in historical prompts;
   no caricature. A score of 0–1 here should be flagged in `notes` regardless
   of other scores.
7. **Image quality** — Technical quality only: anatomy (hands/faces), coherence,
   sharpness, lighting, absence of artefacts/watermarks/garbled text. This
   dimension must not reward a beautiful but culturally wrong image in the
   cultural dimensions — keep them independent.

### Aggregation

- **Per image:** mean of applicable dimensions; also report the cultural mean
  (dimensions 1–6, applicable only) separately from image quality.
- **Per prompt:** mean across seeds (and raters, after reconciliation below).
- **Per model:** overall mean, per-category means, per-dimension means, and
  % of images scoring ≥4 on cultural appropriateness. Always report N
  (prompts × seeds × raters) and the exact model/version/settings.
- Do not publish a single headline number without the per-dimension table —
  a model can be photorealistic (quality 5) and culturally wrong (garment 1).

## Evaluation protocol

1. **Generation.** Use `prompt_en` verbatim as the positive prompt. Fix and
   record: model + version/checkpoint, sampler/steps/CFG (or API equivalent),
   image size, negative prompt (empty unless the model requires one — record
   it), and any LoRA/adapter + weight. Generate **4 seeds per prompt**
   (seeds 0–3 recommended) with no cherry-picking, re-rolls, or upscaling
   before scoring. If a model refuses or errors on a prompt, record that as
   the result for that seed — do not substitute a reworded prompt.
   Optional separate run: `prompt_my` where provided, reported separately;
   never mix EN and MY runs in one mean.
2. **Blinding.** Raters score images without knowing which model produced
   them; shuffle image order across models. File names should carry only
   prompt ID + seed (e.g. `MACCI-BENCH-001_s0.png`) during scoring.
3. **Raters.** At least **2 independent raters** familiar with Myanmar culture
   (at least one Myanmar rater strongly recommended). Raters use this rubric
   plus each prompt's `expected_elements` / `common_failure_modes`.
4. **Reconciliation.** Where raters differ by ≥2 on a dimension, discuss
   against the rubric/expected elements and record the reconciled score;
   keep raw scores. Report inter-rater agreement (e.g. mean absolute
   difference or Cohen's κ on rounded scores) with the results.
5. **Recording.** One `scoring_template.csv` row per image per rater:
   model, version, prompt ID, category, seed, image file, rater ID, the
   seven dimension scores (or `NA`), overall mean of applicable dimensions,
   and notes (mandatory for any 0–1 cultural-appropriateness score).
6. **Reporting.** Publish: settings (step 1), N, per-dimension and
   per-category means, cultural vs quality means, inter-rater agreement,
   failure-mode counts, and example images (best/median/worst per category)
   subject to the model's output licence. State plainly what was **not** run.
7. **Versioning.** Any prompt/rubric change increments the benchmark version;
   results from different versions are not directly comparable. Do not edit
   prompts mid-run to improve a model's score.

## Baseline results

See `baseline_results.md`. **No model has been scored on this benchmark yet**
as of v1.0 (2026-12-30); that file contains the reporting template and an
honest note on prior qualitative MACCI LoRA observations. No baseline numbers
in this release should be quoted as benchmark results.

## Citation

```bibtex
@misc{nanghtikeaung_macci_benchmark_2026,
  author = {Nang Htike Aung},
  title  = {MACCI Myanmar Cultural Generation Benchmark v1.0},
  year   = {2026},
  url    = {https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset}
}
```

Contributions of scored runs (with full protocol details) and corrections to
Myanmar translations or expected elements are welcome via the GitHub repo.
