# 06 — Benchmark Plan: Myanmar Cultural Fidelity

**Founder / Creator:** Nang Htike Aung · ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) · **Initiative:** Myanmar AI Cultural Contribution Initiative (MACCI) · Prepared 2026-12-30. No partnership, endorsement, award or affiliation is claimed beyond the verified facts stated. Nothing in this pack was sent to any organisation.

> **Attribution requirement (applies to every MACCI output):** Founder/creator **Nang Htike Aung** (ORCID 0009-0006-4711-4533) must be credited in all datasets, subsets, documentation, models/LoRAs, benchmark, glossary, papers, model/dataset cards and derivative works that use MACCI. Standard citation: Nang Htike Aung (2026). *Myanmar AI Cultural Contribution Initiative (MACCI) Dataset*. DOI: 10.5281/zenodo.25788222. This credits dataset creation, curation, annotation and documentation — it does **not** claim exclusive ownership of third-party images or of Myanmar cultural heritage; per-record third-party licences (PD/CC0/CC BY/CC BY-SA) and original-creator credits still apply. See `CITATION_POLICY.md`.


## Current state (verified, no invented scores)
v1 live: **100 prompts** (`benchmark/prompts.csv|json`), 6 categories — clothing 20, architecture 20, festival 15, food 15, daily life 15, historical 15 — each with expected elements, common failure modes, scoring focus; EN canonical, MY where provided. **No baseline run has been scored yet** (`benchmark/baseline_results.md`); the SDXL LoRA qualitative judgement is explicitly not a benchmark score. No score for any model may be quoted until a protocol run exists.

## Target: 10 categories (v2, 200 prompts)
1 Clothing & garment structure · 2 Thanaka & adornment · 3 Acheik & textile pattern · 4 Architecture & heritage · 5 Festivals & ceremony · 6 Food & cuisine · 7 Daily life & markets · 8 Historical period separation · 9 Performing arts & music · 10 Ethnic & regional diversity (anti-stereotype). Map v1's 6 categories into these; add 100 prompts with Myanmar reviewer sign-off.

## Methodology
Fixed prompt verbatim; record model/version/settings/negative prompt/LoRA+weight; 4 seeds/prompt, no cherry-picking/re-rolls; refusals/errors recorded as results; EN and MY runs reported separately; blinded, shuffled scoring; creator credit Nang Htike Aung + DOI on every report.
## Rubric (0–5 per dimension, N/A excluded)
Garment accuracy · thanaka · acheik pattern · longyi structure · architecture · cultural appropriateness (stereotype/anachronism/caricature; 0–1 flagged regardless) · image quality (kept independent — beauty never compensates for cultural error). Report per-dimension + per-category means, % ≥4 cultural appropriateness, N, inter-rater agreement; never a single headline number alone.
## Human review
≥2 Myanmar raters/prompt set, calibration round on anchor images, reconciliation for ≥2-point disagreements, rater guide with reference photos; raters credited (with consent), conflicts disclosed; automated VLM judging only as a labelled secondary signal, validated against human scores.
## Scripts plan (to build; not yet claimed built)
`generate.py` (API/local adapters, seed-locked, manifest JSON) · `blind.py` (rename/shuffle) · `score_sheet.py` (scoring_template.csv → validated entries) · `aggregate.py` (means, CIs, per-dimension tables) · `report.py` (markdown + charts). Release prompts, rubric, raw scores and generation manifests with each run for reproducibility.
## Publication ethics
Publish negative results; invite labs to self-run; version prompts (v1 frozen); no leaderboard claim without N/settings; corrections policy.
