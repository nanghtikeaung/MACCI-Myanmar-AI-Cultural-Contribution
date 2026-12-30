# Myanmar Thingyan Water Festival

> **MACCI repository copy** — `datasets/thingyan/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **67 images**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for **Thingyan** (သင်္ကြန်), the Myanmar New
Year water festival celebrated each April — the water play, Thingyan dance
and thangyat performance, decorated stages and floats, padauk blossom,
Thingyan food and New Year ritual, and its celebration by Myanmar
communities abroad — because generative AI systems so often render it as a
generic water fight or confuse it with other countries' New Year festivals.
It is a focused subset of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).

**67 images** with bilingual Burmese–English captions and per-record
provenance, organised by subtype:

| Folder | Images |
|---|---:|
| `data/water_play/` | 30 |
| `data/dance_performance/` | 11 |
| `data/historical/` | 9 |
| `data/stage_and_parade/` | 8 |
| `data/food_and_ritual/` | 4 |
| `data/padauk_flower/` | 3 |
| `data/diaspora_celebration/` | 2 |

47 records are drawn from the main MACCI dataset (their `existing_macci_id`
is preserved in the metadata, and they remain in the main dataset too); 20
further records were collected for this subset from Wikimedia Commons
Category:Thingyan on 2026-12-30 (`origin: new_crawl_2026-12-30`) and will
be integrated into the main MACCI dataset in a later release. Every record
is source-evidenced as Thingyan / Myanmar New Year water festival by its
source title, description or category — no record was included by
appearance inference alone. Promotional selfies and images whose main
subject is a child were removed during quality screening.

## Metadata

- `data/metadata.jsonl` — imagefolder metadata joining each image
  (`file_name`) to its record, so the dataset viewer shows image + captions.
- `metadata/metadata.jsonl` / `metadata/metadata.csv` — full records:
  `record_id`, `existing_macci_id`, `origin`, `subtype`, `file`, `title`,
  `caption_en`, `caption_my`, `source`, `creator`, `license`,
  `license_url`, `source_url`, `download_url`, `description`, dimensions,
  SHA-256, `review_status`, `human_verified`, and `attribution`.
- `metadata/license_records.csv` — per-image licence and attribution.

## Review status

Every record in this release is `review_status: review_required` with
`human_verified: false`. I am publishing the records with their provenance
and licences as collected, and curation review is ongoing — I do not claim
that these records have completed human verification. Captions are compiled
from source metadata and cultural annotation and are refined through ongoing
curation and community review. Corrections are welcome via the Community tab.

## Licence

There is **no blanket licence** for this dataset. Each image keeps its own
per-record licence, stated in the metadata (`license`, `license_url`,
`attribution`):

- CC BY-SA 3.0: 25
- CC BY-SA 4.0: 16
- CC BY-SA 2.0: 10
- Public domain: 5
- CC BY 4.0: 5
- CC0: 5
- CC BY 2.5: 1

You must follow the licence of each record you use: CC BY and CC BY-SA
records require attribution to the original creator (see the `attribution`
field), and CC BY-SA records additionally require ShareAlike. See
`LICENSE.md` and `metadata/license_records.csv`. The documentation and
metadata I compiled for this subset are CC BY 4.0.

Only Public domain, CC0, CC BY and CC BY-SA material is included; each
record was rights-screened before download and its source URL and creator
are preserved.

## Related datasets

- **Main MACCI dataset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- **Myanmar Thanaka subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka
- **Myanmar Traditional Clothing subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
- **GitHub:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
- **Landing page:** https://nanghtikeaung.github.io/
- **ORCID:** https://orcid.org/0009-0006-4711-4533

No partnership, endorsement, official recognition or model integration is claimed.

## Citation

```bibtex
@dataset{nanghtikeaung_myanmar_thingyan_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar Thingyan Water Festival — dedicated subset of the Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival},
  doi       = {10.5281/zenodo.25744373}
}
```
