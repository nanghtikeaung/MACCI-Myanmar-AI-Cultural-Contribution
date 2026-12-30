# MACCI Myanmar LoRA Research Report (2026-12-30)
Founder Nang Htike Aung, ORCID 0009-0006-4711-4533
## Registry
52 models: HF 16, Civitai 16, Tensor.Art 11, GitHub 4, ModelScope 2, SeaArt 2, ModelsLab lead 1. LiblibAI/OpenArt/Replicate 0 relevant.
Classification A16 B11 C20 D5. Note Civitai/Tensor A = platform Sell flags, not SPDX licence; HF A = verified open licence. No SPDX licence on Civitai/Tensor rows.
## Best existing
- Clothing (modern arch): KyawSu/Myanmar-Z-Image-LoRA-v1 (Z-Image, class C licence conflict)
- Clothing (SD1.5, most documented): iambarry Myanmar Traditional Dress/Outfit, BurmeseAi Wedding (only training-data zip)
- Ethnic: KimiKoro Kachin Fashion (Tensor, Illustrious), ThazinSynt Kayin/Tai Shan (Tensor FLUX)
- Burmese text rendering: ccArtermices/zlan-Myanmar (ModelScope, Apache-2.0)
No ethnic clothing LoRA on HF/GitHub/ModelScope/Replicate.
## Weaknesses
SD1.5 era majority, undisclosed training data/provenance, no SPDX licences, sexualized/stereotype framing in some, acheik/longyi construction unbenchmarked, no cultural accuracy scores anywhere.
## MACCI path
Primary FLUX.1-schnell (Apache-2.0), fallback SDXL, watch Z-Image (verify licence). 422 eligible clothing images, recaption 219 generic, benchmark 75 prompts unscored, human review. No weights redistributed, no pickle executed, nobody contacted.
