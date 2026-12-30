# MACCI Audit Part E — Cross-Platform Consistency

**Date:** 2026-12-30 (checks ~09:04 UTC / 15:34 Asia/Yangon)
**Scope:** GitHub, Hugging Face main + clothing subset, Zenodo DOI
`10.5281/zenodo.25744373`, Kaggle, SSRN `7885340`, landing
`nanghtikeaung.github.io`, ORCID `0009-0006-4711-4533`.
**Method:** read-only connector APIs (Hugging Face tree verify, Kaggle
`dataset-view`, Zenodo record `verify` — Zenodo was **not** modified),
public web fetch of GitHub / Hugging Face / landing pages, and local
registry/metadata recounts in `~/workspace/MACCI/`.
**Not verified live:** SSRN 7885340 (no search-index hit for the ID or the
paper title; no local record of the submission) and the ORCID public page
(fetch returned no extractable text). Zenodo's web page returned 403 to the
fetcher, but its API record verified cleanly. Those gaps are findings, not
assumptions — see E-09/E-10.

## Executive summary

The current release is consistent at the headline level on five platforms:
**10,455 public images / 21,303 registry items / 508-image clothing subset**,
same creator, same ORCID, same DOI, same "mixed per-record licenses, no
blanket license" message. The inconsistencies are in **versioning and
provenance language**, not in the headline count:

1. **"v1.0" now means two different datasets.** Zenodo v1.0 = 9,998 images
   (frozen 2026-12-29/30). The landing page and every `CITATION.cff` label
   the current 10,455-image release "v1.0" and cite the Zenodo DOI for it,
   although 457 of those images are not in the DOI archive.
2. **Only 20 of 10,455 public records are human-verified/approved**;
   10,435 are `review_required`. The paper (SSRN draft) says this plainly;
   the dataset cards, GitHub and landing page say "verified provenance /
   curated" without the status breakdown.
3. **Statistics tables lag the totals.** Hugging Face main's license table
   sums to 10,419 and its source table to 10,289 (not 10,455); the clothing
   card's license list sums to 498 (not 508).
4. **License labels differ per platform** (`other`, `other-open`,
   `NOASSERTION`, Kaggle `Unknown`) and the *documentation* license is
   stated three different ways (custom GitHub terms vs CC BY-SA 4.0 on
   Kaggle vs CC BY 4.0 for clothing docs).
5. **SSRN and ORCID are not cross-linked** from any other platform, and the
   local paper draft still says "Not yet submitted to SSRN" with stale
   counts (10,034 / 20,846).

## Record states — discovered / collected / verified / approved / excluded

Recounted 2026-12-30 from `hf_release/metadata/registry_items.csv` (21,303
rows) and `assets.csv` (10,455 rows). These five states must not be
conflated in public copy:

| State | Count | Source of truth | Meaning |
|---|---:|---|---|
| Discovered (registry) | 21,303 | `registry_items.csv` | Every candidate ever screened |
| Rejected at screening | 8,261 | status `rejected` | No relevance keyword (4,829), mime, title exclusion, license not in allowlist, restrictions flagged, too small, children as subjects, etc. |
| Discovered, not collected | 2,585 | `discovered_eligible_not_downloaded` 2,035 + `discovered_metadata_only` 550 | Passed screen or metadata-only; **not** in any release |
| Collected (downloaded) | 10,457 | `downloaded_review_required` 10,437 + `downloaded_approved` 20 | Downloaded after rights screen |
| Excluded from public release | 2 | MACCI-000973, MACCI-000980 (flagged; absent from HF tree verify) | Collected but withheld — explains 10,457 collected vs 10,455 public |
| **Public release** | **10,455** | HF tree verify: 10,472 files, 10,455 images | What HF/Kaggle/GitHub/landing describe |
| Human-verified | 20 | `human_verified=True`, verified by Nang Htike Aung 2026-12-29 | Pilot batch only |
| Approved (`rights_status`/`quality_status`) | 20 | `approved` / `approved_human_verified` | Same 20 records |
| Public but `review_required` / `pending_human_review` | 10,435 | `assets.csv` | Rights-screened from source metadata; **not** record-by-record human reviewed |

Growth path (local integration files): 9,998 (Zenodo v1.0) → +36 garment
images = 10,034 → +130 = 10,164 → +97 Flickr = 10,261 → +194 Internet
Archive = **10,455**; registry 20,846 → 20,882 → 21,012 → 21,109 → **21,303**.

## Platform snapshot

| Platform | URL / ID | Count shown | Version shown | License label | Citation / DOI | Links out to |
|---|---|---|---|---|---|---|
| HF main | `nanghtikeaung/myanmar-ai-cultural-dataset` | 10,455 images, 21,303 registry (API tree: 10,472 files, README+CITATION+6 metadata present, excluded 000973/000980 absent) | none in card; `CITATION.cff` v1.0, 2026-12-29 | `license: other`; per-record table (stale, see E-04) | DOI 10.5281/zenodo.25744373 + Zenodo record | clothing subset, ORCID, HF/GitHub profiles. No GitHub repo, Kaggle, landing, SSRN |
| HF clothing | `nanghtikeaung/myanmar-traditional-clothing` | 508 images (folder table sums to 508); "rebuilt from 10,455 / 21,303" | none | `license: other`; per-record list sums to 498 (E-04); docs CC BY 4.0 | DOI 10.5281/zenodo.25744373 (see E-02) | HF main, DOI, ORCID. No GitHub/Kaggle/landing |
| GitHub | `nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution` (public, 18 commits, head `dfbad1c…`, 0 releases/tags) | 10,455 public, 21,303 registry, clothing 508 | none; `CITATION.cff` v1.0 with **stale abstract 9,998 / 20,846** | `Other (NOASSERTION)`; custom docs/code LICENSE, images explicitly excluded | BibTeX: publisher=Hugging Face + DOI; ORCID in note | HF main, clothing, DOI, ORCID, LinkedIn. No Kaggle, landing, SSRN |
| Zenodo | DOI 10.5281/zenodo.25744373, record 25744373 | v1.0 archive: 32 zip parts, 9,998 images (per local package info; API lists 32 files with MD5s) | **v1.0** in title | `other-open` | Creator "Aung, Nang Htike", affiliation Independent Researcher, ORCID 0009-0006-4711-4533 | Not checked beyond API metadata (web fetch 403); **not modified** |
| Kaggle | `nanghtikeaung/macci-myanmar-cultural-dataset` (id 15001027, public, **version 8**, updated 2026-12-30T08:44Z, 92,572,585 bytes) | Subtitle + description: 10,455 full on HF, metadata+samples mirror, 21,303 registry, clothing 508; 36 sample images + 3 contact sheets locally (39 files) | Kaggle v8 (platform counter, no MACCI version label) | API `licenseName: Unknown` despite description claiming CC BY-SA 4.0 for curation/docs (E-05) | DOI + Zenodo record, ORCID | HF main, clothing, GitHub repo, landing, DOI — most complete link set; no SSRN |
| Landing | `https://nanghtikeaung.github.io/` | 10,455 public, 21,303 registry, clothing 508; heading **"MACCI Dataset v1.0"**; JSON-LD Dataset name also "…Dataset v1.0" with DOI as identifier | **v1.0 (wrong for 10,455)** | Per-record PD/CC0/CC BY/CC BY-SA in prose + JSON-LD | DOI + Zenodo record; Person JSON-LD identifier = ORCID | HF main, clothing, GitHub, DOI, ORCID, HF/GitHub/LinkedIn/Facebook profiles. No Kaggle, SSRN |
| SSRN | 7885340 (per task) | **Unverified.** Local draft `paper/paper.md`: 10,034 HF / 9,998 Zenodo / 20,846 registry, header "Not yet submitted to SSRN" | Draft 2026-12-30 | Per-record; honest status breakdown (20 approved, rest `review_required`) | DOI cited; ORCID on title page | (draft) HF + DOI. Nothing links **to** SSRN |
| ORCID | 0009-0006-4711-4533 | **Unverified live** (fetch: no extractable text). Local draft `identity/02_orcid_profile.md` still says "DRAFT (not registered)" — stale | — | — | Same iD on HF main, clothing, GitHub, Kaggle, landing JSON-LD, Zenodo creator, all CITATION.cff | Unknown; Zenodo→ORCID Works auto-import not confirmed |

## Severity table

Severity: **High** = misleads a citing/reusing researcher; **Medium** =
inconsistent or stale metadata a careful reader will trip on; **Low** =
cosmetic/discoverability.

| ID | Severity | Finding | Evidence | Recommended fix (owner decision where noted) |
|---|---|---|---|---|
| E-01 | **High** | "v1.0" labels two different datasets; DOI cited for images not in the archive | Landing heading + JSON-LD: "Dataset v1.0 — 10,455 images", identifier = DOI. Zenodo v1.0 = 9,998. All `CITATION.cff` (HF/Kaggle/GitHub): version 1.0, date 2026-12-29, DOI — shipped with the 10,455 release. 457 current images post-date the archive | Give the current release its own version label everywhere (e.g. freeze as v1.1/v1.4 — registry reasons already use v1.2/v1.3/v1.4 crawl names) and state "Zenodo DOI archives v1.0 (9,998); current HF release is vX (10,455)". Optionally publish a new Zenodo version (separate approval; not done here) |
| E-02 | **High** | Clothing subset cites the DOI as its citation, but the 508-image subset was rebuilt from the 10,455 release and is not in Zenodo v1.0 as a structured subset | Clothing card: "Rebuilt from the full MACCI release of 10,455" + citation = DOI only. Kaggle/GitHub repeat 508 + DOI adjacency | Cite as "subset of MACCI vX (HF), parent dataset archived at DOI … (v1.0, 9,998)" until a Zenodo version contains it |
| E-03 | **High** | Verification language overstates status on cards/landing/GitHub | "verified provenance", "curated images", "every record is rights-screened" vs metadata: 20/10,455 human-verified/approved, 10,435 `review_required`/`pending_human_review`. Only the paper draft states the breakdown. HF card softens to "captions refined through ongoing curation" | Add one explicit status line to HF main, clothing, GitHub, Kaggle, landing: "20 records human-verified/approved (2026-12-29 pilot); 10,435 rights-screened from source metadata, flagged review_required pending human review; 2 flagged records excluded." Keep "verified provenance" only if defined as source/license provenance, not human verification |
| E-04 | Medium | Statistics tables don't sum to headline totals | HF main license table sums 10,419 (actual metadata: CC BY-SA 4.0 4,036 not 4,031; Public domain 697 not 685; CC0 487 not 468 — the +36 garment batch never entered the table). HF source table sums 10,289 and omits Met Open Access (16), RISD (3), Wikimedia Commons search (43) etc. (actual: Wikimedia 10,098 + search 43, Internet Archive 182+12, Flickr 97, Smithsonian 4, Met 16, RISD 3). Clothing license list sums 498 (actual: CC BY-SA 4.0 155 not 147; CC BY 2.0 112 not 111; CC BY-SA 2.0 60 not 59). Category table is correct (sums 10,455) | Regenerate all three tables from `license_registry.csv`/`source_registry.csv`/`license_records.csv` at each release; add a sum check |
| E-05 | Medium | License labels + documentation license differ per platform | HF `other`, Zenodo `other-open`, GitHub `NOASSERTION`, Kaggle API `Unknown` (description claims CC BY-SA 4.0 — known Kaggle API quirk, documented in connector notes). Docs license: GitHub custom attribution terms vs Kaggle CC BY-SA 4.0 vs clothing docs CC BY 4.0 vs HF "original contribution offered for research use with citation" (no named license) | Pick one named license for original curation/annotation/docs and state it identically everywhere; keep per-record image licenses as the governing layer. On Kaggle, keep the in-description statement (API label may stay Unknown) |
| E-06 | Medium | GitHub metadata stale/incomplete vs its own README | `CITATION.cff` abstract: 9,998 images / 20,846 registry; `repository-code` points to the profile, not the repo; `url` = HF (HF/Kaggle CITATION use the DOI). README sources list only Wikimedia + Smithsonian, omitting Flickr (97), Internet Archive (194), Met/RISD. Contents table omits `benchmark/`, `glossary/`, `lora/` which exist in the repo. No releases/tags to anchor a version | Refresh CITATION.cff, source list and contents table; tag the current state (e.g. `v1.4` or chosen label) so GitHub has a citable snapshot |
| E-07 | Medium | HF dataset viewer broken | HF main page: "dataset viewer is not available… Invalid string class label lora" (StreamingRowsError). No `lora` category exists in `metadata.jsonl` (8 categories, sums correct), so the viewer is likely inferring a class label from a folder/field outside `data/` | Configure viewer explicitly (or exclude non-data paths) and re-check; until fixed, the card should not imply browsable rows |
| E-08 | Medium | Paper/SSRN counts stale; SSRN not integrated | Local draft: 10,034 / 20,846, "Not yet submitted", FLUX LoRA "still running". Current: 10,455 / 21,303. No platform links to SSRN 7885340; no local record of submission ID/URL/date | Confirm SSRN 7885340 is this paper, record its URL locally, add it to landing/GitHub/HF/Kaggle, and post an SSRN revision (or an explicit "counts as of 2026-12-30, release has since grown to 10,455" note) |
| E-09 | Medium | ORCID live state unverified; local draft stale | Public page fetch returned no text; `identity/02_orcid_profile.md` still "DRAFT (not registered)" although the iD is published on 6 platforms and in Zenodo creator metadata. Works list (dataset DOI, SSRN) unconfirmed | Manually confirm ORCID Works contains the Zenodo DOI (and SSRN when live), add HF/GitHub/landing as websites/works, update the local draft status |
| E-10 | Low | Link graph is hub-and-spoke with missing spokes | Kaggle links everywhere except SSRN; HF main lacks GitHub repo/Kaggle/landing; GitHub lacks Kaggle/landing; landing lacks Kaggle; clothing lacks GitHub/Kaggle/landing; nobody links SSRN. Search engines have not indexed the new pages yet (searches for the repo/SSRN/landing returned no MACCI hits) | Add a standard "MACCI elsewhere" link block (HF main, clothing, GitHub, Kaggle, Zenodo DOI, landing, SSRN, ORCID) to every surface |
| E-11 | Low | Citation format drift | GitHub BibTeX: publisher=Hugging Face + DOI (conflates the two). HF prose citation: no version. Clothing citation: subset title + parent DOI. CITATION.cff `url` differs GitHub (HF) vs HF/Kaggle (DOI) | One canonical citation block (author, title, version, year, DOI for archived version, HF URL for current version, ORCID, per-record credit note) reused verbatim |
| E-12 | Low | Minor data-quality flags visible cross-platform | `license_url` = `UNKNOWN` for 647 records and blank for 20 in license registry (clothing: UNKNOWN 36, blank 20); Kaggle "36 sample images" vs 39 files in `samples/` (36 + 3 contact sheets — description does say "and contact sheets", so consistent but easy to miscount); HF card mixes comma/no-comma numerals (10455 vs 21,303 elsewhere) | Fill or explicitly annotate UNKNOWN license URLs; keep numeral style consistent |

## What is consistent (verified)

- Creator identity everywhere: Nang Htike Aung, independent researcher,
  ORCID 0009-0006-4711-4533 (including Zenodo creator metadata via API).
- DOI `10.5281/zenodo.25744373` spelled identically on HF main, clothing,
  GitHub, Kaggle, landing (incl. JSON-LD), paper draft, all CITATION.cff.
- Headline counts 10,455 / 21,303 / 508 agree across HF main (API tree
  count), HF clothing, GitHub README, Kaggle v8 description, landing page.
- Excluded records MACCI-000973 / MACCI-000980 absent from the HF tree.
- Core licensing message identical in substance: no blanket license over
  third-party images; per-record PD/CC0/CC BY/CC BY-SA; ShareAlike honoured;
  no partnership/endorsement claimed (HF, Kaggle; GitHub/landing equivalent).
- Kaggle mirror honestly labelled metadata+samples only, full data on HF.
- Zenodo record intact: 32 parts listed by API with sizes/MD5s, title
  carries "v1.0", license `other-open`. **No Zenodo modification was made.**

## Priority order

1. E-01/E-02 version labelling (decide current version name; fix landing,
   CITATION.cff ×3, clothing citation) — before any further outreach.
2. E-03 status-breakdown line on all cards (20 verified/approved vs 10,435
   review_required vs 2 excluded).
3. E-04 regenerate statistics tables from registries.
4. E-08/E-09 confirm SSRN 7885340 + ORCID Works, then cross-link (E-10).
5. E-05/E-06/E-07 license-label and GitHub/HF-viewer cleanup.
