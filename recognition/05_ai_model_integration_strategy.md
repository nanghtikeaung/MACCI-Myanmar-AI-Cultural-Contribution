# 05 — AI Model Integration Strategy

**Founder / Creator:** Nang Htike Aung · ORCID [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533) · **Initiative:** Myanmar AI Cultural Contribution Initiative (MACCI) · Prepared 2026-12-30. No partnership, endorsement, award or affiliation is claimed beyond the verified facts stated. Nothing in this pack was sent to any organisation.

> **Attribution requirement (applies to every MACCI output):** Founder/creator **Nang Htike Aung** (ORCID 0009-0006-4711-4533) must be credited in all datasets, subsets, documentation, models/LoRAs, benchmark, glossary, papers, model/dataset cards and derivative works that use MACCI. Standard citation: Nang Htike Aung (2026). *Myanmar AI Cultural Contribution Initiative (MACCI) Dataset*. DOI: 10.5281/zenodo.25788222. This credits dataset creation, curation, annotation and documentation — it does **not** claim exclusive ownership of third-party images or of Myanmar cultural heritage; per-record third-party licences (PD/CC0/CC BY/CC BY-SA) and original-creator credits still apply. See `CITATION_POLICY.md`.


## Distinctions (use exact terms in every proposal; never overclaim)
| Route | What it means | MACCI fit |
|---|---|---|
|Pretraining|Training a base model from scratch on large corpora|MACCI is far too small alone; value = curated cultural slice within a lab's mixture, with per-record licence filtering|
|Continued pretraining / domain-adaptive|Further training a base model on domain data|Plausible for labs; needs licence-filtered subset (e.g. PD/CC0/CC BY only if ShareAlike is unacceptable to them)|
|Fine-tuning (SFT)|Supervised training on instruction/caption pairs|Strong fit: bilingual captions, glossary Q&A, VLM cultural grounding|
|LoRA / adapters|Small trainable adapter on frozen base|Strongest immediate fit; MACCI's own clothing/architecture LoRAs prove the route; cheap for labs/community to adopt|
|RAG / retrieval|Retrieve MACCI records/glossary at inference|Fit for VLM/LLM assistants and prompt-grounding; no training rights issue beyond licence terms|
|Benchmark / evaluation|Measure cultural fidelity, no training|Immediate fit for every lab; 100 prompts v1, scored by Myanmar reviewers|
|Prompt / glossary resources|Terminology + example prompts|Immediate, zero-risk adoption|

## By modality
- **Text/LLM:** glossary (670), bilingual captions, oral-tradition sentences → SFT/RAG/eval for Burmese cultural knowledge; correct transliteration (longyi ≠ sarong).
- **Image:** clothing/thanaka/acheik/architecture subsets → LoRA first, fine-tune second; licence-filtered packs (PD+CC0+CC BY "permissive pack" vs full incl. CC BY-SA with ShareAlike noted).
- **Video:** Thingyan/performing-arts stills now; consented motion clips later → temporal LoRA/fine-tune; Wan/Hunyuan/Runway/Pika/Luma/ByteDance/MiniMax channel.
- **VLM:** image–caption pairs + benchmark as VQA-style cultural recognition test; failure taxonomy (sari substitution, invented acheik, thanaka-as-makeup).
- **Speech:** consented sentence bank (534 text rows) → Common Voice Burmese activation + TTS/ASR cultural vocabulary; do not duplicate bulk broadcast ASR (see docs/09).

## Per-model channels (proposals already sent; status in 07_*)
Wan/Qwen (Alibaba), Hunyuan (Tencent), Stability, Black Forest Labs, ComfyUI (community LoRA/workflow route), Google (Gemma discussion), Meta (Llama cookbook), Microsoft (Phi), Runway, Pika, Luma, ByteDance, MiniMax, Ai2, LAION, EleutherAI, Hugging Face, Mozilla. Ask ladder per lab: (1) cite/acknowledge dataset, (2) run benchmark, (3) adopt glossary/RAG, (4) LoRA/fine-tune pilot, (5) collaboration/co-authorship. Each step only claimed when confirmed in writing. Offer licence-filtered packs and a one-page integration sheet per modality; founder credit Nang Htike Aung + DOI in every sheet (CITATION_POLICY.md).
## Risks/honesty
CC BY-SA share-alike may deter commercial pretraining — offer filtered packs, never mislabel. `review_required` status disclosed. No claim that any lab has integrated MACCI.
