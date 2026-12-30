# MACCI Rights Verification Report — Audit Part B

License + data-quality forensic, 2026-12-30. Local data only:
`dataset_v1` (10,457 records/files) + `hf_release` metadata and files
(10,455 images). Nothing was deleted or modified; no blanket license is
claimed. Evidence files in this folder: `LICENSE_AUDIT.csv` (per image),
`duplicate_report.csv`, `missing_metadata_report.csv`,
`image_quality_report.csv`, `DATASET_STATISTICS.json`, `LICENSE_POLICY.md`.
Method: full SHA-256 recompute of every file, full decode + dimension/byte
check of every image, full recomputed 64-bit dHash near-duplicate scan
(Hamming ≤ 6, banding candidate generation — exact, not sampled), and
field-by-field metadata audit. `hf_release/data` files are hardlinks to
`dataset_v1/images` (same inode), so one hash covers both trees.

## 1. Status counts (per `LICENSE_AUDIT.csv`)

| Audit status | Records | In HF release |
|---|---:|---:|
| APPROVED (human-verified) | 20 | 20 |
| REVIEW_REQUIRED (screened, not human-verified) | 10,435 | 10,435 |
| EXCLUDED (creator decision, internal only) | 2 | 0 |
| **Total** | **10,457** | **10,455** |

Licenses (HF): CC BY-SA 4.0 4,036 · CC BY-SA 3.0 2,410 · CC BY 2.0 928 ·
Public domain 697 · CC BY 4.0 672 · CC BY-SA 2.0 596 · CC BY 3.0 535 ·
CC0 487 · CC BY-SA 2.5 es 78 · CC BY 2.5 5 · CC BY-SA 2.5 5 ·
CC BY-SA 3.0 de 3 · CC BY-SA 1.0 2 · CC BY 1.0 1.
ShareAlike total **7,130 (68.2%)**; attribution required **9,271 (88.7%)**.
Sources (HF): Wikimedia Commons 10,098 + Commons search 43, Internet
Archive 182, Flickr 97, Met Open Access 16, Internet Archive/Met 12,
Smithsonian 4, RISD 3.

## 2. Findings by severity

### CRITICAL — none
No NC/ND or non-allowlist license among downloaded records; no missing
files; no SHA-256 mismatch between metadata and file (10,457/10,457 match);
no exact-duplicate files; both EXCLUDED records (MACCI-000973,
MACCI-000980) are absent from the HF release; attribution flags are
consistent with license class for every record; `attribution_text` and
`source_url` present for every record.

### HIGH
1. **10,435 of 10,455 published images (99.8%) are REVIEW_REQUIRED, not
   human-verified** (`rights_status=review_required`,
   `human_verified=False`, no verifier/date), while the HF README says
   "each with verified provenance" and "rights-screened before download".
   The screening claim is supported (allowlist recorded per record); the
   "verified" claim is not. Fix the wording (see LICENSE_POLICY §5) or
   verify — do not leave both as they are. This is the single largest
   rights/reputation exposure in the release.
2. **Public-domain basis is undocumented per record for most PD items:**
   659 of 697 PD records have `license_url=UNKNOWN` (38 carry a PD-mark URL)
   and 79 have `creator=UNKNOWN`; 193 of 487 CC0 records have
   `creator=UNKNOWN`. PD/CC0 is exactly where a wrong source label does the
   most damage, because users will reuse without attribution. These 667
   `license_url_unknown` records should be first in the human-review queue,
   checking the basis on each source file page.
3. **ShareAlike weight:** 7,130 BY-SA records mean any adaptation,
   derivative dataset or (arguably) trained-model release inherits
   ShareAlike duties. Mirrors/LoRA releases must carry the per-record
   registry and a documented SA assessment (LICENSE_POLICY §6); a mirror
   labelled with any single permissive license would be a mislicense.

### MEDIUM
4. **Stale HF README tables.** License table says CC BY-SA 4.0 4,031 /
   Public domain 685 / CC0 468; actual packaged counts are 4,036 / 697 /
   487. Source table sums to 10,289, not 10,455 (Met/RISD/Commons-search/
   IA-Met rows missing). Category table and the 21,303 registry figure do
   match the packaged HF files. Regenerate all tables from metadata.
5. **`dataset_v1` sub-registries lag the release:** `license_registry.csv`,
   `source_registry.csv`, `annotation_registry.csv` in `dataset_v1` have
   10,421 rows — missing MACCI-010001–MACCI-010036 (the 36 garment-only
   additions) — and `registry_items.csv` has 21,267 vs 21,303 in HF.
   The HF copies are complete (10,455/10,455). Regenerate the local
   sub-registries from `assets.csv` so the internal tree is not the stale one.
6. **Near-duplicates:** 163 dHash pairs at Hamming ≤ 6 (36 at distance 0),
   plus 28 same-`source_url` groups (e.g. MACCI-000003/MACCI-010137, same
   Commons file re-downloaded). No exact file duplicates. Decide per pair:
   keep both with a note (different crop/resolution can be legitimate) or
   mark one EXCLUDED from future releases — do not silently delete.
   Full list in `duplicate_report.csv`.
7. **Missing metadata:** 1,248 records have a critical/important gap
   (`missing_metadata_report.csv`): creator UNKNOWN 313; license_url
   UNKNOWN 667; download_url missing 130; publication_date 553;
   source_description 489; dhash/source_sha1 missing 457/461 (the
   non-Commons batches). Annotation fields (clothing/colour/pose/etc.) are
   UNKNOWN for ~99.8% of records — only the 20 pilot records are fully
   annotated — and 9,976 captions are flagged `machine_draft_caption`.
   The card's "bilingual captions … refined through ongoing curation"
   wording is honest; any stronger annotation claim would not be.
8. **293 PNG files carry a `.jpg` name** (and `file_format` says jpeg/jpg):
   environment 205, characters 35, historical 22, architecture 18,
   culture 8, clothing 5. Decoders cope, but strict loaders/training
   pipelines may not. Rename/re-encode in a future versioned release with
   registry update, or document it in the card.

### LOW
9. Image quality otherwise clean: 0 decode failures; recorded dimensions
   and byte sizes match every file; long edge median 1,920 px, min 479,
   max 7,527; 214 images <1,000 px long edge (2 <512 px); 312
   grayscale/bilevel (mostly historical — expected); modes RGB 9,979 /
   L 307 / RGBA 159 / LA 5 / CMYK 4 / P 3; 3 files <30 KB. Total recorded
   size 8.06 GB. Per-image detail in `image_quality_report.csv`.
10. Registry hygiene is good: 21,303 discovery items in HF with
    rejected/withheld reasons preserved (8,261 rejected incl. 188
    "No restrictions" and 183 personality-restriction flags withheld from
    download — the gate is working and documented).

## 3. What was verified vs not

Verified locally, in full: file existence, SHA-256 integrity, decode,
dimensions, duplicates (exact + perceptual), license allowlist membership,
attribution-flag consistency, excluded-record absence, sub-registry
completeness, README-vs-package counts.
**Not** verified: whether each source page's license label is itself
correct (that is the pending human review, esp. PD/CC0), caption accuracy,
cultural identification, subject suitability (children/consent) beyond the
two already-excluded records. No external source was re-fetched in this
audit; license truth still rests on source metadata recorded at download.

## 4. Recommended order of fixes

1. Correct HF README wording + regenerate its tables (HIGH-1, MEDIUM-4) —
   same change on Kaggle/ModelScope/Zenodo/landing mirrors.
2. Human-review queue, PD/CC0-unknown-basis first (667), then creator-unknown
   BY/BY-SA (41), then the rest; flip status only on explicit creator
   approval per batch, recording verifier + date.
3. Regenerate `dataset_v1` sub-registries + registry from `assets.csv`.
4. Adjudicate the 163 near-duplicate pairs and 28 same-source groups.
5. Fix or document the 293 PNG-in-.jpg files in the next versioned release.
