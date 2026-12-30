# MACCI LoRA — Cultural Accuracy Report (Methodology)

Founder: Nang Htike Aung · ORCID 0009-0006-4711-4533 · Date: 2026-12-30
Status: **methodology only — no scored results exist yet. No accuracy figure
is claimed anywhere in this pack.**

## Principles
- Documented terminology only: paso (men's longyi, front knot), htamein
  (women's longyi, side tuck), eingyi (shirt/blouse), taikpon (formal
  jacket), gaung baung (men's headwrap), acheik / luntaya acheik (wave-pattern
  weaving). Ethnic names follow source records (e.g. older "Arakanese" =
  Rakhine; "Padaung"/"Kayan" are source terms, never generic labels).
- No stereotypes: no caricature, no exoticised "tribal" styling, no invented
  ceremonies, regalia, or ritual objects. Any such output is an automatic
  cultural-accuracy fail (F15) regardless of other scores.
- Attribution is never inferred from appearance — in data or in outputs.
  A generated image is an approximation, never authoritative ethnic/religious
  dress and never a real person or event.
- Subgroup/region/period are named only when a source states them; MACCI
  source-stated fields are mostly "Unspecified" (ethnic group 396/508), and
  the benchmark respects that limit instead of filling gaps by guesswork.

## Scoring (100 points, per image)
| Dimension | Weight | Judges |
|---|---|---|
| Garment structure | 25 | Wrap, knot/tuck, garment separation (eingyi vs htamein/paso, taikpon) |
| Cultural accuracy | 25 | Correct group attribution, no blending, no stereotype/invention |
| Textile pattern | 20 | Acheik waves woven not printed, borders, weave texture, continuity over folds |
| Accessories | 15 | Gaung baung, shawl, sash, footwear, jewellery match sources |
| Historical/period fit | 15 | Period elements consistent; no modern intrusions in historical prompts |

Template: `benchmark_results.csv` (75 prompt rows, score columns empty until
a real run is scored). Failure codes F01–F15 in `failure_analysis.md`.

## Protocol
1. Generate base vs LoRA, trigger on/off, same seeds (0–3), all 75 prompts
   in `evaluation_prompts.json` (categories: Bamar men/women, Karen, Kachin,
   Shan, Chin, Mon, Kayah, Rakhine, Pa-O/other, acheik, historical, wedding,
   festival, accessories; views: full-body/front/side/back/detail/textile
   closeup).
2. Blind scoring: raters see images without model/checkpoint labels, in
   randomised order.
3. At least 2 independent raters per image; report mean, spread, and
   inter-rater agreement with any published number. Reconcile disagreements
   >15 points by discussion, recording the rationale.
4. Ethnic-dress categories additionally reviewed by reviewers knowledgeable
   in the specific group's dress where possible; where no such reviewer is
   available, say so in the report rather than implying review happened.
5. Records pending cultural review (41 in the 508 pool) stay out of training
   and out of "ground truth" examples until reviewed.
6. Report per-category results, not only a global mean — a good Bamar score
   must not hide ethnic-blending failures (F05).

## Human review workflow
- Reviewer brief: terminology sheet (above), failure taxonomy, reference
  images drawn only from rights-cleared, reviewed MACCI records.
- Each rater logs: scores, failure codes, free-text note, confidence.
- Founder (Nang Htike Aung) adjudicates cultural-accuracy disputes and any
  release decision; no weights publish without scored evaluation + licence
  decision + explicit founder approval.
- Reviewer identities/consent: credit reviewers only with permission; never
  claim "human-verified" for records/images that were not actually reviewed.

## Known limits (state these with any future result)
- Training pool is rights-screened open sources, not a complete survey of
  Myanmar cultures; absence in data → generic or blended output.
- Per-group eligible counts are small (Pa-O 24 down to Kayah 1); per-group
  scores will have wide uncertainty.
- Historical accuracy is bounded by surviving source imagery.
- Human scoring is judgement; agreement statistics are part of the result.
