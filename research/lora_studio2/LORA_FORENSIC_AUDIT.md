# MACCI LoRA Studio 2.0 — Forensic Audit (Modules 1+3+4)
Founder/curator: Nang Htike Aung (ORCID 0009-0006-4711-4533) · Local only, not published.
Main dataset: nanghtikeaung/myanmar-ai-cultural-dataset (10,455 images) ·
Clothing dataset: nanghtikeaung/myanmar-traditional-clothing (508 images).

## 1. Why 237 vs 508 — not an error, two different snapshots + inclusion rules
- Old LoRA set (2026-12-29, `lora/clothing/`, trigger `macci_myanmar_clothing`):
  **237 images** drawn from the then-current release.
  Categories: {'historical_clothing': 9, 'traditional_clothing': 9, 'culture': 4, 'clothing': 215}.
- Clothing dataset (rebuilt 2026-12-30 from the expanded 10,455-image release):
  **508 images** = all clothing-category records
  (481 in registry, minus excluded MACCI-000973) + title-match records.
  Categories: {'traditional_clothing': 9, 'historical_clothing': 9, 'culture': 7, 'clothing': 480, 'characters': 3}.
- Overlap: **235 record IDs**. Old-only: ['MACCI-000007', 'MACCI-000011']
  (both thanaka culture records, correctly absent from the clothing set).
  Clothing-only: **273**, of which 265 are new
  MACCI-010xxx records added by the v11–v14 crawls after the LoRA set was frozen,
  and 8 are Karen "traditional attire" records the old selection skipped.
- Conclusion: the LoRA never saw ~54% of today's clothing data — but see §3:
  most of the new records carry generic template captions, so simply
  retraining on all 508 would trade quantity for caption quality.

## 2. Duplicates & leakage
- Exact SHA-256 duplicates: **0 groups in the 508**,
  0 in the old 237; all 508 file hashes match metadata
  (mismatches: 0).
- **Hidden duplicates exact-SHA misses: 24 source_url
  pairs (24 extra copies)** — the same Commons
  image re-harvested in v11–v14 under a new MACCI-010xxx ID with a different
  rendition, hence a different SHA. Training on both double-weights those images;
  a random split would leak them across train/test. Studio 2.0 excludes the
  later copy of each pair (see excluded_records.csv).
- Old training had **no train/val/test split at all** (all 237 trained; eval was
  3 fixed prompts, same seed). Studio 2.0: one global deterministic 80/10/10
  split, grouped by normalised (original_title, creator) series cluster;
  subsets inherit the same assignment, so no record or series frame can appear
  in two splits or leak between subsets. Split A: {'train': 337, 'val': 43, 'test': 42}.

## 3. Captions — the main quality problem
- Old 237 captions: all unique, trigger first in 237/237,
  descriptive, identical to caption_en. But garment words are sparse
  (longyi in 14, htamein 3, acheik 2, gaung baung 1) — the trigger had to carry
  the whole concept, consistent with the pale/blurry SDXL result.
- 508 set: **263 caption_en are the generic template**
  "…Myanmar traditional clothing / textile reference." (all MACCI-010xxx);
  caption_my has only **39 unique values for 508 images**
  and 223 carry a machine-draft marker.
  Neither is trainable as-is. Studio 2.0 rebuilds captions from source-stated
  structured slots (captions/caption_template.md), flags
  219 eligible records
  `generic_template_needs_recaption`, and marks generic Burmese captions
  UNKNOWN pending human captioning. Recaptioning those images from the pixels
  is the single highest-value next step before any retrain.

## 4. Labels (source-stated only; ethnicity never inferred)
- Ethnic group stated: 112/508;
  Unspecified 396. Garment stated:
  90/508. Textile stated:
  95/508. Period stated:
  30/508.
- Review status: {'Verified': 16, 'Pending Cultural Review': 41, 'Unspecified': 281, 'Probable': 170}; human-verified only 18/508.
  41 Pending Cultural Review records (incl. 35 with a stated ethnic term that
  could not be verified from the source title) are held out of training.
- 23 thanaka-reference records name no garment;
  held out of the clothing pool (they teach thanaka, not clothing).
- Audit flags present on 302/508 records — carried into every
  manifest row so nothing is silently cleaned.

## 5. Licences
- 508 mix: {'CC BY-SA 3.0': 44, 'CC BY 2.0': 112, 'Public domain': 85, 'CC BY-SA 4.0': 155, 'CC0': 33, 'CC BY-SA 2.0': 60, 'CC BY 4.0': 17, 'CC BY 3.0': 1, 'CC BY-SA 3.0 de': 1}. ShareAlike is the majority; eligible pool A still
  contains 213 CC BY-SA records — a permissively-licensed LoRA
  would need the PD/CC0/CC BY subset only, or release under CC BY-SA with
  attribution (unchanged caution from lora/README.md; legal advice before
  commercial licensing). 48 records (all Public domain)
  lack a license_url — PD basis to verify on the source page.
  Creator UNKNOWN on 11 records. Per-record licence, URL,
  creator, source and attribution are in every subset manifest.

## 6. Resolution
- 508: min-side <512px on 21, <768px on 85,
  max-side <1024px on 51. Old 237 were resized to max 1024px
  (134/237 have min-side <768px). FLUX run trained at 512px — below the native
  detail of most sources; Studio 2.0 should train at 768–1024px with bucketing
  and drop or down-weight the <512px min-side records.

## 7. Studio 2.0 subsets (eligible pool A = 422; excluded 86: {'pending_cultural_review': 41, 'thanaka_reference_no_garment_named': 21, 'duplicate_source_url_copy': 24})
| Subset | Eligible | Threshold | Verdict | Splits |
|---|---|---|---|---|
| A_general | 422 | 50 | trainable | {'train': 337, 'val': 43, 'test': 42} |
| B_textile_weaving | 88 | 50 | trainable | {'train': 71, 'test': 3, 'val': 14} |
| C_ethnic_pooled | 75 | 50 | trainable pooled only | {'train': 60, 'val': 8, 'test': 7} |
| D_historical | 19 | 50 | **INSUFFICIENT — candidates only** | — |
- Ethnic eligible counts: {'Kachin': 3, 'Shan': 14, 'Karen': 19, 'Akha': 5, 'Chin': 3, 'Arakanese (source term)': 1, 'Lahu': 2, 'Rakhine': 1, 'Mon': 2, 'Kayah': 1, 'Pa-O': 24}. No single group reaches the
  40-image standalone threshold, so **no per-ethnic
  LoRA**; C is one pooled subset with the source-stated group named in the caption.
- Historical: only 19 eligible (19 colonial/konbaung
  after holding Pending records) — use as evaluation/mixed-training material
  inside A, not a standalone LoRA, until more source-verified historical
  records are added.
- Old SDXL (12 epochs, rank 32, lr 1e-4, 1024px, batch 1×accum 4, fp16) and
  FLUX.1-schnell (8 epochs, rank 16, lr 5e-5, 512px) both trained on the same
  237 with no held-out set; FLUX checkpoints in lora/output_flux/ remain
  eval-pending. Neither result can be compared fairly until evaluated on the
  Studio 2.0 test split with identical prompts/seeds.
- Preserved untouched: lora/MACCI_LoRA_Training_Colab.ipynb, lora/clothing/,
  lora/output/, lora/output_flux/. Nothing published, nothing deleted.
