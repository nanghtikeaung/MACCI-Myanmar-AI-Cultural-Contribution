# Myanmar Ethnic Cultures

**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)

> **MACCI repository copy** — `datasets/ethnic/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Pending / planned — not live** (verified via the Hugging Face API, 2026-12-30). The planned name below must not be linked or cited as published. Count: **0 records**. Planned Hugging Face name: `nanghtikeaung/myanmar-ethnic-cultures` (not live as a dataset).

## Overview

Cultures of Myanmar's ethnic groups, documented only where source metadata explicitly states the group — ethnicity is never inferred from appearance. No records have been collected or published for this subset yet; the planned Hugging Face name is not live (verified 2026-12-30). Clothing records with source-stated ethnic labels already exist in the clothing subset.

This is a planned thematic subset of the
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)). Records on this theme may already exist
inside the main dataset; this folder reserves the subset structure so it can be
published under the same shared infrastructure as the other subsets.

## Structure

```text
datasets/ethnic/
├── README.md          this card
├── LICENSE.md         per-record licence policy
└── metadata/
    └── README.md      placeholder — no metadata yet
```

When published, the Hugging Face dataset will hold the image/data files plus
`data/metadata.jsonl`, and this folder will hold the full metadata CSV.

## Metadata fields

Records will follow the shared MACCI schema — see
[`../../schemas/README.md`](../../schemas/README.md): `image_id`/`record_id`,
`category`, `subset_tags`, `ethnic_group`, `garment`, `textile`, `period`,
`source_url`, `creator`, `license`, `license_url`, `attribution`,
`caption_en`, `caption_my`, `review_status`, `human_verified`,
`classification_basis`. Unverified information is recorded as `UNKNOWN`;
ethnicity and other sensitive characteristics are never inferred from
appearance.

## Licence (per record)

No blanket licence. Only public domain, CC0, CC BY and CC BY-SA material from
allowlist sources will be included, each record keeping its original licence,
creator, source URL and attribution text. See `LICENSE.md`.

## Review status

No records yet, so nothing has been reviewed or human-verified for this
subset. Published MACCI subsets ship with per-record `review_status` /
`human_verified` fields and ongoing curation; this subset will do the same.

## Citation

Cite the parent MACCI dataset:

```bibtex
@dataset{nanghtikeaung_macci_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset},
  doi       = {10.5281/zenodo.25744373}
}
```
