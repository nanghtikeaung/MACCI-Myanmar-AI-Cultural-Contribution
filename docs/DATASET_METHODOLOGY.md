# MACCI Dataset Methodology

**Myanmar AI Cultural Contribution Initiative (MACCI)**
Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
Dataset DOI (reserved, publication pending at time of writing): [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)
Public images: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
Code/docs: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution
Landing page: https://nanghtikeaung.github.io/

## 1. Purpose

MACCI is a legally reusable Myanmar cultural image dataset with bilingual
(Burmese–English) annotations and per-record provenance and licensing. It
exists because generative and multimodal AI systems routinely substitute
generic "Southeast Asian", Thai, Indian, or other neighbouring visual tropes
for Myanmar clothing, architecture, festivals, food, and daily life. MACCI
provides rights-cleared reference material and an evaluation benchmark
(`benchmark/BENCHMARK_V1_SPEC.md`) so model builders can measure and improve
Myanmar cultural accuracy.

## 2. Scope

- **In scope:** traditional clothing (longyi, paso, acheik, eingyi, taikpon,
  gaung baung, ethnic dress), architecture and heritage sites, festivals and
  ceremonies, food, crafts, daily life, historical scenes and artefacts.
- **Out of scope:** modern political content, private individuals' personal
  data, biometric/face-recognition data, non-consented voice or likeness data,
  and any material whose licence does not permit redistribution.

## 3. Source selection

Only permissioned, openly licensed sources are used, via official APIs or
authorised download endpoints where available. Sources used to date include
Wikimedia Commons, the Metropolitan Museum of Art Open Access (CC0), RISD
Museum (CC0), Smithsonian Open Access / Cooper Hewitt (CC0), and other
museum/GLAM open-access collections recorded per record in the source
registry. Candidate future sources (Europeana, Library of Congress, Internet
Archive, Flickr Commons) are admitted only after the same rights gate below.

Explicitly **not** used: social-media scraping, stock-photo sites whose
licences do not permit dataset redistribution (e.g. Pexels/Unsplash terms),
paywalled or authentication-gated material, and any circumvention of CAPTCHA,
robots restrictions, or access controls.

## 4. Rights gate (applied before download)

1. **Metadata first.** Title, creator, date, licence, restrictions,
   resolution, and source URLs are collected before any file is downloaded.
2. **Eligible licences only:** Public Domain, CC0, CC BY, and CC BY-SA
   (recorded per record with licence URL). NC/ND licences, unclear labels
   (e.g. "no restrictions known" without a licence), and
   personality/publicity-restricted items are withheld.
3. **No blanket licence.** MACCI does not relicense third-party images. Each
   image remains under its original licence; the dataset ships a license
   registry so downstream users can comply record by record. Original MACCI
   documentation and code are licensed separately (see repository `LICENSE`).
4. **ShareAlike consequence.** Because a majority of records are CC BY-SA,
   the collection as a whole must not be relabelled CC0 or CC BY. Derivatives
   of CC BY-SA records (including, potentially, model weights trained
   predominantly on them) need their own licence analysis — see
   `ETHICS_AND_COPYRIGHT.md`.

## 5. Collection and curation

- Discovery is category-driven (clothing, architecture, festival, food,
  daily life, historical), prioritising cultural specificity over volume.
- Near-duplicate series from a single shoot are thinned; exact duplicates are
  removed by SHA-256 and near-duplicates flagged by perceptual hash (dHash).
- Garment-only, face-free clothing images were deliberately added from museum
  CC0 collections so clothing structure can be learned without personal data.
- Records that raise sensitivity concerns (e.g. possibly depicting minors in
  performance contexts, or protest imagery) are excluded from the public
  release even when their licence would permit inclusion.

## 6. Annotation

Each record carries a stable ID (`MACCI-000001` style), category/subcategory,
bilingual captions (`caption_my`, `caption_en`), structured cultural fields
(clothing, colour, accessories, pose, environment, activity, historical
period, cultural context), full provenance (source, creator, credit, URLs,
publication date), licence fields, file integrity fields (dimensions,
SHA-256, dHash), and review/quality status fields.

Annotation rules:

- Missing or unverifiable values are recorded as `UNKNOWN`, never fabricated.
- Ethnicity, religion, and identity are **never inferred from appearance**.
- Captions describe what is visible plus verified source metadata; historical
  claims require a source.
- Burmese captions use standard written Burmese; English captions are the
  canonical reference where the two differ in nuance.

## 7. Quality assurance

- Automated checks: file existence/orphan detection, SHA-256 duplicate
  detection, resolution and format flags, licence-field completeness,
  registry–file reconciliation.
- Human review follows `CULTURAL_REVIEW_PROTOCOL.md`: cultural accuracy,
  caption correctness, sensitivity screening, and licence re-verification.
- **Honesty note:** review is ongoing and prioritised by risk and category.
  MACCI does not claim that every public record has completed individual
  human cultural review; see `DATASET_LIMITATIONS.md`. Records are never
  silently upgraded in status — status changes are logged.

## 8. Versioning and release

- Releases are versioned (`v1.0`, …) with a `CHANGELOG.md` entry recording
  additions, removals, and metadata corrections. Record IDs are stable and
  never reused; removed records are listed as withdrawn, not deleted from
  history.
- The canonical archival copy is the Zenodo deposit (DOI above; reserved
  while upload/publication completes). Hugging Face hosts the browsable
  public images; Kaggle and ModelScope host metadata/sample mirrors that
  point back to the canonical sources. Mirrors may lag the canonical release —
  check `CHANGELOG.md` for the current version and count.
- Note: the Zenodo package and the Hugging Face set may differ by small
  late additions between releases; the changelog states each surface's count.

## 9. Citation

Cite the dataset DOI and credit per-record image creators from the license
registry. Machine-readable citation metadata is in `CITATION.cff`.
