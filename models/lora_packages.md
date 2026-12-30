# MACCI LoRA Training Packages

Creator: Nang Htike Aung, Independent AI Researcher & Dataset Creator
Dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
DOI: 10.5281/zenodo.25744373 (https://doi.org/10.5281/zenodo.25744373)
ORCID: https://orcid.org/0009-0006-4711-4533 · GitHub: https://github.com/nanghtikeaung/MACCI-Myanmar-AI-Cultural-Contribution

Prepared 2026-12-29 from the MACCI dataset (rights-screened: Public domain/CC0/CC BY/CC BY-SA only). No training has been run yet; this VM has no GPU.

## Packages
- `clothing/` — 237 images + caption .txt, trigger token `macci_myanmar_clothing`. Traditional clothing, historical clothing, and people in traditional dress (longyi, htamein, acheik, thanaka, gaung baung) where source metadata supports the description. No ethnicity/religion inferred.
- `architecture/` — 400 images + caption .txt, trigger token `macci_myanmar_architecture`. Myanmar architecture (Bagan, Mandalay, teak, monasteries, pagodas prioritised).
- Images resized to max 1024px, JPEG. `clothing_manifest.csv` / `architecture_manifest.csv` list record ID, license, source URL and creator for every training image.

License mix — clothing: CC BY-SA 4.0 (106), Public domain (36), CC BY-SA 3.0 (31), CC BY 2.0 (21), CC BY-SA 2.0 (19), CC BY 4.0 (15), CC0 (9). Architecture: CC BY 2.0 (136), CC BY 4.0 (107), Public domain (76), CC BY 3.0 (41), CC0 (39), CC BY 2.5 (1) — no ShareAlike in the architecture set.

**Licensing caution:** CC BY-SA training images may impose ShareAlike obligations on derivative works; whether LoRA weights are a derivative is legally unsettled. Safer route for a permissively licensed clothing LoRA: train a second version on the PD/CC0/CC BY subset only (81 clothing images — small; grow via community contributions), or release the full-set LoRA under CC BY-SA with attribution to all creators in the manifest. Architecture LoRA can be released CC BY with attribution. Get legal advice before commercial licensing. Base-model licenses also apply (below).

## Base model options
- **SDXL 1.0** (OpenRAIL++-M): easiest kohya support, 1024px native, commercial use allowed with restrictions. Recommended first run.
- **FLUX.1-dev** (non-commercial license): best quality/text; weights trained on it inherit non-commercial limits. FLUX.1-schnell (Apache 2.0) is the commercial-safe FLUX option, lower quality.
- **Wan 2.x video LoRA** (later): motion/dance/ceremony clips needed first; image LoRA concepts transfer, training is heavier (video dataset + captions).

## Training config (kohya sd-scripts, SDXL)
- resolution 1024, bucketing on, batch size 2–4 (24GB) / 1 (16GB)
- network_dim (rank) 32, network_alpha 16, conv rank 16 optional
- learning rate 1e-4 (unet), 5e-5 text encoder or freeze TE; cosine schedule, warmup 100
- epochs 10–15 (≈237–400 images → ~2,500–6,000 steps at batch 2), save every 2 epochs, pick by evaluation
- optimizer adamw8bit, mixed precision bf16, gradient checkpointing on
- caption dropout 0.1, shuffle caption, keep trigger token first
- FLUX variant: rank 16–32, lr 1e-4, 1,500–3,000 steps, resolution 1024, bf16

## GPU routes
- Hugging Face ZeroGPU Space (free tier quotas; good for inference demo, limited for full training)
- Google Colab Pro (A100/L4 sessions; kohya notebook)
- Rented GPU (RunPod/Vast.ai A100 40GB or RTX 4090 24GB; SDXL LoRA run ≈ 1–3 hours)
- Local: none available on current VM

## Evaluation (before/after, same seed/settings)
Clothing prompts:
1. "a Myanmar woman wearing macci_myanmar_clothing, acheik htamein, thanaka on cheeks, studio portrait"
2. "a Myanmar man wearing macci_myanmar_clothing, longyi and gaung baung, standing in a market"
3. "folded macci_myanmar_clothing textiles, acheik wave pattern, product photo"
Architecture prompts:
1. "macci_myanmar_architecture, ancient Bagan pagodas at sunrise, mist"
2. "macci_myanmar_architecture, traditional teak monastery interior, carved wood"
3. "macci_myanmar_architecture, Mandalay palace moat and walls, golden hour"
Score: garment correctness (longyi wrap, acheik pattern, thanaka placement), period separation, no stereotyping; publish honest before/after grids.

## Model card draft (for Hugging Face release)
Title: MACCI Myanmar Clothing LoRA / MACCI Myanmar Architecture LoRA
Author: Nang Htike Aung (ORCID 0009-0006-4711-4533)
Trained on the Myanmar AI Cultural Contribution Initiative dataset (HF link + DOI above), curated by the author from rights-screened open sources with per-record licenses and provenance (see manifests). Trigger tokens as above. Limitations: historical/modern dress may blend; captions refined through ongoing curation; not a representation of any ethnic or religious group. License: per licensing caution above, decided at release.

## Free training routes
- Colab Free T4: SDXL LoRA feasible, slower (~2-4h), session limits; notebook is T4-safe (fp16, gradient checkpointing, batch 1, checkpoint every epoch to Drive/output).
- Kaggle free GPU (~30h/week, T4/P100): Create Notebook -> File -> Import Notebook -> upload MACCI_LoRA_Training_Colab.ipynb -> Accelerator GPU T4 -> Run All; download checkpoints from notebook output (/kaggle/working).
- HF ZeroGPU: small free quota, better for inference demo than full training.
- Notebook: MACCI_LoRA_Training_Colab.ipynb (GitHub lora/ folder; Colab link in repo README).
