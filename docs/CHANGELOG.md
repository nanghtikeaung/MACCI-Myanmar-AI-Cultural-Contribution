# MACCI Changelog

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
Current DOI (v1.1): [10.5281/zenodo.25788222](https://doi.org/10.5281/zenodo.25788222) · Historical v1.0 DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)

All notable changes to the dataset, documentation, and benchmark are
recorded here. Record IDs are stable and never reused; withdrawn records
are listed, not silently deleted. Dates are Asia/Yangon.

## 2026-12-30 — v1.1 Zenodo release and documentation update

- Zenodo v1.1 published for the 10,455-image set: DOI
  [10.5281/zenodo.25788222](https://doi.org/10.5281/zenodo.25788222)
  (https://zenodo.org/records/25788222), creator Nang Htike Aung,
  ORCID 0009-0006-4711-4533. The v1.0 DOI 10.5281/zenodo.25744373
  is historical/superseded and retained for citation history.
- Published Hugging Face subsets cross-linked with verified counts:
  clothing 508, thanaka 25, acheik 10, Thingyan 67 (subset counts overlap
  the main dataset; do not sum them).
- Repository documentation extended/linked: `infrastructure/` (stages
  1–10, including static API), `recognition/` (profile, citation policy,
  roadmaps; no partnership claimed) and `ecosystem/` (Myanmar AI
  ecosystem map; listing is not endorsement).
- Landing page updated: https://nanghtikeaung.github.io/ ,
  https://nanghtikeaung.github.io/macci.html and
  https://nanghtikeaung.github.io/api/v1/datasets.json .

## Unreleased

- Documentation set added: methodology, limitations, ethics/copyright,
  cultural review protocol, contributor guidelines, reproducibility,
  dataset card, updated `CITATION.cff` draft.
- MACCI Cultural Accuracy Benchmark v1 specification formalised
  (100 prompts, rubric, templates). **No benchmark scores have been
  produced yet.**
- GitHub Actions validation workflow added (citation, metadata, and
  documentation checks).

## 2026-12-30 — Clothing expansion (+36) and mirrors

- Added 36 garment-only, face-free traditional-clothing images from
  permissioned sources (Met Open Access CC0, RISD Museum CC0, Wikimedia
  Commons PD/CC BY-SA), after a direction to use permissioned sources only
  rather than social-media scraping.
- Public set: **10,034 images** on Hugging Face
  (https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset);
  GitHub registry/README and landing page (https://nanghtikeaung.github.io/)
  updated to match.
- Kaggle Datasets metadata+sample mirror published and updated
  (https://www.kaggle.com/datasets/nanghtikeaung/macci-myanmar-cultural-dataset).
- ModelScope.ai card mirror published
  (https://modelscope.ai/datasets/NangHtikeAung/macci-myanmar-cultural-dataset);
  its count may lag until an .ai write token is available.
- Zenodo archival package (9,998-image set) upload in progress under
  reserved DOI 10.5281/zenodo.25744373; DOI not yet published. The Zenodo
  package therefore predates the +36 clothing addition.
- Benchmark v1 prompt set (100 prompts) and scoring template created;
  baseline explicitly **not scored**.

## 2026-12-29 — v1.0 public release

- Initial public dataset: **9,998 images** on Hugging Face with README,
  `CITATION.cff`, and metadata/license registries. Two flagged records
  (sensitivity: possible child dancer; protest march) excluded from the
  public release and retained only in the internal registry.
- Internal collection at release: 10,000 downloaded images, 20,846-item
  source registry; category skew toward environment/architecture noted.
- GitHub repository published:
  https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
  (documentation, schema, registry; `LICENSE` covers original docs/code
  only, not third-party images).
- ORCID profile established: 0009-0006-4711-4533. Zenodo draft created with
  reserved DOI 10.5281/zenodo.25744373.
- Pilot (same day, pre-release): 20 traditional-clothing images from
  Wikimedia Commons, individually human-verified and approved by the
  creator; 12 "no restrictions" and 17 personality-restricted candidates
  withheld at the rights gate.
