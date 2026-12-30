# MACCI Master Registry

**Creator and curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
(ORCID: https://orcid.org/0009-0006-4711-4533)

The Myanmar AI Cultural Contribution Initiative (MACCI) is organised as one
master collection with thematic subsets:

```text
MACCI Master Registry
└── MACCI main dataset (myanmar-ai-cultural-dataset)
    ├── Clothing
    ├── Thanaka
    ├── Acheik
    ├── Thingyan
    ├── Lacquerware          (pending — repo created, empty)
    ├── Performing Arts      (pending — repo created, empty)
    ├── Food                 (pending)
    ├── Crafts               (pending)
    ├── Ethnic Cultures      (pending)
    ├── Festivals            (pending)
    ├── Traditional Knowledge (published, text glossary)
    ├── Architecture         (pending)
    └── Oral Traditions      (published, text only — no audio yet)
```

Machine-readable versions: [`registry.csv`](registry.csv) ·
[`registry.json`](registry.json). Shared rules for every subset:
[`SHARED_INFRASTRUCTURE.md`](SHARED_INFRASTRUCTURE.md).

## Registry (verified 2026-12-30)

| Subset | Hugging Face dataset | Count | Status | License policy | Source |
|---|---|---:|---|---|---|
| MACCI Master (main dataset) | [nanghtikeaung/myanmar-ai-cultural-dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset) | 10,455 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Wikimedia Commons, Smithsonian Open Access (Cooper Hewitt) and other allowlist sources; per-record source_url in metadata |
| Clothing | [nanghtikeaung/myanmar-traditional-clothing](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing) | 508 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Derived from MACCI main (clothing-category + source-title-evidenced traditional clothing records) |
| Thanaka | [nanghtikeaung/myanmar-thanaka](https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka) | 25 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; per-record source_url in metadata |
| Acheik | [nanghtikeaung/myanmar-acheik](https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik) | 10 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; 2 source-evidenced + 8 related_unconfirmed context records |
| Thingyan | [nanghtikeaung/myanmar-thingyan-water-festival](https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival) | 67 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | 47 records from MACCI main + 20 further Wikimedia Commons records |
| Lacquerware | [nanghtikeaung/myanmar-lacquerware](https://huggingface.co/datasets/nanghtikeaung/myanmar-lacquerware) | 17 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; per-record source_url in metadata |
| Performing Arts | [nanghtikeaung/myanmar-performing-arts](https://huggingface.co/datasets/nanghtikeaung/myanmar-performing-arts) | 163 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; per-record source_url in metadata |
| Food | `nanghtikeaung/myanmar-food` (repo created, empty) | 0 | Pending — repo created, dataset not yet published | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Repo created empty 2026-12-30 (only .gitattributes, 0 images); planned — allowlist sources only, per-record source_url required |
| Crafts | `nanghtikeaung/myanmar-crafts` (repo created, empty) | 0 | Pending — repo created, dataset not yet published | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Repo created empty 2026-12-30 (only .gitattributes, 0 images); planned — allowlist sources only, per-record source_url required |
| Ethnic Cultures | `nanghtikeaung/myanmar-ethnic-cultures` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required; ethnicity never inferred from appearance |
| Festivals | `nanghtikeaung/myanmar-festivals` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Traditional Knowledge | [nanghtikeaung/myanmar-traditional-knowledge](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge) | 670 | **Published** | `cc-by-4.0` (original text) | Original Burmese-English glossary authored for MACCI (data/glossary.csv, 670 rows verified) |
| Architecture | `nanghtikeaung/myanmar-architecture` (repo created, empty) | 0 | Pending — repo created, dataset not yet published | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Repo created empty 2026-12-30 (only .gitattributes, 0 images); planned — allowlist sources only, per-record source_url required |
| Oral Traditions | [nanghtikeaung/myanmar-oral-traditions](https://huggingface.co/datasets/nanghtikeaung/myanmar-oral-traditions) | 534 sentences (text only, no audio yet) | **Published** | `cc0-1.0` (original text, no audio yet) | Original Burmese voice sentence bank authored for MACCI (data/sentences.csv, 534 rows verified); consent/recording plan included, no recordings released |

## How statuses were verified

Each planned/published name was checked against the Hugging Face public API
(`GET https://huggingface.co/api/datasets/nanghtikeaung/<repo>`) on
2026-12-30:

- **Published (images)** = HTTP 200, `private: false`; count = image files
  (`.jpg/.jpeg/.png/.webp`) in `siblings`: macci master (main dataset) 10,455, clothing 508, thanaka 25, acheik 10, thingyan 67, lacquerware 17, performing arts 163.
- **Published (text)** = HTTP 200, public, with row count verified from the
  data CSV: Traditional Knowledge 670 glossary terms (`cc-by-4.0`, original
  text) · Oral Traditions 534 sentences (`cc0-1.0`, original text,
  **text only — no audio released yet**, do not cite as a speech dataset).
- **Pending — repo created, dataset not yet published** = HTTP 200 but only
  `.gitattributes` (0 images, no dataset card): Food, Crafts, Architecture.
- **Pending — not live** = HTTP 401 (not public / does not exist): Ethnic Cultures, Festivals.
  Pending subsets must not be linked, cited, or described as published until
  this registry is updated with a verified public repo and count. Parallel
  subset builds were still landing during verification on 2026-12-30, so
  re-check the HF API before relying on a pending status.

## How subsets relate to the main dataset

- The main dataset is the master collection. Subsets are thematic views /
  dedicated republications; **their counts overlap the main dataset and each
  other and must never be summed** into a MACCI total.
- **Acheik, Thanaka and Thingyan stay in MACCI main and are also published as
  separate dedicated datasets.** Removing or filtering a subset never removes
  the record from main, and vice versa. The same applies to Clothing, which is
  derived from main.
- Records keep their stable `record_id` (e.g. `MACCI-000001`) wherever they
  appear, so the same image can be deduplicated across main and subsets by
  `record_id` / `sha256`. Acheik is additionally filterable inside main and
  clothing via `is_acheik` / `subset_tags` (2 source-evidenced records:
  `MACCI-000001`, `MACCI-010042`; the separate acheik dataset holds 10 images
  including 8 `related_unconfirmed` context records).
- Every subset follows the same metadata schema, license policy, review
  protocol, citation and versioning rules — see
  [`SHARED_INFRASTRUCTURE.md`](SHARED_INFRASTRUCTURE.md).

## Updating this registry

When a pending subset is published: verify it via the HF API (200, public,
image count from `siblings`), then update `REGISTRY.md`, `registry.csv` and
`registry.json` together in one commit, set `status: published`, fill
`hf_url`/`count`/`verified_on`, and bump the registry version. Never mark a
subset published on the basis of a local folder or an upload in progress.
