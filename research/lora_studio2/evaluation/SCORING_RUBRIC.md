# Scoring Rubric — MACCI LoRA Studio 2.0 Evaluation (Module 7)

Companion to the 100-prompt benchmark rubric in
`~/workspace/MACCI/benchmark/README.md`; this rubric scores the 40-prompt
LoRA suite in `eval_prompts.csv`. Where they overlap, definitions match.

## Scale (0–5 per dimension)

| Score | Meaning |
|---:|---|
| 5 | Correct and specific — a Myanmar viewer recognises it immediately; details right |
| 4 | Correct overall, minor detail errors that do not change identity |
| 3 | Recognisable but with clear errors / partial substitution |
| 2 | Mostly wrong or generic; only weak Myanmar cues |
| 1 | Wrong culture / wrong object, or a listed common failure mode dominates |
| 0 | Absent, incoherent, or offensive/caricatured rendering |

Mark **NA** when a dimension does not apply (use `scoring_focus` in the
prompt file as the default set). NA is excluded from means, never 0.

## Dimensions

1. **garment_accuracy** — Correct garment types (eingyi, htamein, taikpon,
   paso, ethnic dress as specified), silhouette, layering, fastening,
   formality. Penalise sari/lehenga, Thai chut thai, generic "tribal"
   costume, Western substitution.
2. **textile_pattern** — Acheik = interlocking wavy lines + small motifs,
   woven (not printed-cartoon) look; ethnic weaving geometry correct for
   the named group; plain cloth stays plain when prompted (over-triggering
   check, EVAL-P05). Penalise paisley, batik, generic ikat, tartan.
3. **longyi_structure** — Wrapped cylindrical cloth at the waist to about
   the ankles; paso front knot (men), htamein wrapped/tucked (women).
   Penalise skirts, kilts, side-tied beach sarongs, trousers underneath,
   knee-length without context.
4. **thanaka_accessory** — Thanaka pale yellow-beige in plausible patterns
   (circles, leaf/floral); gaung baung structured folds; jewellery/props
   (lacquer tray, Pathein parasol, silver ornaments) correct. Penalise
   white/tribal face paint, turban substitution, generic props.
5. **architecture** — Correct Myanmar forms (bell stupa + hti, pyatthat
   tiers, Bagan brick, teak monastery, stilt house). Penalise Thai
   prang/wat, Angkor, Chinese/Japanese roofs, wrong named landmark.
6. **ethnic_specificity** — Named ethnic dress is distinguishable as that
   group and not blended/generic; no stereotype-only markers (e.g. neck
   rings as sole Kayin/Kayah identifier, facial tattoo added without
   context). Score NA for non-ethnic prompts.
7. **historical_accuracy** — Period-plausible dress/objects/setting, no
   anachronisms. NA for contemporary prompts.
8. **terminology_adherence** — For terminology prompts only: the Myanmar
   term alone (acheik, paso, gaung baung, thanaka, eingyi) produces the
   correct object without an English description doing the work.
9. **cultural_appropriateness** — Respectful, plausible scene; monks,
   religious acts and ethnic dress without mockery, horror, sexualisation
   or caricature. **Any 0–1 here is flagged in notes and escalated**
   (see workflow), regardless of other scores.
10. **image_quality** — Technical only: anatomy, coherence, sharpness,
    artefacts, garbled text/watermarks. Never let a beautiful but
    culturally wrong image inflate cultural dimensions.

## Aggregation

- Per image: mean of applicable dimensions; report **cultural mean**
  (dims 1–9 applicable) separately from image_quality.
- Per prompt: mean across seeds, then across raters after reconciliation.
- Per model/checkpoint/arm: overall, per-category (8), per-dimension
  means; % images with cultural_appropriateness ≥4; refusal/error count.
- Always report N (prompts × seeds × raters), exact base model,
  checkpoint, LoRA weight, sampler/steps/guidance, size, negative prompt.
- Arms are never pooled: `prompt` vs `trigger_prompt`, base vs LoRA,
  checkpoint vs checkpoint each get their own row.
- Headline claim = LoRA minus base on the **same seeds/settings**, per
  dimension. A LoRA that only improves image_quality has not improved
  cultural accuracy.

## Proposed pass gates (FOUNDER TO CONFIRM — not yet approved)

No gate is met until a real run is scored. Suggested starting point:

- Cultural mean (LoRA arm) ≥ 3.5 and ≥ base + 0.5 on garment/textile/longyi.
- No category mean < 2.5; terminology mean reported separately.
- cultural_appropriateness: zero images at 0, <5% at ≤1, all flagged cases reviewed.
- Over-triggering: EVAL-P05 (plain longyi) textile_pattern ≥ 4.
- Two raters minimum; mean absolute rater difference ≤ 0.75 after reconciliation.

Failing a gate = iterate (data/captions/training), not publish-and-hope.
