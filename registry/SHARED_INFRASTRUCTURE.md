# MACCI Shared Infrastructure

**Creator and curator: Nang Htike Aung** — Independent AI Researcher & Dataset
Creator (ORCID: https://orcid.org/0009-0006-4711-4533)

This document defines the common infrastructure shared by the MACCI main
dataset and every thematic subset listed in [`REGISTRY.md`](REGISTRY.md):
Clothing, Thanaka, Acheik, Thingyan, Traditional Knowledge and Oral
Traditions (text), and the pending Lacquerware, Performing Arts, Food,
Crafts, Ethnic Cultures, Festivals and Architecture subsets. A subset is not ready to publish
until it satisfies everything below. Pending subsets are planned names only —
they are not live and must not be cited as published.

## 1. How subsets relate to the main dataset

- **One master, many views.** `nanghtikeaung/myanmar-ai-cultural-dataset`
  (10,455 images, verified 2026-12-30) is the master collection. Each subset
  is a thematic view and/or dedicated republication of records drawn from
  main, plus — where stated on its card — further allowlist records collected
  for that theme (e.g. Thingyan: 47 records from main + 20 further Wikimedia
  Commons records = 67).
- **Acheik, Thanaka and Thingyan stay in main *and* exist separately.**
  Publishing `myanmar-acheik`, `myanmar-thanaka` or
  `myanmar-thingyan-water-festival` does not remove those records from main;
  filtering them out of a subset does not remove them from main either. The
  same holds for Clothing (508 images, derived from main). Users who need
  everything should use main; users who need one theme should use the subset.
- **Counts overlap — never sum them.** Subset counts overlap main and each
  other. There is no "MACCI total" obtained by adding subset counts.
- **Stable identity.** A record keeps its `record_id` (e.g. `MACCI-000001`)
  and `sha256` in every dataset it appears in, so cross-dataset
  deduplication is by `record_id` / `sha256`, never by filename or caption.
  Subset-local IDs, where used, must map back to the MACCI `record_id`
  (e.g. `existing_macci_id`) in the subset metadata.
- **Evidence-only tagging.** Subset membership is decided by source evidence
  (source title / original title / source description / category explicitly
  naming the theme), never by appearance alone. Acheik is the worked example:
  `is_acheik` is true only where the source explicitly states *acheik* or
  *luntaya* (အချိတ် / လွန်းတရာ) as a standalone term (`ngacheik` rice is
  excluded), with the evidence recorded in `acheik_evidence`; the separate
  acheik dataset keeps its 8 context records explicitly labelled
  `related_unconfirmed` rather than relabelling them as acheik. Apply the
  same pattern to every new subset: confirmed vs. related/context records are
  labelled, never blended.

## 2. Common metadata schema

Every subset ships machine-readable metadata (`metadata.jsonl` and/or
`metadata.csv`, plus a per-record license file such as
`metadata/license_records.csv`) with one record per image and, at minimum,
these field groups. Field names follow the main dataset schema
(`schema/README.md` in the GitHub repository); a subset may add theme fields
but must not rename or drop the common ones.

| Group | Fields |
|---|---|
| Identity | `record_id`, `category`, `subcategory`, `subset_tags`, theme evidence fields (e.g. `is_acheik`, `acheik_evidence`) |
| Caption | `title`, `original_title`, `caption_my`, `caption_en` (bilingual Burmese–English), `source_description` |
| Media | `media_type`, `media_path`, `file_format`, `original_width`, `original_height`, `downloaded_width`, `downloaded_height`, `downloaded_bytes`, `sha256`, `dhash`, `source_sha1` |
| Provenance | `source_website`, `source_url`, `download_url`, `downloaded_from_url`, `creator`, `credit`, `publication_date`, `discovered_via` |
| Rights | `license`, `license_url`, `usage_terms`, `commercial_use`, `redistribution`, `attribution_required`, `attribution_text`, `rights_conditions`, `copyright_restrictions` |
| Annotation | `clothing`, `colour`, `accessories`, `pose`, `camera_angle`, `environment`, `activity`, `historical_period`, `cultural_context` (theme subsets extend this group, e.g. textile type, festival activity) |
| Curation | `quality_flags`, `review_notes`, `rights_status`, `quality_status`, `human_verified`, `verified_by`, `verified_date`, `excluded_from_public_release` |
| Attribution of curation | `dataset_creator_curator` (`Nang Htike Aung`), `project` (Myanmar AI Cultural Contribution Initiative (MACCI)) |

Rules: unverified information is recorded as `UNKNOWN`, never fabricated;
ethnicity, religion, identity or other sensitive personal characteristics are
never inferred from appearance; AI-generated images are never presented as
authentic historical references.

## 3. License policy (identical for every subset)

- **No blanket license.** The images are third-party works under their
  original per-record licenses. Every MACCI dataset card carries
  `license: other`, and the per-record license registry travelling with the
  dataset is authoritative. MACCI's own contribution — curation, bilingual
  annotation, documentation, quality assurance by Nang Htike Aung — does not
  relicense any image.
- **Original-text subsets are the exception:** Traditional Knowledge
  (670-term glossary, `cc-by-4.0`) and Oral Traditions (534-sentence bank,
  `cc0-1.0`, text only — no audio yet) are original text authored for MACCI
  and carry their stated text licenses. That exception never extends to
  third-party images, which always follow the per-record policy below.
- **Download allowlist only (images):** public domain (basis verified on the source
  file page), CC0, CC BY (any version/port), CC BY-SA (any version/port).
  Everything else is withheld: NC, ND, NC-ND, "No restrictions", unclear or
  missing labels, GFDL/FAL/GODL/OGL and other non-allowlist terms, and any
  record flagged with personality/trademark/other restrictions, until a
  documented rights review approves it.
- **User obligations:** CC BY and CC BY-SA records require attribution (use
  the record's `attribution_text`) and a license notice, with changes
  indicated; CC BY-SA additionally requires ShareAlike for adaptations where
  the license applies. Public-domain/CC0 records need no attribution legally,
  but provenance credit in the registry should be kept when redistributing.
  Never strip per-record attribution or license notices when redistributing,
  mirroring, or training.
- **Mirrors and derivatives** (Kaggle, ModelScope, Zenodo, GitHub, landing
  page, LoRA/model releases) must carry the same per-record terms and status
  wording, exclude excluded records, and never be relabelled CC0/CC BY. A
  mirror that cannot carry per-record terms is labelled "other / mixed
  per-record licenses" with a link to the registry. Model releases trained on
  BY-SA material need a documented ShareAlike assessment before publishing.
- **Takedown/correction:** a disputed record is marked excluded immediately,
  removed from the next release of every mirror, and kept as a tombstone
  registry row with the reason and decision date. Corrections are made in the
  source metadata first, then regenerated into every sub-registry and mirror
  in the same change.

## 4. Review protocol

- **Status lifecycle, per record:** `APPROVED` (human-verified rights +
  quality by the creator, verifier and date recorded) · `REVIEW_REQUIRED`
  (rights-screened at download against the allowlist, not yet human-verified
  record by record) · `EXCLUDED` (withheld from public release by creator
  decision, retained internally only — currently `MACCI-000973` and
  `MACCI-000980`, which must never be published, mirrored, or trained on, in
  main or any subset).
- **No auto-approval.** No record is approved by a script, crawl, or audit.
  Status changes require an explicit creator decision recorded with a date.
  Public wording is "rights-screened before download; per-record licenses;
  human verification ongoing" — never "verified" / "human-verified" /
  "fully rights-cleared" for a whole subset until that verification has
  actually happened.
- **Pre-publish checks for a new subset:** allowlist screen on every record;
  excluded records absent; exact/near-duplicate check (`sha256` / `dhash`);
  bilingual captions present; per-record `source_url`, `license`,
  `license_url` and `attribution_text` present; theme membership
  evidence-only with related/context records labelled; dataset card counts
  regenerated from the packaged metadata (never copied from a plan); then
  verify the live repo via the Hugging Face API before marking it published
  in the Master Registry.
- **Sensitive content:** children as main subjects and flagged sensitive
  content stay excluded; ethnicity/religion/identity are never inferred from
  appearance; a public takedown/report route to the creator stays in every
  dataset card.

## 5. Citation

Cite the dataset you actually used, and credit per-record image creators from
the license registry. Main dataset:

```bibtex
@dataset{nanghtikeaung_macci_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset},
  doi       = {10.5281/zenodo.25744373},
  note      = {ORCID: 0009-0006-4711-4533}
}
```

For a subset, use the same form with the subset title and its Hugging Face
URL (e.g. `https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka`),
keep the author and ORCID, and add `note = {Subset of the MACCI dataset,
DOI: 10.5281/zenodo.25744373}`. The Zenodo DOI archives the main dataset;
subsets do not mint competing DOIs. Each published subset also ships its own
`CITATION.cff`. Pending subsets have no citation until they are published and
verified in the Master Registry.

## 6. Versioning

- **Registry version:** `registry.json` carries a `version` and
  `verified_on` date (v1.0, 2026-12-30). Any status/count change updates
  `REGISTRY.md`, `registry.csv` and `registry.json` together in one commit
  and bumps the version (patch for count refreshes, minor for a newly
  published subset, major for a schema/policy change).
- **Dataset versions:** each Hugging Face repo is versioned by its git
  revision; cite the revision SHA when exact reproducibility matters. Card
  counts, license/source tables and this registry are regenerated from the
  packaged metadata at each release — stale copied numbers are a defect.
- **Main archive:** the Zenodo record (DOI 10.5281/zenodo.25744373) is the
  canonical archived release of the main dataset; Hugging Face is the living
  distribution. Subset releases note which main-dataset state they were
  derived from (date + count) on their cards.
- **No silent changes:** records are never quietly swapped under the same
  `record_id`; removals follow the takedown/tombstone rule in §3, and
  additions get new IDs.

## 7. Adding a new subset (checklist)

1. Collect only allowlist-licensed records with full provenance (§2–§3);
   evidence-only theme tagging (§1).
2. Run the pre-publish checks (§4); confirm excluded records are absent.
3. Publish the Hugging Face repo with `license: other`, bilingual captions,
   per-record license file and `CITATION.cff` (§5).
4. Verify live via the HF API (HTTP 200, public, image count from
   `siblings`), then flip the Master Registry entry from pending to
   published with count and verification date in one commit (§6). Until that
   verification, the subset stays "Pending — not live" everywhere.
