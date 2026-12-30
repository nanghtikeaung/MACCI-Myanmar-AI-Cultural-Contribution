# Myanmar Traditional Clothing

> **MACCI repository copy** — `datasets/clothing/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **508 images**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing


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

- `metadata/images.csv` / `images.jsonl` — per-image title, bilingual captions, folder, classification basis, `ethnic_group` / `garment_type` / `textile_type` / `period` / `confidence` / `review_status` / `audit_flags`, source, licence, SHA-256
- `metadata/sources.csv` — source website/URL, creator, date per image
- `metadata/license_records.csv` — per-image licence and attribution

## Label fields and review status (audit 2026-12-30)

`metadata/images.csv` / `images.jsonl` carry explicit `ethnic_group`, `garment_type`,
`textile_type`, `period`, `license`, `confidence` and `review_status` fields, plus
`audit_flags`. Labels are derived only from source-stated terms (source title,
description/category term recorded in `classification_basis`, source date); ethnicity
is never inferred from appearance or location, and "Burmese" alone is not treated as
Bamar. Source terms are kept verbatim where they are historical or exonyms
(e.g. "Arakanese (source term)", "Padaung (source term)").

`review_status` values: **Verified** 16 (human-verified pilot records with no label
conflict), **Probable** 170 (source-stated label, not yet human-reviewed),
**Unspecified** 281 (no ethnic/textile/era term in source metadata),
**Pending Cultural Review** 41 (label conflict, terminology question, or an ethnic
term that could not be verified from the recorded source title). `ethnic_group` is
Unspecified for 396 of 508 records. Folder placement is unchanged by the audit;
where folder and source date disagree, `period` follows the source date and
`audit_flags` records the mismatch.

## Filtering acheik (အချိတ် / luntaya)

Acheik is separable inside this clothing dataset — and also available as a
separate dataset: [nanghtikeaung/myanmar-acheik](https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik).
Every record in `metadata/images.jsonl` / `metadata/images.csv` carries
`is_acheik` (boolean; `true`/`false` in the CSV), `subset_tags` (contains
`acheik` when true) and `acheik_evidence` (the source fields that state the
term). A record is tagged only where its source title / original title /
source description / caption explicitly states *acheik* or *luntaya*
(အချိတ် / လွန်းတရာ) as a standalone term — never inferred from appearance.
*Ngacheik / nga cheik* (glutinous rice, e.g. MACCI-001192) is explicitly
**not** acheik textile and is not tagged.

**Acheik records in this dataset: 2 of 508** — `MACCI-000001`
(Acheik htameins, private collection) and `MACCI-010042` (Burmese Acheik),
both in `textiles/acheik/`. The same 2 records are tagged `is_acheik=true`
in the full [MACCI dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(2 of 10,455).

```python
import pandas as pd

df = pd.read_json(
    "hf://datasets/nanghtikeaung/myanmar-traditional-clothing/metadata/images.jsonl",
    lines=True,
)
acheik_df = df[df["is_acheik"]]                       # MACCI-000001, MACCI-010042

from datasets import load_dataset
ds = load_dataset("nanghtikeaung/myanmar-traditional-clothing", split="train")
names = ds.features["label"].names                    # viewer label = folder
acheik = ds.filter(lambda x: names[x["label"]] == "acheik")   # 2 records
```

## Licence

Images keep their **per-record licences** (no blanket licence): 

- CC BY-SA 4.0: 155
- CC BY 2.0: 112
- Public domain: 85
- CC BY-SA 2.0: 60
- CC BY-SA 3.0: 44
- CC0: 33
- CC BY 4.0: 17
- CC BY 3.0: 1
- CC BY-SA 3.0 de: 1

See `LICENSE.md` and `metadata/license_records.csv`. CC BY-SA records require ShareAlike. Documentation and metadata compiled for this subset are CC BY 4.0.

## Links

- **SSRN paper:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7885340
- **DOI (Zenodo archive):** https://doi.org/10.5281/zenodo.25744373
- **GitHub:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution (audit docs under `audit/`, LoRA research under `research/lora/`)
- **Kaggle mirror:** https://www.kaggle.com/datasets/nanghtikeaung/macci-myanmar-cultural-dataset
- **Landing page:** https://nanghtikeaung.github.io/
- **ORCID:** https://orcid.org/0009-0006-4711-4533
- **Counts:** this clothing subset — **508 images**; full MACCI dataset ([Myanmar AI Cultural Contribution Initiative (MACCI) Dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)) — **10,455 images**

## Citation

Nang Htike Aung (2026). *Myanmar Traditional Clothing* — structured subset of the MACCI Dataset. https://doi.org/10.5281/zenodo.25744373
