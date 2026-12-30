# Myanmar Architecture

> **MACCI repository copy** — `datasets/architecture/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Local package prepared — not yet published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Do not cite the planned Hugging Face URL as live until the master registry marks it published. Count: **3,396 images (local package; Hugging Face repository created but empty at verification)**. Planned Hugging Face name: `nanghtikeaung/myanmar-architecture` (not live as a dataset).


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for the architecture of Myanmar — pagodas,
temples, monasteries, colonial and civic buildings, streets and built
heritage — because it is the largest single strand of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)),
and researchers working on built heritage, place recognition or architectural
generation should not have to filter the full 10,455-image release to reach it.
The same records also remain in the main MACCI dataset; this dataset gathers
every record in its `architecture` category in one place.

## Contents

- **3396 images** in `data/architecture/` with bilingual Burmese–English
  captions and per-record provenance.
- `data/metadata.jsonl` — imagefolder metadata joining each image
  (`file_name`) to its record, so the dataset viewer shows image + captions.
- `metadata/metadata.jsonl` / `metadata/metadata.csv` — full records:
  `record_id`, `title`, `caption_my`, `caption_en`, `source_website`,
  `source_url`, `creator`, `license`, `license_url`, `attribution_text`,
  dimensions, SHA-256, `quality_flags`, `rights_status`, `quality_status`,
  `human_verified`, and cultural fields.
- `metadata/license_records.csv` — per-image licence and attribution.

Sources: Wikimedia Commons (3386)
and Internet Archive (10).

## Review status — please read

Every record in this release is `rights_status: review_required`,
`quality_status: pending_human_review`, with `human_verified: false`.
Captions marked "[Machine draft, pending human review]" are compiled from
source metadata and have not yet completed human cultural review; I do not
claim otherwise. Curation review is ongoing and corrections are welcome via
the Community tab. No person's religion, ethnicity or identity is inferred
from an image.

## Licence

There is **no blanket licence** for this dataset. Each image keeps its own
per-record licence, stated in the metadata (`license`, `license_url`,
`attribution_text`):

- CC BY-SA 4.0: 1745
- CC BY-SA 3.0: 591
- CC BY 2.0: 282
- CC BY 4.0: 207
- CC BY-SA 2.0: 199
- CC BY 3.0: 142
- Public domain: 130
- CC0: 75
- CC BY-SA 2.5 es: 19
- CC BY 2.5: 3
- CC BY-SA 2.5: 2
- CC BY-SA 1.0: 1

You must follow the licence of each record you use: CC BY and CC BY-SA records
require attribution to the original creator, and CC BY-SA records additionally
require ShareAlike. See `LICENSE.md` and `metadata/license_records.csv`.
The documentation and metadata I compiled for this subset are CC BY 4.0.
Only Public domain, CC0, CC BY and CC BY-SA material is included; each record
was rights-screened before download and its source URL and creator are preserved.

## Citation

> Nang Htike Aung (2026). *Myanmar Architecture* (MACCI subset, 3396 images).
> Myanmar AI Cultural Contribution Initiative (MACCI).
> Parent dataset DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373).
> ORCID: 0009-0006-4711-4533. Please also credit each image's original creator
> per its per-record licence.

## Related MACCI datasets

- **Main MACCI dataset (10,455 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- **Myanmar Traditional Knowledge (glossary):** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge
- **Myanmar Oral Traditions (voice sentences, no audio yet):** https://huggingface.co/datasets/nanghtikeaung/myanmar-oral-traditions
- **Myanmar Traditional Clothing:** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
