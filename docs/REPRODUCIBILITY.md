# MACCI Reproducibility

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
DOI (reserved, publication pending at time of writing): [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)

## 1. What can be reproduced

- **Record provenance:** every record's source URL, creator, licence, and
  download URLs are in the registries, so any record can be traced to its
  source and re-verified.
- **File integrity:** SHA-256 (exact identity) and dHash (near-duplicate
  screening) are recorded per record; re-downloading a source file and
  hashing it verifies identity, allowing for source-side recompression.
- **Metadata validation:** the GitHub Actions workflow
  (`.github/workflows/validate.yml`) checks citation metadata, CSV/JSON
  parseability, required registry fields, licence values, and documentation
  completeness on every push/PR.
- **Benchmark runs:** `benchmark/BENCHMARK_V1_SPEC.md` fixes prompts,
  settings disclosure, rater protocol, and aggregation so independent teams
  can replicate a run and compare scores.

## 2. What cannot be exactly reproduced

- **Source collections change.** Commons/museum records are edited,
  relicensed, or withdrawn over time; a fresh crawl will not byte-match a
  past release. The Zenodo archival package is the frozen reference for its
  version.
- **Discovery order** depended on category browsing and API availability at
  collection time; the registry records what was found (`discovered_via`),
  not a deterministic query that regenerates the identical candidate pool.
- **Human judgement** in curation and cultural review is documented via
  status logs and checklists, not reduced to a deterministic function.

## 3. Version pinning for researchers

Always report: dataset version and surface (Zenodo DOI package vs Hugging
Face vs mirror), access date, record count used, any filtering (licence,
category, review status), preprocessing (resize/crop/caption template),
and — for trained models — base model, hyperparameters, seeds, and compute.
Example:

> MACCI v1.0 (Hugging Face, accessed 2026-12-30, 10,034 images; filtered to
> CC0/CC BY clothing subset, n=…, captions = `caption_en`).

Note the known surface difference at v1: the Zenodo package contains the
9,998-image set; Hugging Face contains 10,034 after the +36 clothing
addition (see `CHANGELOG.md`).

## 4. Environment notes

- Metadata formats: CSV and JSONL (UTF-8, Unicode Burmese). Images are
  distributed in source formats (predominantly JPEG) without recompression
  of archival masters.
- Validation workflow runs on GitHub-hosted Ubuntu with Python 3.12,
  standard library only — no third-party packages, no network calls, no
  secrets.
- LoRA training notebooks published alongside MACCI are illustrative;
  training results depend on hardware, library versions, and base-model
  revisions, and must be reported with those details. No LoRA result is a
  benchmark score.

## 5. Archival integrity

On Zenodo publication, the deposit's file checksums become the canonical
integrity reference for that version. Any discrepancy between a mirror and
the archival package should be reported via GitHub issues with record IDs
and hashes.
