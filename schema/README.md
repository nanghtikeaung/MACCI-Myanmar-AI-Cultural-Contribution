# MACCI Metadata Schema

Creator and curator: **Nang Htike Aung** (ORCID https://orcid.org/0009-0006-4711-4533)

The public dataset at https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
ships 9,998 public images with the metadata files described below. Unverified
information is recorded as `UNKNOWN`. Ethnicity, religion, identity, and other
sensitive personal characteristics are never inferred from appearance.

## `metadata.jsonl` / `assets.csv` — one record per image

| Field | Description |
|---|---|
| `record_id` | Stable MACCI identifier, e.g. `MACCI-000001` |
| `category` / `subcategory` | Cultural category (e.g. traditional clothing, architecture, environment, culture, characters, historical) and finer grouping |
| `title` / `original_title` | Curated title and the original source title |
| `caption_my` / `caption_en` | Bilingual captions in Burmese and English |
| `media_type` / `media_path` / `file_format` | Media kind, path inside the dataset, and file format |
| `original_width` / `original_height` | Source image dimensions in pixels |
| `downloaded_width` / `downloaded_height` / `downloaded_bytes` | Distributed file dimensions and size |
| `sha256` / `dhash` / `source_sha1` | Content hashes used for exact and near-duplicate detection, and the source file hash where available |
| `source_website` / `source_url` | Origin collection (e.g. Wikimedia Commons, Smithsonian Open Access) and the record page URL |
| `download_url` / `downloaded_from_url` | Original file URL and the exact URL the distributed file was obtained from |
| `creator` / `credit` | Original creator as stated by the source, and the source credit line |
| `publication_date` | Source publication or upload date as stated by the source |
| `source_description` | Description supplied by the source |
| `discovered_via` | Collection, category, or query through which the record was found |
| `license` / `license_url` / `usage_terms` | Per-record license name, license URL, and plain-language usage terms |
| `commercial_use` / `redistribution` | Whether the license permits commercial use and redistribution |
| `attribution_required` / `attribution_text` | Whether attribution is required, and the exact attribution line to use |
| `rights_conditions` / `copyright_restrictions` | License conditions (e.g. ShareAlike) and any stated restrictions |
| `clothing` / `colour` / `accessories` | Garment, colours, and accessories visible in the image |
| `pose` / `camera_angle` | Subject pose and camera viewpoint |
| `environment` / `activity` | Setting and activity depicted |
| `historical_period` / `cultural_context` | Period as supported by the source, and cultural background notes |
| `quality_flags` / `review_notes` | Curation flags and notes recorded during review |
| `rights_status` / `quality_status` / `human_verified` | Per-record curation status recorded in the metadata |
| `dataset_creator_curator` / `project` | `Nang Htike Aung` / Myanmar AI Cultural Contribution Initiative (MACCI) |
| `verified_by` / `verified_date` | Reviewer and date where a record has completed verification |
| `excluded_from_public_release` | Whether the record is withheld from the public release |
| `is_acheik` / `subset_tags` / `acheik_evidence` | Acheik (အချိတ်/luntaya) subset filter: boolean, tag list containing `acheik` when true, and the source fields stating the term. Evidence-only (source title/original title/source description/caption, standalone term); `ngacheik` rice excluded. 2 of 10,455 in MACCI main and 2 of 508 in the clothing subset (`MACCI-000001`, `MACCI-010042`); also available as separate dataset `nanghtikeaung/myanmar-acheik` |

## `registry_items.csv` — source and rights registry (20,846 items)

Also copied to `../registry/registry_items.csv` in this repository.

| Field | Description |
|---|---|
| `item_id` | Stable registry identifier, e.g. `ITEM-000001` |
| `source_website` / `title` / `source_url` / `download_url` | Origin, title, record page, and file URL |
| `creator` | Original creator as stated by the source |
| `license` / `license_url` | License found during rights screening |
| `media_type` / `mime` / `width` / `height` | Media kind, MIME type, and dimensions |
| `category` / `discovered_via` | Cultural category and discovery path |
| `status` / `status_reason` | Screening outcome (downloaded, eligible, metadata-only, or rejected) and the reason |

## Supporting registries

- `source_registry.csv` — `record_id`, `original_title`, `source_website`,
  `source_url`, `download_url`, `downloaded_from_url`, `creator`, `credit`,
  `publication_date`, `source_description`, `discovered_via`,
  `original_width`, `original_height`.
- `license_registry.csv` — `record_id`, `license`, `license_url`,
  `usage_terms`, `commercial_use`, `redistribution`, `attribution_required`,
  `attribution_text`, `rights_conditions`, `copyright_restrictions`,
  `rights_status`. This registry is authoritative for reuse of each image.
- `annotation_registry.csv` — `record_id`, `category`, `subcategory`,
  `title`, `caption_my`, `caption_en`, `clothing`, `colour`, `accessories`,
  `pose`, `camera_angle`, `environment`, `activity`, `historical_period`,
  `cultural_context`.
