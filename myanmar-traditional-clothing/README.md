---
license: other
language:
- en
- my
tags:
- myanmar
- burmese
- traditional-clothing
- longyi
- acheik
- cultural-heritage
- multimodal
pretty_name: Myanmar Traditional Clothing (MACCI subset)
size_categories:
- n<1K
---

# Myanmar Traditional Clothing

A structured subset of the [Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset) (DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)), curated by **Nang Htike Aung** (ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)), independent researcher and dataset creator.

**508 images** of Myanmar traditional clothing and textiles, organised by ethnic group, textile type and historical era. Rebuilt from the full MACCI release of **10,455 public images** (21,303 registry items): all clothing-category records plus records whose original source title explicitly states traditional clothing.

## Structure

| Folder | Images |
|---|---|
| `historical/colonial/` | 25 |
| `historical/konbaung/` | 5 |
| `images/akha/` | 10 |
| `images/chin/` | 3 |
| `images/kachin/` | 5 |
| `images/karen/` | 17 |
| `images/kayah/` | 10 |
| `images/lahu/` | 2 |
| `images/mon/` | 3 |
| `images/pao/` | 24 |
| `images/rakhine/` | 4 |
| `images/shan/` | 26 |
| `images/unspecified/` | 287 |
| `textiles/acheik/` | 2 |
| `textiles/embroidery/` | 6 |
| `textiles/silk/` | 50 |
| `textiles/weaving/` | 29 |

Empty folders (`images/bamar/male`, `images/bamar/female`, `historical/pagan`, `historical/ava`) are kept for structure: no current record's source metadata states those labels.

## Labelling rule

Ethnic, gender and era labels come **only from source metadata** (original title, source description, source category, source date). Ethnicity is never inferred from appearance. Records whose source does not state an ethnic group are in `images/unspecified/`; the word "Burmese" alone is not treated as Bamar. Each record's `classification_basis` in `metadata/images.csv` states why it sits in its folder. Folder priority: historical > ethnic > textiles > unspecified.

## Metadata

- `metadata/images.csv` / `images.jsonl` — per-image title, bilingual captions, folder, classification basis, source, licence, SHA-256
- `metadata/sources.csv` — source website/URL, creator, date per image
- `metadata/license_records.csv` — per-image licence and attribution

## Licence

Images keep their **per-record licences** (no blanket licence): 

- CC BY-SA 4.0: 147
- CC BY 2.0: 111
- Public domain: 85
- CC BY-SA 2.0: 59
- CC BY-SA 3.0: 44
- CC0: 33
- CC BY 4.0: 17
- CC BY 3.0: 1
- CC BY-SA 3.0 de: 1

See `LICENSE.md` and `metadata/license_records.csv`. CC BY-SA records require ShareAlike. Documentation and metadata compiled for this subset are CC BY 4.0.

## Citation

Nang Htike Aung (2026). *Myanmar Traditional Clothing* — structured subset of the MACCI Dataset. https://doi.org/10.5281/zenodo.25744373
