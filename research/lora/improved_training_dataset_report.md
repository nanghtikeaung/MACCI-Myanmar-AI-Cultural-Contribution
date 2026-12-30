# MACCI LoRA — Improved Training Dataset Report

Founder: Nang Htike Aung · ORCID 0009-0006-4711-4533 · Date: 2026-12-30
Source: `~/workspace/MACCI/lora_studio2/dataset_stats.json` (+ FINAL_REPORT.md),
audited 2026-12-30. Figures below are copied from that audit, not re-estimated.

## Headline numbers
| Set | Images | Notes |
|---|---|---|
| Old LoRA training set | **237** | SDXL run judged not acceptable; FLUX run trained on same pool, unevaluated |
| MACCI clothing pool | **508** | 235 overlap with old set; 273 clothing-only records; 2 old-only (MACCI-000007, MACCI-000011) |
| Eligible pool A (general) | **422** | After exclusions below; splits train 337 / val 43 / test 42 |
| Excluded | 86 | 41 pending cultural review · 21 thanaka reference, no garment named · 24 duplicate source-URL copies |

The improvement path is 237 → 422 eligible (+78%), with the 41 pending-review
records held out until human cultural review clears them — never auto-approved.

## Subsets (from lora_studio2)
| Subset | Eligible | Trainable standalone (≥50) | Splits (train/val/test) |
|---|---|---|---|
| A general | 422 | Yes | 337/43/42 |
| B textile/weaving | 88 | Yes | 71/14/3 |
| C ethnic pooled | 75 | Yes (pooled only) | 60/8/7 |
| D historical candidates | 19 | **No** — insufficient data | 15/1/3 |

No ethnic group meets the 40-image standalone threshold. Eligible
source-stated ethnic counts: Pa-O 24, Karen 19, Shan 14, Akha 5, Kachin 3,
Chin 3, Mon 2, Lahu 2, Rakhine 1 (+1 "Arakanese" source term), Kayah 1.
Per-group LoRAs are not justified yet; pooled training + per-category
benchmark scoring is the honest route.

## Quality issues the improved set must fix
- **Captions:** 263/508 generic template English captions; in eligible pool
  A, 203 descriptive vs **219 generic, needs recaptioning**. Burmese captions:
  223 machine-draft markers, 39 unique values. Recaption with documented
  terminology (paso/htamein/eingyi/taikpon/gaung baung/acheik) and
  source-stated ethnic/period terms only.
- **Unspecified fields (source-stated):** ethnic group 396/508, garment type
  418/508, textile type 413/508, period 478/508. Fill only from sources/
  review, never by inference from appearance.
- **Resolution:** 21 images min side <512px, 85 <768px, 51 max side <1024px —
  flag for 512px vs 768/1024px training decision.
- **Duplicates:** 24 duplicate source-URL groups (extra copies excluded);
  0 duplicate SHA-256 in either set; 0 file/metadata SHA mismatches.
- **Review status (508):** Verified 16, Probable 170, Pending Cultural
  Review 41, Unspecified 281; human_verified true: 18. Do not describe the
  pool as human-verified.
- **Audit flags:** 302/508 records carry non-empty audit flags; 23 thanaka
  records name no garment (21 excluded from pool A).

## Licences
508 pool: CC BY-SA 4.0 155, CC BY 2.0 112, Public domain 85, CC BY-SA 2.0 60,
CC BY-SA 3.0 44 (+1 de), CC0 33, CC BY 4.0 17, CC BY 3.0 1. Eligible pool A:
ShareAlike 213/422 (majority). 48 records lack a licence URL and 11 have
unknown creator in the 508 pool — resolve before any release. Clothing-weight
release terms remain a pending founder decision (full-set CC BY-SA with
attribution vs retrain on PD/CC0/CC BY subset).

## Recommended next steps
1. Score existing FLUX checkpoints on the 75-prompt benchmark before retraining.
2. Recaption the 219 generic-caption eligible records; human-review the 41 pending.
3. Retrain on pool A (422) with manifest hash + config logged; compare against
   237-set checkpoint on identical seeds/prompts.
4. Grow thin categories (Kayah, Rakhine, Mon, Chin, Kachin, historical) from
   permissioned sources only; keep per-record rights.
