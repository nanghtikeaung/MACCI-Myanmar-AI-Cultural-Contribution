# 08 — Publication Strategy

**Founder / Creator:** Nang Htike Aung · ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) · **Initiative:** Myanmar AI Cultural Contribution Initiative (MACCI) · Prepared 2026-12-30. No partnership, endorsement, award or affiliation is claimed beyond the verified facts stated. Nothing in this pack was sent to any organisation.

> **Attribution requirement (applies to every MACCI output):** Founder/creator **Nang Htike Aung** (ORCID 0009-0006-4711-4533) must be credited in all datasets, subsets, documentation, models/LoRAs, benchmark, glossary, papers, model/dataset cards and derivative works that use MACCI. Standard citation: Nang Htike Aung (2026). *Myanmar AI Cultural Contribution Initiative (MACCI) Dataset*. DOI: 10.5281/zenodo.25788222. This credits dataset creation, curation, annotation and documentation — it does **not** claim exclusive ownership of third-party images or of Myanmar cultural heritage; per-record third-party licences (PD/CC0/CC BY/CC BY-SA) and original-creator credits still apply. See `CITATION_POLICY.md`.


## Canonical objects (keep distinct)
Dataset DOI (Zenodo 10.5281/zenodo.25788222, canonical — no competing HF DOI; mirrors `IsIdenticalTo`, cite Zenodo) · paper DOI (separate, `IsDescribedBy`) · code/registry release DOI (GitHub→Zenodo, `IsSupplementTo`). Founder Nang Htike Aung as creator/author with ORCID on every object (CITATION_POLICY.md).
## Venue map
| Venue | Use | Notes |
|---|---|---|
|Zenodo|Dataset versions + preprint|Canonical; mixed-licence declaration|
|SSRN|Dataset paper|Abstract 7885340 **under review** — never describe as accepted/published until confirmed|
|arXiv|Dataset/benchmark paper|Needs endorsement as independent author (institutional email no longer auto-endorses); seek endorser via community, never fake affiliation|
|OSF|Preregistration of benchmark protocol only|Per docs/11: new Projects closed/becoming read-only; not a data repository; registration DOI must not be confused with dataset DOI|
|Papers With Code|Benchmark listing|Only once scored results + code exist|
|ACL / EMNLP (incl. resource tracks)|Glossary, Burmese cultural NLP, benchmark|Needs evaluation results + related-work rigour|
|ACM (e.g. multimedia/fairness venues)|Cultural fidelity evaluation, dataset documentation|Check calls; no submission claimed|
|IEEE (e.g. data/multimedia venues)|Dataset/LoRA technical report|APC/quality check first; avoid predatory venues|
|Heritage / digital-humanities journals|Cultural documentation, ethics of representation|Strong fit for acheik/thanaka/period-separation work|
|Harvard Dataverse / DANS|Academic mirrors|Custom terms, never CC0 default; DANS eligibility to confirm in writing (docs/11)|
## Seven paper topics
| # | Topic | Research question | Novelty | Method | Target venue |
|---|---|---|---|---|---|
|1|MACCI dataset paper|Can per-record licensing make cultural data reusable at scale?|Licence-registry-first design + bilingual annotation|Pipeline, stats, verification audit|SSRN (under review) → arXiv/resource track|
|2|Cultural-fidelity benchmark|How badly do T2I models misrender Myanmar culture?|Failure taxonomy (sari substitution etc.)|100→200 prompts, blinded Myanmar raters|ACM/IEEE eval venue; Papers With Code|
|3|LoRA adaptation study|Does a small curated LoRA fix garment structure?|Honest negative+positive results|SDXL (failed) vs FLUX, benchmark before/after|Workshop / arXiv|
|4|Glossary as grounding|Does terminology grounding (RAG/prompt) improve cultural accuracy?|670-term bilingual resource|Controlled prompt/RAG ablation|ACL resource track|
|5|Licence-filtered packs|What is lost/gained filtering CC BY-SA out?|Rights-profile dataset design|Subset stats + training comparison|Data-centric venue|
|6|Burmese voice activation|Can consented sentences bootstrap Common Voice Burmese?|Cultural-vocabulary sentence bank|Consent workflow, validation rates|Speech/low-resource workshop|
|7|Representation ethics|Who may dataset-ify a culture, and how is credit preserved?|Single-creator attribution model|Case study + contributor protocol|Heritage/DH journal|
## Rules
No venue, acceptance, citation count or impact claimed before it happens; preprints labelled as such; author = Nang Htike Aung (co-authors only for real contributions); data/code availability statements cite DOI + HF.
