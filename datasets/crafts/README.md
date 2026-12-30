# Myanmar Crafts

> **MACCI repository copy** — `datasets/crafts/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Local package prepared — not yet published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Do not cite the planned Hugging Face URL as live until the master registry marks it published. Count: **76 images (local package; not yet published on Hugging Face)**. Planned Hugging Face name: `nanghtikeaung/myanmar-crafts` (not live as a dataset).


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for **Myanmar traditional crafts** (မြန်မာ့ရိုးရာ လက်မှုပညာ) — gold-leaf making, Pathein umbrellas, pottery, wood- and stone-carving, bronze casting, silverware and metalwork, paper making, basketry and fibre plaiting, and puppet making — because generative AI systems so often render these crafts inaccurately or omit them entirely.

It is a focused subset of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).
All 76 images in this release come from the main MACCI metadata
(each record keeps its `existing_macci_id`); no new crawl was added for this subset.

## Scope and definition

A record is included only when its source title or source description explicitly evidences a craft in the subtypes below: gold-leaf making (workshops, hammering, cutting, packing — not devotional gold-leaf application on pagodas/statues), umbrella/parasol making, pottery/earthenware, woodcarving, stone carving/marble working, bronze casting, metalwork (silverware, goldsmithing, blacksmithing), paper making, basketry/fibre plaiting (baskets, hats, fans), puppet/marionette making, and source-described Myanmar handcrafts.

**Weaving and textiles are excluded** — they belong to the Myanmar Traditional Clothing subset. **Lacquerware is excluded** — it has its own Myanmar Lacquerware subset. Generic markets, souvenir shops, clothing with silver ornament, coins/medals, and non-Myanmar (e.g. Northern Thailand) basket records were also excluded.

**76 images** with bilingual Burmese–English captions and per-record
provenance, organised by subtype:

| Folder | Images | Content |
|---|---:|---|
| `data/gold_leaf_making/` | 11 | Myanmar gold-leaf making (workshop / hammering / cutting / packing), as described by the source |
| `data/umbrella_making/` | 5 | Myanmar traditional umbrella / parasol making (Pathein umbrellas), as described by the source |
| `data/pottery_earthenware/` | 4 | Myanmar pottery / earthenware, as described by the source |
| `data/woodcarving/` | 10 | Myanmar woodcarving / wooden sculpture, as described by the source |
| `data/stone_carving/` | 9 | Myanmar stone carving / marble working, as described by the source |
| `data/bronze_casting/` | 4 | Myanmar bronze casting / bronze craft object, as described by the source |
| `data/metalwork_silver_gold/` | 7 | Myanmar metalwork — silverware, goldsmithing or blacksmithing, as described by the source |
| `data/paper_making/` | 4 | Myanmar traditional paper making, as described by the source |
| `data/basketry_fibre_plaiting/` | 18 | Myanmar basketry / fibre plaiting (baskets, hats and fans), as described by the source |
| `data/puppet_making/` | 2 | Myanmar traditional puppet / marionette craft, as described by the source |
| `data/handcrafts_general/` | 2 | Myanmar handcrafts, as described by the source |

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

- CC BY 2.0: 4
- CC BY 3.0: 5
- CC BY 4.0: 17
- CC BY-SA 2.0: 9
- CC BY-SA 3.0: 7
- CC BY-SA 4.0: 25
- CC0: 4
- Public domain: 5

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
@dataset{nanghtikeaung_myanmar_crafts_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar Crafts — dedicated subset of the Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-crafts},
  doi       = {10.5281/zenodo.25744373}
}
```
