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
    ├── Lacquerware          (pending)
    ├── Performing Arts      (pending)
    ├── Food                 (pending)
    ├── Crafts               (pending)
    ├── Ethnic Cultures      (pending)
    ├── Festivals            (pending)
    ├── Traditional Knowledge (pending)
    ├── Architecture         (pending)
    └── Oral Traditions      (pending)
```

Machine-readable versions: [`registry.csv`](registry.csv) ·
[`registry.json`](registry.json). Shared rules for every subset:
[`SHARED_INFRASTRUCTURE.md`](SHARED_INFRASTRUCTURE.md).

## Registry (verified 2026-12-30)

| Subset | Hugging Face dataset | Images | Status | License policy | Source |
|---|---|---:|---|---|---|
| MACCI Master (main dataset) | [nanghtikeaung/myanmar-ai-cultural-dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset) | 10,455 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Wikimedia Commons, Smithsonian Open Access (Cooper Hewitt) and other allowlist sources; per-record source_url in metadata |
| Clothing | [nanghtikeaung/myanmar-traditional-clothing](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing) | 508 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Derived from MACCI main (clothing-category + source-title-evidenced traditional clothing records) |
| Thanaka | [nanghtikeaung/myanmar-thanaka](https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka) | 25 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; per-record source_url in metadata |
| Acheik | [nanghtikeaung/myanmar-acheik](https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik) | 10 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | MACCI main + allowlist sources; 2 source-evidenced + 8 related_unconfirmed context records |
| Thingyan | [nanghtikeaung/myanmar-thingyan-water-festival](https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival) | 67 | **Published** | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | 47 records from MACCI main + 20 further Wikimedia Commons records |
| Lacquerware | `nanghtikeaung/myanmar-lacquerware` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Performing Arts | `nanghtikeaung/myanmar-performing-arts` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Food | `nanghtikeaung/myanmar-food` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Crafts | `nanghtikeaung/myanmar-crafts` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Ethnic Cultures | `nanghtikeaung/myanmar-ethnic-cultures` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required; ethnicity never inferred from appearance |
| Festivals | `nanghtikeaung/myanmar-festivals` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Traditional Knowledge | `nanghtikeaung/myanmar-traditional-knowledge` (repo created, empty) | 0 | Pending — repo created, dataset not yet published | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Repo created empty 2026-12-30 (0 images); planned — allowlist sources only, per-record source_url required |
| Architecture | `nanghtikeaung/myanmar-architecture` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — allowlist sources only, per-record source_url required |
| Oral Traditions | `nanghtikeaung/myanmar-oral-traditions` (planned) | — | Pending — not live | `license: other`, per-record PD/CC0/CC BY/CC BY-SA | Planned — consented / allowlist sources only, per-record source_url required |

## How statuses were verified

Each planned/published name was checked against the Hugging Face public API
(`GET https://huggingface.co/api/datasets/nanghtikeaung/<repo>`) on
2026-12-30:

- **Published** = HTTP 200, `private: false`. The image count is the number of
  image files (`.jpg/.jpeg/.png/.webp`) in the repo's `siblings` list, and it
  matches each dataset card: main 10,455 · clothing 508 · thanaka 25 ·
  acheik 10 · thingyan 67.
- **Pending — not live** = HTTP 401 (Hugging Face returns 401 for a repo that
  is not public / does not exist) for eight of the nine planned subsets.
  `myanmar-traditional-knowledge` returned HTTP 200 on re-check but contains
  only `.gitattributes` (0 images, no dataset card): the repo has been
  created, the dataset has not been published, so it also stays pending.
  Pending subsets must not be linked, cited, or described as published until
  this registry is updated with a verified public repo and image count.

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
