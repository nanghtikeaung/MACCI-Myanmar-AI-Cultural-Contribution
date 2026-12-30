# MACCI Schemas

Creator/curator: **Nang Htike Aung** (ORCID https://orcid.org/0009-0006-4711-4533).

> **Pending founder schema:** the exact cultural-record JSON schema example
> from the founder was not included in the handoff for this structure build,
> so these schemas describe the **existing published MACCI metadata fields**
> as they are. They are not claimed to be the founder's exact schema. When the
> exact example is provided, records and these schema files will migrate to it.

| File | Contents |
|---|---|
| `metadata_schema.json` | JSON Schema for one cultural record (fields below) |
| `dataset_schema.json` | JSON Schema for one master-registry dataset entry |
| `license_schema.json` | JSON Schema for one per-record licence record |

## Cultural record fields (current published metadata)

| Field | Type | Description |
|---|---|---|
| `image_id` | string | Stable record identifier (also published as `record_id`, e.g. `MACCI-000001`) |
| `category` | string | Cultural category of the record |
| `subset_tags` | array of string | Thematic subsets this record belongs to (e.g. `acheik`, `clothing`) |
| `ethnic_group` | string | Ethnic group only where source metadata states it; never inferred from appearance; `UNKNOWN`/unspecified otherwise |
| `garment` | string | Garment type where evidenced (published as `garment_type` in clothing metadata) |
| `textile` | string | Textile type where evidenced (published as `textile_type`) |
| `period` | string | Historical period where source metadata supports it |
| `source_url` | string (URI) | Record page URL at the source collection |
| `creator` | string | Original creator as stated by the source |
| `license` | string | Per-record licence name (allowlist: public domain, CC0, CC BY, CC BY-SA variants) |
| `license_url` | string (URI) | Licence deed/legal-code URL |
| `attribution` | string | Attribution text to use for this record (published as `attribution`/`attribution_text`) |
| `caption_en` | string | English caption |
| `caption_my` | string | Burmese caption |
| `review_status` | string | Curation review status (e.g. `review_required`, `Pending Cultural Review`, `Verified`) |
| `human_verified` | boolean | Whether a human has verified this record; false until verified — never claimed by default |
| `classification_basis` | string | Why the record sits in its category/folder: the source evidence for the label |

Notes:

- Published subset CSVs use these names with small variations
  (`record_id` for `image_id`, `garment_type`/`textile_type`,
  `attribution_text`); each subset's `metadata/README.md` and card state its
  exact columns. The full main-dataset field list is in
  [`../schema/README.md`](../schema/README.md).
- Unverified information is recorded as `UNKNOWN`. Ethnicity, religion,
  identity and other sensitive characteristics are never inferred from
  appearance; labels come from source evidence, recorded in
  `classification_basis`.
- `human_verified` is `false` until a record has actually been verified;
  `review_status` carries the curation state. No blanket human-verified claim
  is made for any subset.
