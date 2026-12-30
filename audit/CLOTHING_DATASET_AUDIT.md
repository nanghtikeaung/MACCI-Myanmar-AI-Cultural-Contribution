# MACCI Audit Part C — Myanmar Traditional Clothing Dataset

Dataset: `nanghtikeaung/myanmar-traditional-clothing` (Hugging Face, public)
Local: `~/workspace/MACCI/myanmar-traditional-clothing/`
Audit date: 2026-12-30. Scope: 508 images, metadata only. No image was changed,
moved, renamed or deleted; no ethnicity was inferred from appearance or location.

## Verdict

Structurally sound (508/508 files present, SHA-256 all match, CSV = JSONL =
licence/source records, no orphan files, no exact-hash duplicates), but the
labelling was folder-only: there were no explicit ethnic / garment / textile /
period / confidence / review-status fields, licence counts in the card were
wrong, and several folder labels conflict with their own source dates/terms.
All fixable metadata issues were fixed locally and published (see §5); the
remaining issues need human cultural review, queued in
`CLOTHING_HUMAN_REVIEW_QUEUE.csv` (418 rows).

## 1. Inventory (verified)

| Check | Result |
|---|---|
| Images on disk / in metadata / on HF | 508 / 508 / 508 JPG (302.6 MB) |
| Missing files, orphan JPGs, SHA-256 mismatches | 0 / 0 / 0 |
| Exact-hash duplicates | 0 |
| Duplicate `source_url` (same source image, different resolution) | 24 pairs = 48 records, 24 redundant copies |
| `images.csv` vs `images.jsonl` vs `license_records.csv` vs `sources.csv` | 508 rows each, IDs and shared fields consistent |
| Folder counts vs README structure table | Match (unspecified 287, silk 50, weaving 29, shan 26, colonial 25, pao 24, karen 17, akha 10, kayah 10, embroidery 6, kachin 5, konbaung 5, rakhine 4, chin 3, mon 3, lahu 2, acheik 2; bamar male/female, pagan, ava empty) |
| Sources | Wikimedia Commons 345 + Commons search 43, Flickr 97, Met Open Access 16, RISD 3, Smithsonian 2, Internet Archive 2 |
| Human-verified (`human_verified=True`) | 18 (pilot records); 490 not human-verified — correctly not claimed otherwise in metadata |

## 2. Field audit (before fix)

Requested fields `ethnic / garment / textile / period / license / confidence /
review_status` did not exist as fields. Ethnicity/textile/era existed only
implicitly as folder + free-text `classification_basis`; `subcategory` is mostly
batch provenance (`expansion_batch_commons` 149, `traditional_clothing_crawl`
130, …), not garment type. `license` existed per record; `confidence` and
`review_status` did not exist at all.

### Findings

1. **Licence counts wrong in README / DATASET_CARD / LICENSE.** Card said
   CC BY-SA 4.0: 147, CC BY 2.0: 111, CC BY-SA 2.0: 59 and LICENSE.md said
   "(498 images)". Actual per-record counts: **CC BY-SA 4.0: 155, CC BY 2.0:
   112, Public domain: 85, CC BY-SA 2.0: 60, CC BY-SA 3.0: 44, CC0: 33,
   CC BY 4.0: 17, CC BY 3.0: 1, CC BY-SA 3.0 de: 1 = 508.** Fixed.
2. **`license_url` blank/`UNKNOWN` on 56 records** (Public domain 48,
   CC BY-SA 4.0 5, CC0 3). Canonical CC URLs filled for the 8 CC records
   (deterministic from licence name). The 48 public-domain records keep
   `UNKNOWN` and are flagged `license_url_missing_public_domain_basis_to_verify_on_source_page`
   — the PD basis must be verified on each source page, not asserted.
   No licence name was changed; no CC BY/BY-SA record lacks a creator.
   `attribution_required=False` = 118 = PD 85 + CC0 33, consistent.
   Creator blank/`UNKNOWN`: 11 records (all PD/CC0, flagged).
3. **Period/folder conflicts (6).** `historical/colonial` contains source dates
   **1976** (MACCI-001092, MACCI-001103, thanaka market photos) and **1961**
   (MACCI-005975, Ben-Gurion visit) — all mislabelled "(pre-1948)" in
   `classification_basis`; and a **1799** engraving (MACCI-000017, pre-colonial).
   `historical/konbaung` contains **1890s** (MACCI-000014) and **1895**
   (MACCI-000309) portraits, after the Konbaung dynasty ended in 1885.
   `period` now follows the source date; folders unchanged; flagged
   `folder_period_mismatch`.
4. **Kayan filed as Kayah (9).** `images/kayah/` holds 9 records whose source
   term is "kayan" (MACCI-001058/001073/001074/005957/010058–010061/010095) and
   only 1 "kayah". Kayan ≠ Kayah as a label. `ethnic_group` now records
   **Kayan**; folder unchanged; all 9 are Pending Cultural Review.
5. **Ethnic term not verifiable from recorded title (22).** Ethnic-folder
   records whose `classification_basis` term does not appear in the recorded
   title/original title, e.g. Shan: Inle Lake silk-weaving and Nyaung Shwe
   market photos (MACCI-005923/005924/005939/006386/006388/006403/000106/
   000226/000979/006026…), Mon: "Shwedagon Crown" (MACCI-001056), Rakhine:
   parrot-and-thanaka photo (MACCI-001264), Kachin: Mogaung panoramio
   (MACCI-000985, discovered via "Category:Nature of Kachin State" — location,
   not people), Akha: 5 Met "Ensemble" records (MACCI-010007–010011, term
   presumably in the Met culture field, not reproduced in metadata).
   These may be correct via source description/category, but that evidence is
   not in the dataset, and location-based labelling (Shan State / Inle) would
   be inference. All 22 → Pending Cultural Review, confidence Low.
6. **Source-stated ethnicity hidden by folder priority (8).** Historical-folder
   records whose source titles state a group: Shan (MACCI-000352, MACCI-005976),
   Karen (MACCI-001094, MACCI-001228), Padaung (MACCI-000268), Gaungto
   (MACCI-001102, MACCI-001140), Kekawngdu (MACCI-000292). Now captured in
   `ethnic_group` verbatim as source terms; Padaung/Gaungto/Kekawngdu →
   Pending Cultural Review (exonym / unidentified historical terms — not
   converted to a modern group name). "Arakanese" (2, in `images/rakhine/`)
   kept as `Arakanese (source term)`.
7. **Place-name trap avoided:** MACCI-000166 "Pangetkon, Shan Hills … Karen
   Hills" (basis `karen`) — ethnic_group = Karen, not Shan.
8. **Unspecified is the majority and is honest:** `images/unspecified/` 287;
   after the fix `ethnic_group=Unspecified` for **396/508 (78%)**. 28
   unspecified records say "Burmese" in the title — correctly not treated as
   Bamar; `images/bamar/` is empty because no source states Bamar. No record
   was re-labelled by inference in this audit.
9. **Garment/textile sparsity:** garment named in source title for only
   90/508 (Longyi 31, generic traditional dress 34, Robe 5, Ensemble 5,
   Htamein 4, Skirt 4, Sarong 2, Acheik htamein 1, Paso 1, Gaung baung 1,
   Trousers 1, Footwear 1); 418 Unspecified. 23 thanaka-titled records name
   no garment. Textile: Silk 56, Weaving 30, Embroidery 6, Acheik 3,
   Unspecified 413. `subcategory` should not be used as garment type.
10. **Captions:** `caption_my` has only 39 unique values for 508 records;
    223 carry the machine-draft marker "[စက်ဖြင့်ရေးသားထားသော မူကြမ်း၊
    လူစစ်ဆေးရန် လိုအပ်]" (flagged per record); top generic caption repeats
    166×. `caption_en` generic "…reference." suffix on 265. Bilingual-caption
    quality claims should not be made for the unreviewed majority.
11. **Duplicate source copies (24 redundant):** e.g. MACCI-000003/010137,
    MACCI-000014/010126, MACCI-006008/010155 — same `source_url`, lower
    resolution second copy, sometimes in a different folder than the first
    (MACCI-000226 shan vs MACCI-010132 unspecified). Flagged
    `duplicate_source_url_of:<first>`. Not deleted — removal needs owner
    approval and would change the published 508 count.
12. Minor: `publication_date` blank on 265; 11 images <400 px on a side;
    category values include `culture` 7 / `characters` 3 (Karen
    representative series, Northern Thailand) inside a clothing dataset.

## 3. Metadata fix applied

Added to `metadata/images.csv` and `metadata/images.jsonl` (all 508 rows),
derived only from source-stated terms in existing metadata:

- `ethnic_group` — Unspecified 396, Shan 28, Pa-O 24, Karen 19, Akha 10,
  Kayan 9, Kachin 5, Chin 3, Mon 3, Lahu 2, Rakhine 2,
  Arakanese (source term) 2, Gaungto (source term) 2, Kayah 1,
  Padaung (source term) 1, Kekawngdu (source term) 1. **No Bamar** (no source
  states it).
- `garment_type`, `textile_type`, `period` — as counted in §2.9/§2.3;
  `period` Unspecified 478, Colonial 21, Colonial (by source date) 2,
  Konbaung 3, Post-1948 3, Pre-colonial (1799) 1. Photo date alone was not
  treated as garment period.
- `license` — unchanged per record; 8 canonical `license_url`s filled
  (also synced in `license_records.csv`).
- `confidence` — High 16, Medium 170, Low 41, Unspecified 281.
- `review_status` — **Verified 16** (human-verified pilot records with no
  label conflict; MACCI-000014 and MACCI-000017 are human-verified images but
  Pending Cultural Review for their period/folder conflict),
  **Probable 170** (source-stated label, not yet human-reviewed),
  **Unspecified 281**, **Pending Cultural Review 41**.
- `audit_flags` — per-record machine-readable flags (counts: caption_my
  machine-draft 223, licence-URL PD basis to verify 48, duplicate source
  24+24, thanaka-no-garment 23, ethnic term not in title 22, creator
  unknown 11, kayan-in-kayah 9, ethnic hidden by folder priority 8,
  licence URL filled 8, folder/period mismatch 6, historical/exonym term 6).

README.md, DATASET_CARD.md, LICENSE.md: licence counts corrected to 508
total; new "Label fields and review status" section added to README/card.
Originals backed up in `audit/backup/clothing_pre_audit_2026-12-30/`.
Reproducible script: `audit/clothing_audit_fix.py`.

## 4. Human review queue

`CLOTHING_HUMAN_REVIEW_QUEUE.csv` — 418 rows (Verified excluded), with
`reviewer_decision` / `reviewer_notes` columns left blank:

| Priority | Rows | What |
|---|---|---|
| 1 | 41 | Pending Cultural Review: period conflicts (6), Kayan/Kayah (9), ethnic term unverifiable from title (22), Padaung/Gaungto/Kekawngdu terminology (4; overlaps) |
| 2 | 282 | `images/unspecified/` non-verified — confirm Unspecified or supply a source-stated label; never infer from appearance |
| 3 | 95 | Ethnic Unspecified but textile/period labelled — confirm Unspecified |

## 5. Publication

Metadata-only fix published to
https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing
(6 files: README.md, DATASET_CARD.md, LICENSE.md, metadata/images.csv,
metadata/images.jsonl, metadata/license_records.csv). No images changed,
moved or deleted; no licence name changed; no new ethnic label asserted
beyond source-stated terms. Commit:
[73b6fa01b61e4655096b9a110a953402a04028e3](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing/commit/73b6fa01b61e4655096b9a110a953402a04028e3)
(2026-12-30, verified remotely: 508 rows with new fields, review_status
Verified 16 / Probable 170 / Unspecified 281 / Pending Cultural Review 41,
508 JPGs unchanged).

## 6. Recommendations (need owner decision, not done)

1. Decide Kayan folder: create `images/kayan/` and move 9, or keep folder and
   rely on `ethnic_group`. Moving changes published paths.
2. Decide the 24 duplicate-source copies: remove second copies (508 → 484
   unique sources) or keep flagged.
3. Verify the 48 public-domain bases and 22 unverifiable ethnic terms on
   their source pages (Commons description/category, Met culture field);
   record the evidence in `classification_basis`.
4. Human-review priority-1 queue (41) with a cultural reviewer before any
   per-ethnic-group claim is made from this dataset; ethnic coverage is
   thin and skewed (Pa-O 24 and Shan 28 vs Chin/Mon 3, Lahu 2, Bamar 0).
5. Replace generic/machine-draft `caption_my` (223 flagged) before claiming
   bilingual captions dataset-wide.
