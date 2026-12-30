# MACCI LoRA Studio 2.0 (Modules 1+3+4)
Founder: Nang Htike Aung, ORCID 0009-0006-4711-4533. Not published; local only.
Run: `python3 prepare_dataset.py` (add `--copy-images` to materialise split
folders with .txt captions). See LORA_FORENSIC_AUDIT.md for findings,
dataset_stats.json/.csv for numbers, subsets/ for A/B/C manifests + splits
(D historical = candidates only, insufficient data), captions/ for the
bilingual caption system, excluded_records.csv for every exclusion + reason.
Old notebook preserved untouched: ~/workspace/MACCI/lora/MACCI_LoRA_Training_Colab.ipynb

## Modules 2+5+6+8 (base models, training framework, specialization, notebooks)
- `BASE_MODEL_RESEARCH.md` (Module 2): SDXL / FLUX.1-dev / FLUX.1-schnell / SD 3.5 / Qwen-Image comparison; primary FLUX.1-schnell (Apache-2.0), fallback SDXL.
- `training_config.yaml`, `inference_config.yaml`, `requirements.txt`, `train_lora.py` (Module 5): configurable Diffusers+PEFT trainer, FLUX+SDXL, `--dry-run` validates without loading a model.
- `EXPERIMENT_MATRIX.md` (Module 5): rank 8/16/32 x lr 2.5e-5/5e-5/1e-4, staged quota-aware execution.
- `MODULE6_SPECIALIZATION.md` (Module 6): no specialization meets the >=100 human-verified threshold (clothing 20/237 verified, architecture 0/400); verify first.
- `MACCI_LoRA_Colab.ipynb`, `MACCI_LoRA_Kaggle.ipynb` (Module 8): guarded notebooks (RUN_TRAINING=False by default).
No training run started, no weights published; clothing licence decision (majority CC BY-SA) pending.
