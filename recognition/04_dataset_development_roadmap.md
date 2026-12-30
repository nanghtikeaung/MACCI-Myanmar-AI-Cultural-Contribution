# 04 — Dataset Development Roadmap (30-Series)

**Founder / Creator:** Nang Htike Aung · ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) · **Initiative:** Myanmar AI Cultural Contribution Initiative (MACCI) · Prepared 2026-12-30. No partnership, endorsement, award or affiliation is claimed beyond the verified facts stated. Nothing in this pack was sent to any organisation.

> **Attribution requirement (applies to every MACCI output):** Founder/creator **Nang Htike Aung** (ORCID 0009-0006-4711-4533) must be credited in all datasets, subsets, documentation, models/LoRAs, benchmark, glossary, papers, model/dataset cards and derivative works that use MACCI. Standard citation: Nang Htike Aung (2026). *Myanmar AI Cultural Contribution Initiative (MACCI) Dataset*. DOI: 10.5281/zenodo.25788222. This credits dataset creation, curation, annotation and documentation — it does **not** claim exclusive ownership of third-party images or of Myanmar cultural heritage; per-record third-party licences (PD/CC0/CC BY/CC BY-SA) and original-creator credits still apply. See `CITATION_POLICY.md`.


## Principle
One master registry, many thematic series. Every series: founder credit **Nang Htike Aung** on card/README/CITATION.cff (CITATION_POLICY.md), per-record licence + source URL, bilingual captions, verification status (`approved` only after human review; otherwise `review_required`), deduplication, and a registry row before publication. Mixed licences are never relabelled CC0/CC BY (see docs/11).

## Current state (verified)
Main 10,455 · Clothing 508 · Thanaka 25 · Acheik 10 · Thingyan 67 · Lacquerware 17 · Performing Arts 163 · Traditional Knowledge glossary 670 terms · Oral Traditions 534 sentences (text only). Food/Crafts/Architecture repos created empty; Ethnic Cultures/Festivals planned. Counts: `master_registry/REGISTRY.md` (2026-12-30).

## Pilot four (deepen first — the recognisable core)
1. **Clothing** (508 → target 1,500 reviewed): longyi/paso/htamein/eingyi/taikpon/gaung baung, period + occasion labels, garment-structure annotation.
2. **Thanaka** (25 → 300): application patterns, bark/grinding stone context; consented original photos to supplement open sources.
3. **Acheik** (10 → 300): weave close-ups, pattern taxonomy, loom process; flag `related_unconfirmed` honestly until evidenced.
4. **Thingyan** (67 → 400): water festival sequence, attire, regional variation, date/place metadata.

## The 30 series
| # | Series | Modality | Phase |
|---|---|---|---|
|1|Traditional Clothing|image|Pilot/live|
|2|Thanaka|image|Pilot/live|
|3|Acheik & Textiles|image|Pilot/live|
|4|Thingyan & Festivals|image/video|Pilot/live|
|5|Architecture & Heritage Sites|image|1|
|6|Lacquerware|image|live, deepen|
|7|Performing Arts & Dance|image/video|live, deepen|
|8|Food & Cuisine|image/text|1|
|9|Crafts & Artisans|image/video|1|
|10|Ethnic Cultures (self-identified sources only; never inferred)|image/text|1|
|11|Traditional Knowledge Glossary|text|live (670→2,000)|
|12|Oral Traditions & Sentence Bank|text→audio|live text; audio phase 2|
|13|Burmese Voice (consented, TTS-quality; Common Voice contribution)|audio|2|
|14|Music & Instruments|image/audio|2|
|15|Historical Periods (Pyu/Bagan/Inwa/Konbaung, period-separated)|image/text|2|
|16|Daily Life & Markets|image|2|
|17|Religious & Ceremonial Life (respectful, source-labelled)|image|2|
|18|Wedding & Life-Cycle Ceremonies|image|2|
|19|Agriculture & Rural Life|image|2|
|20|River, Coast & Landscape|image|2|
|21|Scripts, Manuscripts & Calligraphy|image/text|3|
|22|Traditional Medicine & Plants (descriptive, no medical claims)|image/text|3|
|23|Sports & Traditional Games (incl. chinlone)|image/video|3|
|24|Children's Culture & Education|image/text|3|
|25|Urban Myanmar & Modern Life (anti-stereotype balance)|image|3|
|26|Diaspora & Contemporary Creators (consented)|image/text|3|
|27|Video Motion References (dance/gesture/ceremony clips)|video|3|
|28|3D / Spatial Heritage (photogrammetry where licensed)|3D|3|
|29|Benchmark & Evaluation Sets|text/image|live v1 → v2|
|30|Synthetic & LoRA Outputs (clearly labelled synthetic, never mixed into source data)|image|3|

## Phases
- **Phase 0 (done):** master + pilot subsets, DOI, mirrors, glossary, benchmark v1.
- **Phase 1 (months 1–3):** deepen pilot four; publish Architecture/Food/Crafts from allowlist sources; human-review sprint on highest-value `review_required` records; registry v2 with per-series DOI/version notes.
- **Phase 2 (months 4–8):** series 13–20; consented voice pilot; contributor programme with consent forms + attribution registry.
- **Phase 3 (months 9–12):** series 21–30; benchmark v2; Zenodo v2.0 archival release; dataset paper revision.
## Master registry rules
Single source of truth (`master_registry/registry.csv|json`): series, HF repo, count, status, licence policy, creator (always Nang Htike Aung), DOI link, last-verified date. No series is "published" until API-verified public; empty repos are labelled pending. Quality gates: rights screen before download, dedup (hash+perceptual), caption review, cultural review queue, flagged records excluded from release.
