# MACCI Myanmar Clothing LoRA (README TEMPLATE — NOT RELEASED)

> Replace every `TBD`, delete this banner, and obtain founder approval
> before publishing. Until then this file describes a planned release,
> not an available model. No weights accompany this template.

A LoRA adapter by **Nang Htike Aung** (ORCID 0009-0006-4711-4533),
Myanmar AI Cultural Contribution Initiative (MACCI), trained to help
**TBD base model** generate Myanmar traditional clothing — longyi /
htamein, paso, eingyi, taikpon, acheik patterns, gaung baung, thanaka —
more accurately than the base model alone.

## Usage (TBD — verify against final checkpoint)

```python
from diffusers import FluxPipeline
import torch

pipe = FluxPipeline.from_pretrained("TBD_BASE_MODEL", torch_dtype=torch.float16)
pipe.load_lora_weights("TBD_LORA_REPO_OR_PATH")
image = pipe(
    "a Myanmar woman wearing macci_myanmar_clothing, acheik htamein and "
    "eingyi, thanaka on cheeks, full body, studio photo",
    num_inference_steps=4, guidance_scale=0.0,  # schnell settings; TBD
).images[0]
```

Trigger token: `macci_myanmar_clothing`. Recommended LoRA weight: TBD
(from evaluation, not guesswork). Example prompts + grids: TBD
(only images cleared under `LICENSE.md`).

## Training data

MACCI dataset: https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
(10,455 images / clothing 508 as of 2026-12-30 — verify live counts).
Training subset for this checkpoint: TBD (current local FLUX run: 237
clothing images, per-record licences in the manifest). Full version
record: `dataset_version.json`.

## Evaluation

TBD — link `evaluation_report.md` once a blind, same-seed base-vs-LoRA
run has been human-scored. No performance claim is made before that.

## Limitations

Outputs can blend ethnic/historical dress, substitute neighbouring
cultures' garments, or stereotype. Not a representation of any ethnic
or religious group; not photographs of real people or events. See
`MODEL_CARD.md`.

## Licence

TBD — see `LICENSE.md`. Per-record dataset licences (clothing subset
majority CC BY-SA) and the base-model licence both constrain the
choice; founder decision required.

## Citation

TBD.
