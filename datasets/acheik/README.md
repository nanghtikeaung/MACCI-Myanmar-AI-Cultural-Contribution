# Myanmar Acheik

> **MACCI repository copy** — `datasets/acheik/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **10 images (2 source-evidenced + 8 related_unconfirmed)**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik


**Creator and dataset curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I created this dedicated dataset for **acheik** (အချိတ်), the Myanmar
luntaya wavy-pattern woven textile worn as htamein and longyi — because
legally reusable acheik images are scarce, and generative AI systems so
often render the pattern inaccurately or omit it entirely. It is a focused
subset of my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).
The same records also remain in the main MACCI dataset and in the
[Myanmar Traditional Clothing](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing)
subset; this dataset gathers them in one place.

## Evidence levels — please read

**10 images** with bilingual Burmese–English captions and per-record
provenance, in two clearly labelled evidence tiers (`evidence_level` in
the metadata):

| Tier | Images | Meaning |
|---|---:|---|
| `source_evidenced` | 2 | The source title/description explicitly names acheik (`data/acheik_textile/`) |
| `related_unconfirmed` | 8 | Acheik-related longyi / weaving / shop context records whose source does **not** confirm acheik pattern; included for context and pending review, **not** counted as source-evidenced acheik |

I do not infer acheik from appearance alone: generic longyi images are
never relabelled as acheik. Records whose names merely contain the
substring "acheik" for unrelated subjects (for example *ngacheik*,
glutinous rice) are excluded. If you need only confirmed acheik, filter
to `evidence_level = source_evidenced`.

| Folder | Images | Content |
|---|---:|---|
| `data/acheik_textile/` | 2 | Source-evidenced acheik textiles |
| `data/worn/` | 3 | Related: htamein/longyi worn (unconfirmed) |
| `data/shop_textiles/` | 3 | Related: longyi textiles for sale (unconfirmed) |
| `data/weaving/` | 2 | Related: longyi weaving on a loom (unconfirmed) |

## Metadata

- `data/metadata.jsonl` — imagefolder metadata joining each image
  (`file_name`) to its record, so the dataset viewer shows image + captions.
- `metadata/metadata.jsonl` / `metadata/metadata.csv` — full records:
  `record_id`, `source_record_id`, `existing_macci_id`, `subtype`,
  `evidence_level`, `evidence_note`, `file`, `title`, `caption_en`,
  `caption_my`, `source`, `creator`, `license`, `license_url`,
  `source_url`, `download_url`, `description`, dimensions, SHA-256,
  `quality_flags`, `review_status`, `human_verified`, and `attribution`.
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

- CC BY 2.0: 3
- CC BY-SA 3.0: 2
- Public domain: 2
- CC BY-SA 4.0: 1
- CC BY-SA 2.0: 1
- CC0: 1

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
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
- **GitHub:** https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
- **Kaggle mirror (main dataset):** https://www.kaggle.com/datasets/nanghtikeaung/macci-myanmar-cultural-dataset
- **Landing page:** https://nanghtikeaung.github.io/
- **ORCID:** https://orcid.org/0009-0006-4711-4533

No partnership, endorsement, official recognition or model integration is claimed.

## Citation

```bibtex
@dataset{nanghtikeaung_myanmar_acheik_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar Acheik — dedicated subset of the Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik},
  doi       = {10.5281/zenodo.25744373}
}
```

Please also cite the parent MACCI dataset:
Nang Htike Aung (2026). *Myanmar AI Cultural Contribution Initiative (MACCI)
Dataset*. https://doi.org/10.5281/zenodo.25744373
