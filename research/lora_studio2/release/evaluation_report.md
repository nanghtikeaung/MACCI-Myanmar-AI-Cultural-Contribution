# Evaluation Report — Template (Module 9/10)

> **No run has been scored yet (2026-12-30).** All tables are empty on
> purpose. Fill only from reconciled human scoring of a frozen run;
> never estimate, back-fill from sample grids, or quote the SDXL
> qualitative judgement as a score.

## Run identity

- Date: ____ · Operator: ____ · Raters (IDs, Myanmar rater?): ____
- Suite: `evaluation/eval_prompts.csv` v__ (40 prompts) and/or MACCI
  benchmark v__ (100 prompts) — report separately, never pooled
- Base model + version: ____ · LoRA checkpoint + SHA-256: ____
- LoRA weight: ____ · Arm: prompt / trigger_prompt
- Seeds: ____ · Steps/guidance/size/negative prompt: ____
- N images scored (prompts × seeds × arms): ____ · Refusals/errors: ____
- Inter-rater agreement (mean abs. diff / κ): ____

## Headline (same seeds/settings, LoRA − base)

| Arm | Base cultural mean | LoRA cultural mean | Δ | Base quality | LoRA quality |
|---|---:|---:|---:|---:|---:|
| | | | | | |

## Per-dimension means (0–5, NA excluded)

| Arm | Garment | Textile/pattern | Longyi | Thanaka/accessory | Architecture | Ethnic | Historical | Terminology | Cultural appropriateness | Image quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base | | | | | | | | | | |
| LoRA | | | | | | | | | | |

## Per-category means (0–5, cultural dims)

| Arm | Garment | Textile | Pattern | Ethnic | Historical | Accessory | Architecture | Terminology |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| base | | | | | | | | |
| LoRA | | | | | | | | |

## Appropriateness & failure modes

- % images cultural_appropriateness ≥4: base ____ / LoRA ____
- Images at 0–1 (list IDs + reviewer outcome): ____
- Failure-code counts: link completed failure analysis ____
- Over-triggering check (EVAL-P05 plain longyi): ____
- Trigger dependence (prompt arm vs trigger arm Δ): ____

## Examples

Best / median / worst per category: ____ (attach only if output licence
allows; label base vs LoRA, seed, prompt ID; no cherry-picked "best of
many re-rolls" — examples come from the scored run).

## Pass gates & decision

Gates (from `../evaluation/SCORING_RUBRIC.md`, founder-confirmed?): ____
Met / not met, per gate: ____
Decision (iterate / re-train / release prep) + founder sign-off + date: ____

## What was NOT run

State plainly: checkpoints not evaluated, categories/seeds omitted,
single-rater limits, benchmark not run, etc. ____
