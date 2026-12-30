# Myanmar Lacquerware

> **MACCI repository copy** — `datasets/lacquerware/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **17 images**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-lacquerware


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for **Myanmar lacquerware** (ယွန်းထည်, *yun-htae*) — the lacquered bamboo, wood and palm-leaf work long associated with Bagan — because generative AI systems so often render it inaccurately or omit it entirely.

It is a focused subset of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).
All 17 images in this release come from the main MACCI metadata
(each record keeps its `existing_macci_id`); no new crawl was added for this subset.

## Scope and definition

A record is included only when its source title or source description explicitly evidences lacquer: lacquerware workshops/makers and the Lacquerware Technology College in Bagan, lacquerware objects (including a laphet oke lacquer dish and Burmese lacquer boxes), lacquered manuscripts/palm-leaf folios, and lacquered sculpture. Near-duplicate views of the same object (for example the three views of one Burmese lacquer box) are kept as separate source records and are identifiable from their titles.

Two bamboo-with-lacquer containers attributed to Karen people in **Northern Thailand** in the main metadata were excluded, so this subset stays Myanmar-specific. Generic bowls/boxes whose source does not state lacquer were also excluded.

**17 images** with bilingual Burmese–English captions and per-record
provenance, organised by subtype:

| Folder | Images | Content |
|---|---:|---|
| `data/workshop_making/` | 4 | Myanmar lacquerware (yun-htae) making / workshop context in Bagan, as described by the source |
| `data/lacquerware_objects/` | 4 | Myanmar lacquerware object (yun-htae), as described by the source |
| `data/lacquered_manuscripts/` | 6 | Lacquered Myanmar manuscript / palm-leaf folio, as described by the source |
| `data/lacquered_sculpture/` | 3 | Lacquered Myanmar sculpture / carved figure, as described by the source |

## Metadata

- `data/metadata.jsonl` — imagefolder metadata joining each image
  (`file_name`) to its record, so the dataset viewer shows image + captions.
- `metadata/metadata.jsonl` / `metadata/metadata.csv` — full records:
  `record_id`, `existing_macci_id`, `subtype`, `file`, `title`,
  `caption_en`, `caption_my`, `source`, `creator`, `license`,
  `license_url`, `source_url`, `download_url`, `description`, dimensions,
  SHA-256, `review_status`, `human_verified`, `origin`, and `attribution`.
- `metadata/license_records.csv` — per-image licence and attribution.

Captions are compiled from the source title/description and the subtype
definition above; the original source description is preserved in
`description` for checking.

## Review status

Every record in this release is `review_status: review_required` with
`human_verified: false`. I am publishing the records with their provenance
and licences as collected, and curation review is ongoing — I do not claim
that these records have completed human verification. Corrections are
welcome via the Community tab.

## Licence

There is **no blanket licence** for this dataset. Each image keeps its own
per-record licence, stated in the metadata (`license`, `license_url`,
`attribution`):

- CC BY 3.0: 1
- CC BY-SA 2.0: 2
- CC BY-SA 3.0: 4
- CC BY-SA 4.0: 2
- CC0: 4
- Public domain: 4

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
- **Myanmar Traditional Clothing subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing
- **Myanmar Thanaka subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka
- **Myanmar Acheik subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik
- **Myanmar Thingyan Water Festival subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival
- **Myanmar Lacquerware subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-lacquerware
- **Myanmar Crafts subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-crafts
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
- **GitHub:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
- **Kaggle mirror (main dataset):** https://www.kaggle.com/datasets/nanghtikeaung/macci-myanmar-cultural-dataset
- **Landing page:** https://nanghtikeaung.github.io/
- **ORCID:** https://orcid.org/0009-0006-4711-4533

No partnership, endorsement, official recognition or model integration is claimed.

## Citation

```bibtex
@dataset{nanghtikeaung_myanmar_lacquerware_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar Lacquerware — dedicated subset of the Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-lacquerware},
  doi       = {10.5281/zenodo.25744373}
}
```
