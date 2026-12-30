# Licence Note — MACCI LoRA Release Prep (Module 9)

> **No licence has been chosen and no weights are released by this
> note.** This is a decision checklist for the founder, not legal
> advice. Get qualified advice before publishing if unsure.

## Two licence layers constrain any LoRA release

### 1. Training-data licences are per-record, not one blanket licence

MACCI images come from rights-screened open sources, each record with
its own licence and provenance in the manifests. The mixed-licence set
must not be relabelled as a single CC0/CC BY licence.

Current LoRA training subsets (counted from the manifests, 2026-12-30):

- **Clothing (237 images):** CC BY-SA 4.0 ×106, CC BY-SA 3.0 ×31,
  CC BY-SA 2.0 ×19 (**ShareAlike total 156/237 — majority**),
  Public domain ×36, CC BY 2.0 ×21, CC BY 4.0 ×15, CC0 ×9.
- **Architecture (400 images):** CC BY 2.0 ×136, CC BY 4.0 ×107,
  Public domain ×76, CC BY 3.0 ×41, CC0 ×39, CC BY 2.5 ×1
  (no ShareAlike in this subset).

Consequence to decide: whether a LoRA trained majority-ShareAlike
(clothing) can/should be released, and under what terms (e.g. a
ShareAlike-compatible licence for the adapter, attribution file
listing per-record creators/sources, or retraining on a
non-ShareAlike subset). Do not assert either way in public materials
until decided. Flagged/excluded dataset records stay excluded from
training subsets.

### 2. Base-model licence

- Current FLUX checkpoints were trained against FLUX.1-schnell
  (via the ungated `unsloth/FLUX.1-schnell` mirror; schnell is
  Apache-2.0 — **verify the exact base repo + licence text at release
  time** and record it in `dataset_version.json`). FLUX.1-dev has
  different (non-commercial) terms — do not swap bases without
  re-checking.
- Earlier SDXL run: verify the exact SDXL base + its licence
  (OpenRAIL-family terms have use restrictions) before any SDXL
  adapter release. That LoRA was judged poor and is not a release
  candidate regardless.
- Generated example images: check base-model output terms before
  publishing grids in a model card/README.

## Release licence checklist (founder to complete)

- [ ] Adapter licence chosen and compatible with (1) and (2) above
- [ ] Attribution/NOTICE file generated from the training manifest
      (creator, source URL, licence per record)
- [ ] Base model named exactly, licence linked, changes indicated
- [ ] No claim that the whole dataset is CC0/CC BY or human-verified
      beyond what records support
- [ ] Trademark/name use: MACCI / Nang Htike Aung attribution wording approved
- [ ] Takedown/correction contact stated
- [ ] Founder approval recorded with date in `../FINAL_REPORT.md`

Until every box is checked: **do not publish weights.**
