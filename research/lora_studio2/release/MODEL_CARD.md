# Model Card — MACCI Myanmar Clothing LoRA (TEMPLATE — NOT RELEASED)

> **Status: NOT READY TO PUBLISH (2026-12-30).** Evaluation pending,
> licence decision pending, founder approval pending. Do not upload
> weights from this template. Every `TBD` must be replaced with a
> measured/verified value or the section removed before any release.

- **Author:** Nang Htike Aung (Myanmar AI Cultural Contribution
  Initiative, MACCI) · ORCID 0009-0006-4711-4533
- **Model type:** LoRA adapter for text-to-image generation
- **Base model:** TBD (FLUX.1-schnell via unsloth mirror for the current
  checkpoints; confirm exact base + licence — see `LICENSE.md`)
- **Trigger token:** `macci_myanmar_clothing` (clothing) ·
  `macci_myanmar_architecture` (architecture, if/when trained)
- **Checkpoint:** TBD (path + SHA-256; current local candidates:
  `~/workspace/MACCI/lora/output_flux/checkpoint-epoch1…8`, `final/`)
- **Training data:** MACCI dataset (Hugging Face
  `nanghtikeaung/myanmar-ai-cultural-dataset`; 10,455 images / clothing
  508 as of 2026-12-30 — verify live counts). LoRA training subset used
  for the current checkpoints: 237 clothing images
  (`~/workspace/MACCI/lora/clothing_manifest.csv`). See
  `dataset_version.json`.
- **Training settings (current FLUX checkpoints):** rank 16, alpha 16,
  lr 5e-5, 8 epochs, 512px, 4-bit NF4 transformer. Confirm against the
  training notebook/log before publishing any of these numbers.

## Intended use

Generating Myanmar traditional clothing imagery (longyi/htamein, paso,
eingyi, taikpon, acheik patterns, gaung baung, thanaka) with more
cultural accuracy than the base model alone, for education, cultural
documentation, and creative work.

## Out of scope / misuse

- Presenting generated images as photographs of real people, events, or
  historical records.
- Representing any ethnic or religious group authoritatively; outputs
  are approximations and can blend or stereotype dress.
- Sexualised, mocking, or caricatured depictions of monks, religious
  practice, or ethnic dress.
- Face/identity generation of real persons. No face-reference data is
  in the public dataset or this LoRA's training subset.

## Evaluation

**No scores yet.** Planned: 40-prompt suite
(`../evaluation/eval_prompts.csv`, 8 categories) + 100-prompt MACCI
benchmark (`~/workspace/MACCI/benchmark/`), base vs LoRA at identical
seeds/settings, blind human scoring 0–5 per
`../evaluation/SCORING_RUBRIC.md`. Prior qualitative note only: an
earlier SDXL clothing LoRA was judged not acceptable (Myanmar clothing
not recognisable in samples); the FLUX checkpoints have **no eval grid
yet** (`output_flux/` contained safetensors only when checked
2026-12-30). Results table: TBD after a protocol run — never fill from
impression.

## Limitations & biases

See `../FINAL_REPORT.md`: small training subset vs dataset size,
caption/metadata limits, majority ShareAlike training images (licence
consequence below), base-model priors toward neighbouring cultures'
dress, ethnic-dress coverage uneven, historical/modern blending,
512px training resolution, trigger dependence untested.

## Licence

**Undecided — see `LICENSE.md`.** Dataset images carry per-record
licences (clothing subset majority CC BY-SA); the base model has its
own licence. The LoRA licence must be compatible with both and chosen
by the founder before release. No licence is granted by this template.

## Citation

TBD (dataset DOI is reserved/pending publication; cite the dataset and
this card's final version once released).
