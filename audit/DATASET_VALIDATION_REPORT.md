# MACCI Dataset Validation Report — Part A (HF loading / viewer fix)

- Dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- Date: 2026-12-30 (Asia/Yangon)
- Scope: fix `ValueError: Invalid string class label lora`, make `datasets`
  loading and the HF dataset viewer work, without deleting LoRA content.
- Result: **FIXED and published.** Viewer parquet conversion complete:
  10,455 rows × 57 columns.

## Backup (taken before any change)

`~/workspace/MACCI/audit/backup/`

- `repo_info_20261230T090340Z.json` — repo API response incl. cardData
  (pre-fix sha `434b9c6299ac65a4845cf9b760391c24411f467e`, 10,472 files)
- `tree_main_20261230T090340Z.json` — full recursive file tree
- `files_20261230T090413Z/` — README.md, .gitattributes, CITATION.cff,
  all `metadata/*` (metadata.jsonl, assets.csv, annotation/license/source
  registries, registry_items.csv), `benchmark/*`, `glossary/*`,
  with `MANIFEST.json` (bytes + SHA-256 per file)

## Exact cause of "Invalid string class label lora"

The README YAML had **no `configs:`**, so `datasets` inferred the data files.
Inference picked **only** `lora/macci_lora_training_package.zip` (142 MB) as
the train split — verified with `load_dataset_builder(...)`:

```
data_files: {'train': ['hf://datasets/nanghtikeaung/myanmar-ai-cultural-dataset@434b9c…/lora/macci_lora_training_package.zip']}
features: {'image': Image, 'label': ClassLabel(names=['architecture', 'clothing'])}
```

Label names came from folders inside the zip; the first streamed example got
label `lora` (the archive's parent folder), which is not in
`['architecture', 'clothing']`, so streaming raised
`ValueError: Invalid string class label lora` on the first example.
All 10,455 images under `data/` were ignored, and parquet conversion was
empty (`GET /api/datasets/{repo}/parquet` → `{}`), so the viewer was broken.

Reproduced locally with `datasets` 5.2.0 + Pillow before fixing.

## Secondary schema bugs found

1. `metadata/metadata.jsonl`: last 457 rows (of 10,455) stored
   `attribution_required`, `human_verified`, `excluded_from_public_release`
   as strings `"True"/"False"` instead of JSON booleans. Loading it as JSON
   failed: `ArrowInvalid: Failed to parse value: "False"`.
2. A file literally named `metadata.jsonl` is treated by `datasets` as
   imagefolder metadata and must contain a `file_name` column — pointing a
   config at `metadata/metadata.jsonl` fails for that reason.
3. `datasets` infers **one builder module per repo**, from the first
   config's data files (`infer_module_for_data_files` in `datasets/load.py`).
   Mixed imagefolder + csv/json configs are forced through imagefolder and
   stream 0 rows (verified with benchmark/glossary csv configs). So
   benchmark/glossary/registries cannot be separate configs alongside an
   image config; they stay plain files, loadable directly (examples in README).

## Fix published (3 commits, LoRA zip untouched)

1. `286b36db5dc5a6ff08a0144fe5e44a7aceac4f12` — README configs (first attempt,
   superseded by commit 3) + `metadata/metadata.jsonl` boolean normalization
   (457 rows, 1,371 values; only those 457 lines differ).
   New SHA-256 `34327c86b9a26196b91da2c72db552771667e6a4efe471e568fbe489152afdc6`
   (was `f7376eb6be2a7f329ff2be420470642837ff6e49d36a26d398c143f7a4ad9b7d`).
2. `d1cd0c8f3ce2a2c609b9984b76dad671b3f5e2da` — `.gitattributes`: track
   `data/metadata.jsonl` with Git LFS.
3. `aa7c37d4f99e4eda2d3b6a6655670efbd7eeef20` — final README + new
   `data/metadata.jsonl` (33,631,976 bytes, SHA-256
   `0f516a9b6f2e878f0fe5a82a3b29ddc34aeaa6323a4ebd6385837bdc69e6a23e`):
   generated from `metadata/metadata.jsonl` plus a `file_name` column
   (`<category>/<record-number>.jpg`; all 10,455 verified present in the
   repo tree, unique). README now declares a single config:

   ```yaml
   configs:
   - config_name: default
     data_files:
     - split: train
       path:
       - data/metadata.jsonl
       - data/**/*.jpg
   ```

   README body gained a Loading section (default config + direct
   csv/json loading examples for benchmark/glossary/records) and lists
   `benchmark/`, `glossary/`, `lora/…zip` as supplementary files.
   No counts, licensing or attribution wording changed.

Local copies synced so a re-upload cannot revert the fix:
`~/workspace/MACCI/hf_release/README.md`,
`~/workspace/MACCI/hf_release/metadata/metadata.jsonl`,
`~/workspace/MACCI/hf_release/data/metadata.jsonl` (new).

## Verification (after final commit, datasets 5.2.0)

- `get_dataset_config_names` → `['default']`
- `load_dataset(repo, streaming=True)` → 56 features
  (`image` + 55 record fields); first examples:
  MACCI-000001 traditional_clothing (1600×1200) CC BY-SA 3.0,
  MACCI-000002, MACCI-000003 — image, captions, license all present.
- Direct loads from README examples:
  benchmark csv 100 rows × 11 cols; glossary csv 670 × 7;
  `metadata/metadata.jsonl` as json 10,455 × 55 (booleans now `Value('bool')`).
- Viewer/parquet: `GET /api/datasets/{repo}/parquet` →
  `{'default': {'train': ['…/parquet/default/train/0.parquet']}}`;
  convert-branch parquet footer: **10,455 rows, 57 columns**
  (image bytes/path + 55 fields). Viewer works.
- Repo now 10,473 files (was 10,472; +`data/metadata.jsonl`).
  `lora/macci_lora_training_package.zip` unchanged.

## Notes / caveats for other audit parts

- `data/metadata.jsonl` is a generated copy of `metadata/metadata.jsonl`
  (+`file_name`). **Regenerate it whenever metadata changes**, or the viewer
  and default config will serve stale records. Generator logic is in
  `~/workspace/MACCI/audit/work/` (fixed/ holds the published files).
- `media_path` in records says `images/<category>/<file>` but actual repo
  path is `data/<category>/<file>` — left unchanged (other parts' scope);
  `file_name` was derived from its last two segments.
- Record `category` counts (incl. traditional_clothing 9,
  historical_clothing 9, clothing 480, historical 450, culture 1101) differ
  from folder counts (clothing 501, historical 451, culture 1097) — the
  folder is the media grouping, `category` is the record's own field.
  Not changed here.
- Kaggle/ModelScope/Zenodo mirrors still carry the old
  `metadata/metadata.jsonl` (string booleans) and old README; syncing them
  is outside Part A.
