# Myanmar Performing Arts (မြန်မာဖျော်ဖြေရေးအနုပညာ)

> **MACCI repository copy** — `datasets/performing-arts/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **163 images**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-performing-arts


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for Myanmar performing arts — traditional dance, yoke thé (ရုပ်သေး) marionette puppetry and zat pwe theatre, saung gauk harp, pattala and other musical instruments, hsaing waing orchestra and live music performance, and theatre venues — because generative AI systems so often render them as generic Southeast Asian dance or confuse yoke thé marionettes with other puppet traditions.
It is a focused subset of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).

**163 images** with bilingual Burmese–English captions and per-record
provenance, organised by subtype:

| Folder | Images |
|---|---:|
| `data/dance/` | 44 |
| `data/music_instruments/` | 30 |
| `data/music_performance/` | 31 |
| `data/puppet_yoke_the/` | 45 |
| `data/theatre/` | 13 |

All 163 records are drawn from the main MACCI dataset (10,455 records;
their `existing_macci_id` is preserved in the metadata, and they remain in
the main dataset too). Every record is source-evidenced for this theme by
its source title, original title, source description or source category
(the matched terms are recorded in `evidence_terms`) — no record was
included by appearance inference alone, and non-Myanmar look-alikes
(e.g. other countries' dance, puppetry or dishes that appear in the main
collection) were excluded during screening.

## Metadata

- `data/metadata.jsonl` — imagefolder metadata joining each image
  (`file_name`) to its record, so the dataset viewer shows image + captions.
- `metadata/metadata.jsonl` / `metadata/metadata.csv` — full records:
  `record_id`, `existing_macci_id`, `origin`, `subtype`, `file`, `title`,
  `caption_en`, `caption_my`, `source`, `creator`, `license`,
  `license_url`, `source_url`, `download_url`, `description`,
  `evidence_terms`, dimensions, SHA-256, `review_status`,
  `human_verified`, and `attribution`.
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

- CC BY-SA 4.0: 87
- CC BY-SA 3.0: 19
- Public domain: 17
- CC0: 11
- CC BY-SA 2.0: 11
- CC BY 3.0: 8
- CC BY 2.0: 6
- CC BY 4.0: 4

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
- **Myanmar Performing Arts subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-performing-arts
- **Myanmar Food subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-food
- **Myanmar Thingyan Water Festival subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival
- **Myanmar Thanaka subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka
- **Myanmar Traditional Clothing subset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
- **GitHub:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
- **Landing page:** https://nanghtikeaung.github.io/
- **ORCID:** https://orcid.org/0009-0006-4711-4533
