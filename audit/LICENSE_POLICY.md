# MACCI License Policy

Dataset creator and curator: Nang Htike Aung (ORCID 0009-0006-4711-4533).
Audit date: 2026-12-30. Scope: `dataset_v1` (10,457 records) and the public
`hf_release` package (10,455 images). Per-record detail: `LICENSE_AUDIT.csv`.

## 1. No blanket license

There is **no single MACCI license covering the images**, and none may be
claimed. Each image remains under its original per-record license as recorded
in `metadata/license_registry.csv` / `LICENSE_AUDIT.csv`. The Hugging Face
card value `license: other` is correct and must stay. MACCI's original
contribution — curation, bilingual annotation, documentation, quality
assurance by Nang Htike Aung — may be offered for research use with citation;
that offer does not relicense any image.

## 2. Allowlist (download gate)

Only the following may be downloaded into the dataset:

- Public domain (basis verified on the source file page, not assumed)
- CC0
- CC BY (any version/port)
- CC BY-SA (any version/port)

Everything else is withheld: NC, ND, NC-ND, "No restrictions", unclear or
missing labels, GFDL/FAL/GODL/OGL and other non-allowlist terms, and any
record flagged with personality/trademark/other restrictions, until a
documented rights review approves it. Audit result 2026-12-30: **zero**
downloaded records fall outside the allowlist; zero NC/ND records.

## 3. Per-license obligations for users and redistributors

| License class | HF records | Obligation |
|---|---:|---|
| CC BY-SA (all versions/ports) | 7,130 | Attribution + license notice + **ShareAlike**: adaptations (crops, edits, derivative datasets/models where the license applies) must be shared under the same or a compatible license |
| CC BY (all versions) | 2,141 | Attribution + license notice; indicate changes |
| Public domain | 697 | No attribution legally required; provenance credit preserved in the registry — keep it when redistributing |
| CC0 | 487 | No attribution legally required; provenance credit preserved — keep it when redistributing |

Attribution text per record is in `attribution_text` (present for all
10,457 records). Do not strip per-record attribution or license notices when
redistributing, mirroring (Kaggle/ModelScope/Zenodo/GitHub), or training.

## 4. Record status lifecycle

- `APPROVED` — human-verified rights + quality by the creator
  (`rights_status=approved`, `human_verified=True`, verifier + date recorded).
  Currently **20 records** (MACCI-000001–MACCI-000020, verified 2026-12-29).
- `REVIEW_REQUIRED` — rights-screened at download (allowlist license recorded
  from source metadata) but **not yet human-verified** record by record.
  Currently **10,435 records**, all of them present in the public HF release.
  These must never be described as "verified", "human-verified" or
  "fully rights-cleared" until verification actually happens.
- `EXCLUDED` — withheld from public release by creator decision, retained
  internally only. Currently **2 records**: MACCI-000973 (possible child
  subject), MACCI-000980 (protest/political content). Verified absent from
  `hf_release`. Never publish, mirror or train on excluded records.

Status changes require an explicit creator decision recorded with date;
no record is auto-approved by a script, crawl, or audit.

## 5. Public wording rules

- Say "rights-screened before download; per-record licenses; human
  verification ongoing" — not "verified provenance" for the whole set.
- Always publish the license/source/category tables regenerated from the
  packaged metadata (the current HF README tables are stale — see
  `RIGHTS_VERIFICATION_REPORT.md` §4).
- No partnership, endorsement, official recognition or model-integration
  claim. No claim that all records are human-verified.
- Children as main subjects and flagged sensitive content stay excluded;
  a public takedown/report route to the creator stays in the card.

## 6. Mirrors and derivatives

Every mirror (HF, Kaggle, ModelScope, Zenodo, GitHub, landing page) must
carry the same per-record license registry and the same status wording, and
must exclude EXCLUDED records. A mirror that cannot carry per-record terms
must be labelled "other / mixed per-record licenses" with a link to the
registry — never relabelled CC0/CC BY. LoRA/model releases trained on
BY-SA material need a documented ShareAlike assessment before publishing.

## 7. Takedown and correction

If a rights holder disputes a record: mark it EXCLUDED immediately, remove it
from the next release of every mirror, keep the registry row with the reason
(tombstone), and record the decision date. Corrections to license/creator
fields are made in `assets.csv` first, then regenerated into every
sub-registry and mirror in the same change.
