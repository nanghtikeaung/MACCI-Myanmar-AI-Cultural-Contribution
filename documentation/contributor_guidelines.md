# MACCI Contributor Guidelines

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
Repository: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution

Thank you for helping represent Myanmar culture accurately in AI systems.
These guidelines keep contributions legally reusable and culturally sound.

## 1. Ways to contribute

1. **Corrections** — misidentified garments, sites, festivals, dates, or
   mistranslated captions. Cite the record ID (`MACCI-000000`) and your
   source.
2. **Rights reports** — suspected mislicensing or missing attribution.
   Credible claims trigger withdrawal pending verification.
3. **Cultural review** — category expertise (ethnic dress, historical
   photography, festivals, food) under `CULTURAL_REVIEW_PROTOCOL.md`.
4. **New material** — only from permissioned sources (see §2), or your own
   photographs under a licence you choose from §2 with written consent
   where people are identifiable.
5. **Benchmark rating** — independent scoring of model outputs under
   `benchmark/BENCHMARK_V1_SPEC.md`. Raters must not score their own models.
6. **Documentation/translations** — improvements to these docs, including
   Burmese translations.

## 2. Rights requirements (non-negotiable)

- Accepted licences: Public Domain, CC0, CC BY, CC BY-SA. NC/ND and
  unclear labels are not accepted.
- Provide for every item: source URL, creator, credit line, licence and
  licence URL, and date. Metadata-first: do not upload files whose rights
  have not been verified.
- Never submit material scraped from social media, stock sites whose terms
  forbid dataset redistribution, or behind paywalls/authentication.
- Do not submit AI-generated images as photographs. Clearly labelled
  synthetic examples may be proposed for the benchmark's failure-mode
  illustrations only, with model and prompt disclosed.
- Identifiable people: submit only with a licence that covers redistribution
  and, for private individuals, their consent. No images of minors in
  performance or sensitive contexts. No biometric/face data, ever.

## 3. Cultural accuracy requirements

- Be specific: name the garment (acheik longyi, paso, taikpon), site,
  festival, or dish — not "traditional Asian clothing".
- Never infer ethnicity, religion, or identity from appearance. State only
  what source metadata or unmistakable context supports; otherwise
  `UNKNOWN`.
- Historical claims need a citable source. Flag colonial-era terminology
  rather than repeating it uncritically.
- Burmese text: standard written Burmese, Unicode (not Zawgyi). English
  caption is canonical where nuance differs.

## 4. Process

1. Open a GitHub issue describing the contribution (record IDs for
   corrections; source list for new material) before large pull requests.
2. Pull requests: one logical change per PR; documentation in Markdown;
   metadata changes must pass the CI validation workflow.
3. New records enter as `review_required` and are approved only after
   individual review — no auto-approval, including for the creator's own
   additions beyond the documented pilot.
4. The creator makes final inclusion/status decisions and records them in
   `CHANGELOG.md`. Contributors are credited in release notes with their
   permission; contribution does not imply co-authorship of the dataset
   unless separately agreed in writing.

## 5. Code of conduct (summary)

Be respectful toward Myanmar communities and fellow contributors; no
harassment, no political campaigning in issues/PRs, no misrepresentation
of credentials or rights. The creator may remove contributions or
contributors that violate these guidelines or the ethics policy
(`ETHICS_AND_COPYRIGHT.md`).
