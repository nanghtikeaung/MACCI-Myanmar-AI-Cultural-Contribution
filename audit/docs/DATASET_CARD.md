---
language:
  - my
  - en
license: other
license_name: per-record-mixed-cc
license_link: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution/blob/main/docs/ETHICS_AND_COPYRIGHT.md
pretty_name: MACCI — Myanmar AI Cultural Contribution Initiative Dataset
task_categories:
  - image-to-text
  - text-to-image
tags:
  - myanmar
  - burmese
  - cultural-heritage
  - multimodal
  - generative-ai
  - open-dataset
---

# MACCI — Myanmar AI Cultural Contribution Initiative Dataset

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
DOI (reserved, publication pending at time of writing): [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)
Images: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
Docs/code: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
Landing page: https://nanghtikeaung.github.io/

## Dataset summary

MACCI is a legally reusable Myanmar cultural image dataset (10,034 public
images at the 2026-12-30 update) with bilingual Burmese–English captions,
structured cultural fields, and per-record provenance and licensing. It
covers traditional clothing, architecture and heritage, festivals, food,
crafts, daily life, and historical scenes, curated so AI systems can learn
and be evaluated on Myanmar culture in its own terms rather than
neighbouring-culture substitutes.

## Licensing — read carefully

There is **no single licence for the images**. Each record is Public
Domain, CC0, CC BY, or CC BY-SA (majority CC BY-SA) as recorded in the
license registry, with creator credit and attribution text. The collection
must not be relabelled CC0/CC BY as a whole. Original MACCI documentation
and benchmark text are separately licensed (benchmark text CC BY 4.0).
See `ETHICS_AND_COPYRIGHT.md`.

## Structure

Each record: stable ID (`MACCI-000001`), category/subcategory, bilingual
captions, cultural fields (clothing, colour, accessories, pose,
environment, activity, historical period, context), provenance (source,
creator, credit, URLs, dates), licence fields, integrity fields
(dimensions, SHA-256, dHash), and review/quality status. Unverifiable
values are `UNKNOWN`. Ethnicity/religion/identity are never inferred from
appearance.

## Curation and review

Permissioned sources only (Wikimedia Commons, Met/RISD/Smithsonian open
access, and other GLAM collections recorded per record), metadata-first
rights gate, duplicate screening, and risk-prioritised human cultural
review (`CULTURAL_REVIEW_PROTOCOL.md`). Sensitivity-flagged records are
excluded from the public release. MACCI does not claim every public record
has completed individual human cultural review — see
`DATASET_LIMITATIONS.md` for coverage skew, caption-error, and licensing
limitations before use.

## Intended use

Cultural-accuracy evaluation (see the MACCI Cultural Accuracy Benchmark
v1, 100 prompts — no scores published yet), research, education, and
licence-compliant model training with attribution. Not for face
recognition/identification, demographic inference about depicted people,
or deceptive documentary-style generation.

## Citation

Cite the DOI above (once published; until then cite the Hugging Face
dataset and this card) and credit per-record image creators from the
license registry. Machine-readable metadata: `CITATION.cff`.

```bibtex
@dataset{nanghtikeaung_macci_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25744373},
  url       = {https://doi.org/10.5281/zenodo.25744373}
}
```
