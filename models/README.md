# MACCI Models

Creator: **Nang Htike Aung** (ORCID https://orcid.org/0009-0006-4711-4533).
Dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
(DOI [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)).

**No model weights are published in this repository or claimed as released.**
This folder documents the LoRA training packages and research status; weights
will only be published after evaluation and a licence decision (the clothing
training set is majority CC BY-SA, so ShareAlike obligations for derivative
weights must be decided first).

| Document | Contents |
|---|---|
| [`lora_packages.md`](lora_packages.md) | Prepared LoRA training packages (clothing 237 images, architecture 400), trigger tokens, licence mix, base-model options and training config |
| [`../research/lora/`](../research/lora/) | Existing Myanmar LoRA registry, licence audit, benchmark prompts and comparison reports |
| [`../research/lora_studio2/`](../research/lora_studio2/) | LoRA Studio 2.0: forensic audit, experiment matrix, training/evaluation code and configs, release model-card template |
| [`../lora/`](../lora/) | LoRA training notebook (Colab) |

Status notes are kept honest in the research reports: training runs, sample
quality verdicts and any future release will be recorded there and in the
master registry before anything is described as published.
