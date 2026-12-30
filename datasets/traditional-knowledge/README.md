# Myanmar Traditional Knowledge

> **MACCI repository copy** — `datasets/traditional-knowledge/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published (text)** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **670 glossary terms (text; 0 images)**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge


**Creator and author: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

I wrote this glossary because AI systems — and the people prompting and
evaluating them — keep getting Myanmar cultural terms wrong: a longyi becomes
a generic skirt, acheik pattern disappears, mohinga loses its name. This is an
original Burmese–English glossary of **670 traditional-knowledge terms**
with definitions in both languages and a ready-to-use English example prompt
for every term. It is the terminology companion to my
[Myanmar AI Cultural Contribution Initiative (MACCI) dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).

## Contents

- `data/glossary.csv` / `data/glossary.jsonl` — 670 terms, columns
  `term_burmese`, `transliteration`, `term_english`, `category`,
  `definition_en`, `definition_my`, `example_prompt_en`.
- `docs/terminology.md` — the same terms grouped by category as a readable table.
- `docs/cultural_notes.md` — my short orientation notes per category, with method and limits.

| Category | Terms |
|---|---:|
| architecture | 97 |
| clothing | 75 |
| cultural | 95 |
| daily_life | 123 |
| dance | 56 |
| festival | 71 |
| food | 97 |
| music | 56 |
| **Total** | **670** |

## Method and scope

All definitions, notes and example prompts are original text written for MACCI;
no third-party dictionary text is reproduced. Terms are common cultural
vocabulary, described in religion-neutral terms, and no person's religion,
ethnicity or other sensitive characteristic is inferred. Transliteration is a
practical reading aid. Where a detail could not be stated confidently, it is
omitted rather than guessed — corrections from knowledge holders are welcome
via the Community tab.

## Licence

CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/ — please attribute
Nang Htike Aung / MACCI.

## Citation

> Nang Htike Aung (2026). *Myanmar Traditional Knowledge: MACCI Burmese–English
> Cultural Glossary* (Version 1.0, 670 terms). Myanmar AI Cultural
> Contribution Initiative (MACCI). Licensed under CC BY 4.0.
> Parent dataset DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373).
> ORCID: 0009-0006-4711-4533.

## Related MACCI datasets

- **Main MACCI dataset (10,455 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- **Myanmar Architecture:** https://huggingface.co/datasets/nanghtikeaung/myanmar-architecture
- **Myanmar Oral Traditions (voice sentences, no audio yet):** https://huggingface.co/datasets/nanghtikeaung/myanmar-oral-traditions
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
