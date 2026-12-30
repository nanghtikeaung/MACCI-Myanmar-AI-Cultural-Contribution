# Myanmar Oral Traditions — Burmese Voice Sentences

> **MACCI repository copy** — `datasets/oral/` in [MACCI-Myanmar-AI-Cultural-Contribution](https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution). Image/data files live on Hugging Face; this folder holds the dataset card, licence and metadata. Counts overlap the main MACCI dataset and other subsets — do not sum them.
>
> **Status: Published (text)** on Hugging Face (verified via the Hugging Face API, 2026-12-30). Count: **534 Burmese sentences (text only; no audio yet)**. Hugging Face: https://huggingface.co/datasets/nanghtikeaung/myanmar-oral-traditions


**Creator and author: Nang Htike Aung** — Independent AI Researcher & Dataset Creator
ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) ·
Hugging Face: [nanghtikeaung](https://huggingface.co/nanghtikeaung) ·
GitHub: [nanghtikeaung](https://github.com/nanghtikeaung)

> **⚠ Text only — there is NO audio in this release yet.** This dataset
> publishes the sentence bank and the consent/recording plan for a future
> consented Burmese voice corpus. No recordings have been made or released;
> do not cite this as a speech/audio dataset.

Burmese is severely under-resourced for speech AI, and the words generic
corpora miss are exactly the cultural ones — longyi, acheik, mohinga,
Thingyan, hsaing waing. I wrote **534 original Burmese sentences**
built around my [MACCI glossary](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge)
so that, once recorded with consent, they can seed TTS/ASR work and Mozilla
Common Voice activation for Burmese. This is part of my
[Myanmar AI Cultural Contribution Initiative (MACCI)](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset)
(DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).

## Contents

- `data/sentences.csv` / `data/sentences.jsonl` — 534 sentences,
  columns `id`, `sentence_my`, `transliteration`, `english`, `category`,
  `source_term`.
- `docs/voice_plan.md` — why, sentence-bank design, Common Voice activation
  path, recording and release plan.
- `docs/consent_form.md` — bilingual speaker consent form; every speaker signs
  before recording, nobody's voice is used without explicit written consent.
- `docs/recording_guide.md` — recording setup and quality guide.

| Category | Sentences |
|---|---:|
| architecture | 60 |
| clothing | 75 |
| cultural | 80 |
| dance | 40 |
| everyday | 71 |
| festival | 71 |
| food | 97 |
| music | 40 |
| **Total** | **534** |

Sentences are natural spoken Burmese, short and TTS-friendly, one clear idea
each, no political content and no brand names. Transliteration is a practical
reading aid, not a phonemic transcription. 534 is a seed: the plan in
`docs/voice_plan.md` targets growth toward 2,000–5,000 sentences.

## Licence

Sentence text: **CC0 1.0** (original sentences written for MACCI, released so
they can be imported into Common Voice-style sentence pools).
Documentation (`docs/`, this card): CC BY 4.0, attribute Nang Htike Aung / MACCI.
Any future audio will be released only under the terms each speaker consents
to in `docs/consent_form.md` — no audio licence is granted by this release
because no audio exists in it yet.

## Citation

> Nang Htike Aung (2026). *Myanmar Oral Traditions — Burmese Voice Sentences*
> (Version 1.0, 534 sentences, text only, no audio yet). Myanmar AI
> Cultural Contribution Initiative (MACCI). Sentences CC0 1.0.
> Parent dataset DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373).
> ORCID: 0009-0006-4711-4533.

## Related MACCI datasets

- **Main MACCI dataset (10,455 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- **Myanmar Traditional Knowledge (glossary):** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge
- **Myanmar Architecture:** https://huggingface.co/datasets/nanghtikeaung/myanmar-architecture
- **Zenodo archive / DOI:** https://doi.org/10.5281/zenodo.25744373
