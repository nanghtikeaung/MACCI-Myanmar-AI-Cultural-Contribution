# MACCI Tools

Creator: **Nang Htike Aung** (ORCID https://orcid.org/0009-0006-4711-4533).

Validation: [`validate_macci.py`](validate_macci.py) (also wired for CI — see
[`../workflows/`](../workflows/); the same script lives at
`.github/scripts/validate_macci.py` in this repository).

The collection/crawl/build pipeline scripts below were used to build MACCI
from allowlist sources (Wikimedia Commons, Smithsonian Open Access and other
per-record-licensed sources). They are listed for reproducibility; the
scripts themselves are kept with the working dataset and are not all mirrored
here, because several embed local paths and crawl state. Every record they
produced carries its `source_url`, creator and per-record licence in the
metadata — see [`../documentation/`](../documentation/) for methodology.

| Script | Purpose |
|---|---|
| `acheik_filter.py` | Add evidence-only is_acheik/subset_tags/acheik_evidence to MACCI metadata. |
| `build_glossary.py` | Build MACCI Burmese-English cultural glossary. Original text by Nang Htike Aung, CC BY 4.0. |
| `build_pilot.py` | Build MACCI pilot metadata, registries and reports from selected.json + candidates.json. |
| `build_traditional_clothing.py` | Build myanmar-traditional-clothing structured subset from MACCI clothing records. |
| `clothing_extra_harvest.py` | OUT=os.path.expanduser("~/workspace/MACCI/clothing_extra"); os.makedirs(OUT,exist_ok=True) |
| `clothing_extra_pass2.py` | OUT=os.path.expanduser("~/workspace/MACCI/clothing_extra") |
| `discover.py` | MACCI pilot discovery: Wikimedia Commons category members + imageinfo/extmetadata. |
| `expand_release.py` | MACCI expansion to 10,000 images + HF release package sync. |
| `hf_commit_files.py` | Commit specific local files to an HF dataset repo (metadata/docs only). |
| `integrate_v11.py` | BASE=os.path.expanduser('~/workspace/MACCI') |
| `integrate_v12_clothing_crawl.py` | BASE=os.path.expanduser('~/workspace/MACCI') |
| `integrate_v13_flickr.py` | BASE=os.path.expanduser('~/workspace/MACCI') |
| `integrate_v14_crawl2.py` | BASE=os.path.expanduser('~/workspace/MACCI') |
| `scale_finalize.py` | MACCI scale finalize: verified counts, scale_report.md, contact sheet, README. |
| `scale_pipeline.py` | MACCI scale-up pipeline: Commons discovery -> Tier C registry (10k items) |
| `smithsonian_discover.py` | MACCI Smithsonian Open Access discovery (metadata only, DEMO_KEY, low volume). |
