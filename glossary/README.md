# MACCI Burmese–English Cultural Glossary

**Author:** Nang Htike Aung — Independent AI Researcher & Dataset Creator  
**Initiative:** Myanmar AI Cultural Contribution Initiative (MACCI)  
**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0) — https://creativecommons.org/licenses/by/4.0/  
**Version:** 1.0, 2026-12-30

An original Burmese–English glossary of **670 cultural terms** covering clothing, food, festivals, architecture, daily life, music, dance, and general (religion-neutral) cultural vocabulary. It is intended to help AI image, video, and language systems — and the people who prompt and evaluate them — use Myanmar cultural terms accurately, with a ready-to-use English example prompt for each term.

## File

- `glossary.csv` — 670 rows plus a header row, UTF-8 encoded.

## Columns

| Column | Description |
|---|---|
| `term_burmese` | The term in Burmese script |
| `transliteration` | A practical romanisation of the Burmese term (not a formal linguistic system) |
| `term_english` | English equivalent or established English name |
| `category` | One of: `clothing`, `food`, `festival`, `architecture`, `daily_life`, `music`, `dance`, `cultural` |
| `definition_en` | Short original definition in English |
| `definition_my` | Short original definition in Burmese |
| `example_prompt_en` | An example English prompt for image/video generation featuring the term |

## Category counts

| Category | Terms |
|---|---:|
| clothing | 75 |
| food | 97 |
| festival | 71 |
| architecture | 97 |
| daily_life | 123 |
| music | 56 |
| dance | 56 |
| cultural | 95 |
| **Total** | **670** |

## Notes on method and scope

- All definitions and example prompts are original text written for MACCI and released under CC BY 4.0. No third-party dictionary text is reproduced.
- Terms are common cultural vocabulary. Definitions are deliberately short and factual; where a detail could not be stated confidently, it is omitted rather than guessed.
- The glossary is religion-neutral: building forms and seasonal festivals are described in cultural and architectural terms, and no person's religion, ethnicity, or other sensitive characteristic is inferred.
- Transliteration is a practical reading aid. Burmese spelling follows common usage; regional and historical variants exist and corrections are welcome.
- Example prompts are starting points for generation and evaluation. They do not guarantee that a given model will render a term correctly — checking outputs against the definitions is part of the intended use.

## How to use

- **Prompting:** copy `example_prompt_en`, or combine `term_english` with the details in `definition_en` (for example, how a garment is worn or how a dish is served).
- **Evaluation:** use the terms and definitions as a checklist when reviewing whether generated images, videos, or text represent Myanmar culture accurately.
- **Language work:** use `term_burmese`, `transliteration`, and `term_english` as a bilingual term list for captions, subtitles, and teaching materials.

## Citation

If you use this glossary, please attribute it as follows:

> Nang Htike Aung (2026). *MACCI Burmese–English Cultural Glossary* (Version 1.0). Myanmar AI Cultural Contribution Initiative (MACCI). Licensed under CC BY 4.0.

```bibtex
@misc{nanghtikeaung_macci_glossary_2026,
  author       = {Nang Htike Aung},
  title        = {MACCI Burmese--English Cultural Glossary},
  year         = {2026},
  version      = {1.0},
  howpublished = {Myanmar AI Cultural Contribution Initiative (MACCI)},
  note         = {Licensed under CC BY 4.0. ORCID: 0009-0006-4711-4533}
}
```

## Related MACCI resources

- Dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- GitHub: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
- ORCID: https://orcid.org/0009-0006-4711-4533
