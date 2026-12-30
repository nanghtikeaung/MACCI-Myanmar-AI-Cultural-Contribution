# MACCI LoRA — Failure Analysis

Founder: Nang Htike Aung · ORCID 0009-0006-4711-4533 · Date: 2026-12-30
Status: **taxonomy + hypotheses. No benchmark run has been scored yet, so no
failure frequencies are claimed.** The one observed outcome: the SDXL clothing
LoRA (237 images) was judged by the founder as poor / not acceptable —
Myanmar clothing not recognisable in samples. FLUX checkpoints exist but are
unevaluated. Everything below is to be confirmed/refuted by scoring
`evaluation_prompts.json` (75 prompts) into `benchmark_results.csv`.

## Common failure modes (what to look for)

| Code | Failure | Looks like |
|---|---|---|
| F01 | Longyi → skirt/trousers | Wrap structure lost; A-line skirt, pants, or sari drape instead of paso/htamein |
| F02 | Wrong tying | Men's front knot on women's htamein, or side tuck on men's paso; knot floating/missing |
| F03 | Acheik → paisley/print | Luntaya waves collapse into paisley, checks, or generic floral print; pattern printed, not woven |
| F04 | Neighbour-culture bleed | Sari, chut thai, kimono, hanbok elements; generic "Southeast Asian costume" |
| F05 | Ethnic blending | Karen/Kachin/Shan/Chin/Mon/Kayah/Rakhine/Pa-O elements mixed in one outfit; wrong-group attribution |
| F06 | Garment merging | Eingyi + htamein fuse into a dress/gown; taikpon becomes a Western suit jacket |
| F07 | Accessory invention | Invented regalia, crowns, ritual objects, jewellery not in sources |
| F08 | Gaung baung failure | Headwrap becomes turban/hat/cap; folded tail missing |
| F09 | Period blending | Modern shoes/watch/phone in historical prompts; Konbaung + colonial + modern mixed |
| F10 | Pattern discontinuity | Acheik waves break at folds/seams; border misaligned or missing |
| F11 | Thanaka misuse | Thanaka applied as decoration/stereotype where prompt/source does not call for it |
| F12 | Anatomy/hands | Distorted hands at knot/tuck, extra limbs — especially detail views |
| F13 | Trigger dependence | Concept appears only with `macci_myanmar_clothing`; plain prompts unchanged from base |
| F14 | Textile flatness | Silk/cotton weave reads as plastic/print; no thread texture in closeups |
| F15 | Stereotype/caricature | Exoticised posing, "tribal" styling, invented ceremony — automatic cultural-accuracy fail |

## Root causes by layer

### Base model
- SDXL prior for Burmese dress is weak; nearest neighbours (sari, chut thai)
  dominate — consistent with the observed SDXL result. FLUX-class prompt
  adherence is the reason for the base switch (see
  `model_architecture_comparison.md`), but FLUX quality here is **unmeasured**.
- Distilled schnell may respond less to LoRA than dev; rank/lr must compensate
  without overcooking.
- 512px training (T4 constraint) limits fine acheik weave the adapter can learn.

### Dataset
- Old LoRA set: 237 images vs 508 clothing records in MACCI; eligible pool
  after exclusions is 422 (see `improved_training_dataset_report.md`).
- Ethnic coverage is thin and uneven: eligible source-stated counts include
  Pa-O 24, Karen 19, Shan 14, Akha 5, Kachin 3, Chin 3, Mon 2, Lahu 2,
  Rakhine 1 (+1 "Arakanese" source term), Kayah 1. No group meets a 40-image
  standalone threshold → F05 blending is expected until data grows.
- 396/508 records have unspecified ethnic group; 418/508 unspecified garment
  type; 413/508 unspecified textile type (source-stated fields). Unlabelled
  diversity teaches "colourful cloth", not named garments.
- 86 excluded: 41 pending cultural review, 21 thanaka references with no
  garment named, 24 duplicate source-URL copies. Training on pending-review
  records would risk teaching wrong attribution.
- Resolution: 85/508 have min side <768px; 51 have max side <1024px.

### Captions
- 263/508 have generic template English captions; 219/422 eligible records
  still need recaptioning. Generic captions cannot teach wrap/knot/wave
  structure (F01–F03, F10).
- Burmese captions: 223 carry a machine-draft marker; only 39 unique values —
  not yet a reliable bilingual signal.
- If captions don't name the ethnic group/garment, the adapter cannot bind
  the concept to the prompt term (F05, F13).

### Training config
- Rank/alpha 16, lr 5e-5, 8 epochs, 512px (FLUX run): plausible underfit for
  fine pattern, or overfit to trigger token; only checkpoint comparison
  (epoch 2/4/6/8/final, same seeds) can tell.
- No scored checkpoint selection yet — "final" is not known to be best.
- Class imbalance (unspecified >> named ethnic dress) biases toward generic
  output unless sampling/caption weighting compensates.

## Diagnostic order (cheapest first)
1. Score base vs FLUX final, trigger on/off, seeds 0–3, on all 75 prompts.
2. Compare FLUX epoch 4 vs 8 vs final on acheik + Bamar categories (F03/F10).
3. Per-category Δ to localise F05 (ethnic) vs F01 (structure) failures.
4. Only then retrain: recaptioned 422 pool, higher resolution if hardware
   allows, rank/lr sweep — one variable at a time.
