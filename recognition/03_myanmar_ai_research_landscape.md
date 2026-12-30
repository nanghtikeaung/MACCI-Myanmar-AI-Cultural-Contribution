# Myanmar AI Research Landscape — Burmese NLP / ASR / TTS, Datasets, Communities, and the Cultural-Dataset Gap MACCI Fills

**Prepared for:** MACCI — Myanmar AI Cultural Contribution Initiative  
**Founder / Creator / Attribution (all MACCI datasets, docs, models, citations):** Nang Htike Aung — ORCID 0009-0006-4711-4533  
**Date:** 2026-12-30 (Asia/Yangon)  
**Method:** Browser search prioritising primary sources (Hugging Face dataset cards, arXiv/ACL Anthology, project sites, Mozilla). Sizes/licences are as stated on those cards/papers on retrieval date; self-reported claims are labelled. **UNVERIFIED** = not evidenced in this pass; do not cite externally without re-checking. No organisation below is claimed as a MACCI partner.

> **Attribution rule for MACCI:** Cite MACCI as: *Nang Htike Aung (ORCID 0009-0006-4711-4533), founder/creator, MACCI — Myanmar AI Cultural Contribution Initiative.* Apply in datasets, documentation, models, and citations.

## Executive summary — verified facts

1. **Burmese is still low-resource in open speech, despite recent large ASR dumps.** Mozilla Common Voice lists Burmese as “In Progress”: 30% localised, 1,502 / 2,000 sentences [1]; independent tracking of Common Voice statistics (Dec 2026) reports **no validated Burmese hours** in Common Voice [2][3]. Separately, Mozilla Data Collective hosts a 41-hour, 2-speaker Burmese TTS collection (7.17 GB, MDC licence restrictions incl. no voice cloning/biometrics) [4].
2. **The classic open Burmese speech corpora are small:** OpenSLR-80 (Google Burmese Speech Corpus, CC BY-SA 4.0) [5] with 3.70h train / 0.42h test in a 2025 ASR paper's table, and FLEURS Burmese 15.95h / 1.64h [6]. That paper states only two open-source Burmese speech corpora in its framing: OpenSLR80 and FLEURS [6] — a statement now overtaken by 2026 HF releases below, which need quality/licence scrutiny.
3. **2026 independent HF releases claim thousands of Burmese ASR hours** — freococo VOA 8,052.63h [7], NUG/FOEIM 361.36h CC0 [8], general 366.79h [9] — but cards themselves warn transcripts are automated/not manually proofread [7][8][9]. Scale ≠ gold quality.
4. **Text NLP has a real university lineage:** UCSY NLP Lab (University of Computer Studies, Yangon) UCSY corpus ~200K–238K Myanmar-English pairs [10][11], ALT 20K sentences/treebank [11][12], MyCorpus → MyanmarBERT/MyanBERTa (5.9M sentences, ~136M words) [13][14].
5. **New open foundations appeared 2025–2026:** DatarrX (founded 12 Dec 2025 per its ecosystem reporting; CC BY 4.0 data / Apache 2.0 code; Dhalay cultural archive 78+ bilingual page-cited articles) [15][16][17] and Burmese.AI / Expa.AI (Apache 2.0, Llama-2-7B fine-tuned on 52K Burmese instructions, handwritten digits 60K/27.5K) [18][19].
6. **Cultural image data for Myanmar is the thinnest layer:** SEA-VL's Myanmar crowdsourcing subset is 493 rows [20], versus SEA-VL 1.28M images region-wide [21]. No verified, large, rights-cleared Myanmar traditional clothing/architecture/craft image dataset was found in this search other than MACCI's own work (founder attribution above) — **absence in search, not proof none exists.**

## Assumptions / interpretation (separate from verified facts)

- **Assumption A:** MACCI's defensible niche is *rights-cleared, provenance-rich cultural images + metadata* (clothing, architecture, crafts, festivals, food, manuscripts), complementing DatarrX/Dhalay text/citation work and Burmese.AI language models, rather than competing on raw ASR hours.
- **Assumption B:** Collaboration is plausible with DatarrX, Burmese.AI/Expa.AI, SEACrowd and UCSY-linked researchers because they publish openly — willingness is **UNVERIFIED** until contacted.
- **Assumption C:** Large 2026 ASR dumps will help Burmese ASR if filtered, but automated transcripts + mixed-source licensing (e.g. TikTok-derived celebrity voices, fair-use/research-only [22]) make them unsuitable as MACCI cultural ground truth without audit.

## 1. Burmese NLP — corpora, models, benchmarks

| Resource | Org / authors (verified) | Size (verified) | Licence | Links / notes |
|---|---|---|---|---|
| UCSY corpus (Myanmar-English parallel) | NLP Lab, University of Computer Studies, Yangon; Yi Mon Shwe Sin & Khin Mar Soe [10] | ~200K pairs in 2019 paper (208,638 total in table) [10]; 238,014 train pairs in WAT-2021 preprocessing [11] — figures differ by version | UNVERIFIED | Domains: local news, textbooks [10] |
| ALT corpus / Burmese treebank | Asian Language Treebank project [12] | 20,000 sentences, phrase-structure annotation, news [12]; ~20K MT pairs [11] | CC BY-NC-SA 4.0 [12] | First large-scale open-access Burmese treebank per card [12] |
| myPOS | Ye Kyaw Thu (GitHub) via SEACrowd [23] | 43,196 sentences (extended from 11,000) [23] | CC BY-NC-SA 4.0 [23] | Wikipedia + ASEAN MT NECTEC + Myanmar-Chinese/Korean parallel additions [23] |
| mySentence | Ye Kyaw Thu via SEACrowd [24] | ~55K sentence-segmentation corpus [24] | CC BY-NC-SA 4.0 [24] | Formal Burmese sentence segmentation [24] |
| Burmese romanisation names | UCSY name DB via SEACrowd [25] | 2,335 names with grapheme alignment [25] | CC BY-NC-SA 4.0 [25] | Students/faculty/public figures/minorities [25] |
| MyCorpus → MyanmarBERT | Win & Pa Pa (2021), summarised in myXNLI paper [14] | Large monolingual corpus; exact size UNVERIFIED here | UNVERIFIED | POS/NER fine-tuning vs mBERT [14] |
| MyanBERTa | Hlaing & Pa Pa (2022); UCSYNLP [13][14] | 5,992,299 sentences, ~136M words, MyCorpus + web [13] | UNVERIFIED | RoBERTa-style, word-segmented + byte-level BPE, vocab 30,522 [13] |
| Myanmar XNLI (myXNLI) | Macquarie University authors incl. Mark Dras [14] | Community crowdsourced XNLI extension; size UNVERIFIED in retrieved text | Available to community per paper [14]; exact licence UNVERIFIED | Low-resource NLI approaches [14] |
| GKLMIP sentiment | GKLMIP via SEACrowd [26] | E-commerce comments, 1–5 labels; size UNVERIFIED | UNVERIFIED in retrieved text | github.com/GKLMIP/Pretrained-Models-For-Myanmar named on card [26] |
| MSL4Emergency (Myanmar Sign Language) | Ye Kyaw Thu via SEACrowd [27] | Emergency-domain sign videos with transcription + Burmese translation; size UNVERIFIED | CC BY-NC-SA 4.0 [27] | Accessibility/cultural inclusion relevance |
| SEACrowd hub (regional) | SEACrowd community [28] | Multilingual multimodal hub/benchmark suite for SEA languages (paper) [23] | Mixed per dataset | Standardised loaders; Burmese datasets above are SEACrowd-hosted |

**Universities verified in sources:** University of Computer Studies, Yangon (UCSY NLP Lab) [10]; University of Technology, Yatanarpon Cyber City (UTYCC, WAT-2021 MT) [11]; Macquarie University (myXNLI, diaspora collaboration) [14]. Other Myanmar universities' AI activity: **UNVERIFIED in this pass** — do not list without sources.

## 2. Burmese ASR / TTS — speech datasets

| Dataset | Source / creator | Size (verified as stated) | Licence / restrictions | Quality caveat |
|---|---|---|---|---|
| Common Voice Burmese (Mozilla) | Mozilla [1] | In Progress: 30% localised, 1,502/2,000 sentences [1]; 0 validated hours in Dec 2026 stats tracking [2][3] | Common Voice terms; distribution via Mozilla Data Collective since Oct 2025 per HF card summary [3] | Not launched for Speak/Listen at retrieval [1] |
| Burmese Speech Collection (Mozilla Data Collective) | MDC [4] | 41h, 2 speakers (M29/F31), 7.17 GB, WAV 44.1kHz [4] | MDC Data Licence 1.0; no identity determination, voice cloning, biometrics, surveillance [4] | High-quality read speech for TTS [4]; only 2 voices |
| OpenSLR-80 Burmese Speech Corpus | Google; Oo et al. LREC 2020 [5] | 3.70h train / 0.42h test in 2025 paper table [6]; female recordings released at paper time [5] | CC BY-SA 4.0 [5] | Crowdsourced multispeaker + FST text normalisation/G2P for TTS [5] |
| FLEURS Burmese | Google FLEURS [6] | 15.95h train / 1.64h test [6] | CC BY 4.0 in directory listing [29] — verify on FLEURS card | Audiobook-style reading |
| freococo VOA Myanmar Voices | freococo (HF), from VOA Burmese [7] | 1,453,073 clips, 8,052.63h, 16kHz FLAC [7] | Public domain claim under US 17 USC §105; card warns agency clips/music may need verification [7] | Automated transcripts; verify before commercial reuse [7] |
| freococo NUG Myanmar ASR v2 | freococo, from NUG/FOEIM Academy broadcasts [8] | 517,623 segments, 361.36h [8] | CC0 1.0 [8] | Transcripts not manually proofread end-to-end [8] |
| freococo General Myanmar ASR Voices | freococo, multi-source [9] | 272,909 clips, 366.79h [9] | UNVERIFIED in retrieved text | Automated transcripts, no speaker/dialect labels [9] |
| freococo Myanmar Celebrity Voices v2 | freococo, from Myanmar Celebrity TV TikTok [22] | 69,781 segments, 45.58h [22] | Fair Use / Research-Only, non-commercial [22] | Auto-captions + automated transcripts [22]; rights risk for MACCI use |
| DatarrX synthetic speech corpus | DatarrX (referenced in HF forum experiment) [30] | 200 synthetic samples streamed in that experiment; full size UNVERIFIED [30] | UNVERIFIED | Synthetic — label clearly, never mix as human cultural voice |
| zero-vc-lite (Burmese 6-speaker) | amkyawdev (HF) [31] | 2,773 utterances, 3.25h, 6 speakers [31] | Mixed; CC-only configs exclude MIG speakers with unstated licence [31] | Pitch-shifted persona variants [31]; consent/licence audit needed |

**TTS note:** Verified TTS foundations are OpenSLR-80 + FST/G2P grammars [5] and the 41h MDC 2-speaker collection [4]. A large, consented, multi-speaker Burmese TTS corpus with clear commercial rights was **not verified** in this search.

## 3. Organisations and open-source communities

### DatarrX / Dhalay (ဓလေ့)
- **Verified (project/ecosystem sources):** DatarrX describes itself as non-profit/open-source for Myanmar and ethnic-language NLP, datasets text/audio/OCR, shared CC BY 4.0 / Apache 2.0, 5-year goal 50+ datasets [17]. Ecosystem reporting: founded 12 Dec 2025, founders Khant Sint Heinn (Founder & AI Research Lead) and Ah Maung Oo (Co-Founder & Applied AI Lead) [16]; Ah Maung Oo's site confirms co-founder role, HF CC BY 4.0 datasets, GitHub Apache 2.0 scripts, MyanmarXiv + Dhalay [32].
- **Dhalay:** Early access Nov 2026, 78+ Burmese-English bilingual articles, page-level bibliographic citations, element-by-element entries (garments/customs), planned AI retrieval; site dhalay.datarrx.org named in article [15].
- **MyanmarXiv:** Index of 343+ Burmese-script research papers per ecosystem article [33] — self-reported count.
- **Licensing:** CC BY 4.0 data / Apache 2.0 code [16][17].
- **MACCI opportunity (interpretation):** Strongest natural complement — Dhalay text/citations + MACCI images/metadata; cross-link with founder attribution both ways. Contact/willingness UNVERIFIED.

### Burmese.AI / Expa.AI
- **Verified (own sites):** Burmese.AI: open-source Burmese-first models/datasets/tools, Apache 2.0, started 2016 in Yangon (self-reported history) [18]; Base Burmese LLM Llama-2-7B fine-tuned on 52K Burmese instructions, GGUF local deployment [18][19]; Burmese Handwritten Digits 60K train / 27.5K test [18]; BHDD paper arXiv:2603.21966 named by Expa.AI [19].
- **Expa.AI:** Myanmar-founded, Base Technology Co., Ltd. founded Yangon 2016, first commercial Burmese language-understanding system 2016 (self-reported) [19]; next: Burmese foundation model, Khmer/Lao support [19].
- **Caveat:** Independent review notes limited public benchmarks/API details on main site [34] — treat performance claims as UNVERIFIED until evaluated.
- **MACCI opportunity:** Burmese captioning/VQA fine-tuning partner candidate; Apache 2.0 alignment. Willingness UNVERIFIED.

### SEACrowd (regional community)
- **Verified:** SEACrowd hosts Burmese datasets (ALT treebank, myPOS, mySentence, romanise, sentiment, MSL) [12][23][24] and SEA-VL cultural images 1.28M region-wide [21][28]; Myanmar crowdsourcing subset 493 rows, CC BY-SA 4.0 [20].
- **MACCI opportunity:** Contribute Myanmar cultural subset; gain regional visibility. Founder attribution must travel with contributed records.

### Independent / diaspora researchers (examples verified)
- **freococo** — large Burmese ASR HF releases above [7][8][9]; identity/affiliation UNVERIFIED.
- **Ye Kyaw Thu** — myPOS/mySentence/MSL4Emergency via SEACrowd [23][24][27].
- **ThuraAung1601** — SEA-VL Myanmar subset filter (493 rows) [20].
- **deluluscientist MMDatasetsDirectories** — catalogue listing Burmese datasets incl. SLR80/FLEURS/BloomSpeech/MIG with licences as listed [29]; catalogue accuracy UNVERIFIED per entry.

## 4. The cultural-dataset gap MACCI fills

**Verified gap evidence:**
- SEA-VL Myanmar crowdsourced cultural images: **493 rows** [20] vs 1.28M SEA images [21].
- Common Voice Burmese: **0 validated hours**, not yet launched [1][2].
- Open Burmese speech classics are hours-scale (OpenSLR-80 ~4.1h total in paper table; FLEURS ~17.6h) [6]; large 2026 dumps are automated-transcript and mixed-rights [7][22].
- Dhalay cultural archive is text-first, 78+ articles at early access [15] — image/metadata depth is the open layer.
- No verified large rights-cleared Myanmar traditional clothing/architecture/craft/festival image dataset found in this search (search absence, labelled as such).

**MACCI positioning (founder attribution in everything):**
- MACCI — Myanmar AI Cultural Contribution Initiative, founder/creator **Nang Htike Aung (ORCID 0009-0006-4711-4533)** — provides the missing *visual cultural layer*: legally reusable Myanmar cultural images with per-record rights/status, provenance, and attribution, complementing DatarrX/Dhalay (text/citations), Burmese.AI (language models), SEACrowd (regional hub), and UCSY lineage (NLP corpora).
- Differentiation to state plainly: per-record licence (never blanket CC0 over mixed sources), human review status, garment/architecture/craft taxonomy, Burmese + English captions, DOI/citation with founder ORCID.
- Risks to manage: artisan/community consent for traditional knowledge, ethnic-group representation beyond Bamar majority, face/identity privacy, synthetic-image contamination (SEA-VL found synthetic images unreliable for SEA cultural nuance [21]).

## 5. Recommended next steps (interpretation)

1. Publish a MACCI datasheet + citation file with founder attribution/ORCID on every release (HF, GitHub, Kaggle, Zenodo).
2. Contribute a Myanmar cultural subset to SEACrowd/SEA-VL Phase 2 with CC BY-SA-compatible component clearly separated from other-licence records.
3. Propose Dhalay cross-links (MACCI image ↔ Dhalay page-cited article) and Burmese.AI captioning evaluation — as proposals, not claimed partnerships.
4. Build a MyanmarCulture benchmark modelled on MyCulture/DRISHTIKON/TaiwanVQA (see global report) with held-out split.
5. Audit any freococo/ASR reuse for licence + transcript quality before MACCI voice work; prefer consented Common Voice/MDC-style collection for TTS.

## Sources

[1] Mozilla Common Voice languages (Burmese In Progress). https://commonvoice.mozilla.org/languages
[2] Norynta Burmese Common Voice stats (secondary tracking). https://www.norynta.com/data/languages/my/
[3] Common Voice statistics summary Dec 2026 (secondary). https://mgifford.github.io/oln/records/language-data-clear-global-common-voice/
[4] Mozilla Data Collective Burmese Speech Collection. https://mozilladatacollective.com/datasets/cmrp30fdp0120o007a69s3nfc
[5] Burmese Speech Corpus LREC 2020 (OpenSLR-80, CC BY-SA 4.0). https://www.researchgate.net/publication/341568757_Burmese_Speech_Corpus_Finite-State_Text_Normalization_and_Pronunciation_Grammars_with_an_Application_to_Text-to-Speech
[6] ASR Error Correction in Low-Resource Burmese, arXiv. https://arxiv.org/html/2511.21088
[7] freococo VOA Myanmar Voices, HF. https://huggingface.co/datasets/freococo/8000hours_voa_myanmar_voices
[8] freococo NUG Myanmar ASR v2, HF. https://huggingface.co/datasets/freococo/nug_myanmar_asr_v2
[9] freococo General Myanmar ASR Voices, HF. https://huggingface.co/datasets/freococo/general_myanmar_asr_voices
[10] Yi Mon Shwe Sin & Khin Mar Soe 2019, UCSY corpus. https://zenodo.org/record/2667874/files/1.pdf
[11] UTYCC WAT-2021 English-Myanmar MT. https://aclanthology.org/2021.wat-1.7.pdf
[12] SEACrowd ALT Burmese treebank. https://huggingface.icepanda.dpdns.org/datasets/SEACrowd/alt_burmese_treebank
[13] MyanBERTa model summary. https://www.promptlayer.com/models/myanberta/
[14] Myanmar XNLI, Language Resources and Evaluation 2025. https://link.springer.com/content/pdf/10.1007/s10579-025-09844-1.pdf
[15] Dhalay launch article, Data Lam Hnyin. https://datalamhnyin.site/post/dhalay-datarrx-open-source-myanmar-cultural-repository/
[16] DatarrX founders/philosophy, Data Lam Hnyin. https://datalamhnyin.site/post/defining-the-unknown-datarrx-founders-design-philosophy/
[17] DatarrX official site. https://datarrx.org/
[18] Burmese.AI official site. https://www.burmese.ai/
[19] Expa.AI company page. https://expa.ai/company
[20] SEA-VL Myanmar subset, HF. https://huggingface.co/datasets/ThuraAung1601/sea-vl_crowdsourcing-myanmar
[21] SEA-VL, arXiv:2503.07920. https://arxiv.org/abs/2503.07920
[22] freococo Myanmar Celebrity Voices v2, HF. https://huggingface.co/datasets/freococo/myanmar_cele_voices_v2
[23] SEACrowd myPOS. https://huggingface.co/datasets/SEACrowd/mypos
[24] SEACrowd mySentence. https://huggingface.co/datasets/SEACrowd/mysentence
[25] SEACrowd burmese_romanize. https://huggingface.co/datasets/SEACrowd/burmese_romanize
[26] SEACrowd GKLMIP sentiment. https://huggingface.co/datasets/SEACrowd/gklmip_sentiment
[27] SEACrowd MSL4Emergency. https://huggingface.co/datasets/SEACrowd/msl4emergency
[28] SEACrowd SEA-VL Phase 1. https://seacrowd.org/projects/2025-seavl-phase-1.html
[29] MMDatasetsDirectories catalogue, HF. https://huggingface.co/datasets/deluluscientist/MMDatasetsDirectories
[30] HF forum Burmese voice-cloning experiment referencing DatarrX synthetic corpus. https://discuss.huggingface.co/t/i-tested-6-second-burmese-voice-cloning-against-speaker-id-and-zero-shot-deepfake-detectors-here-is-where-they-broke/193746
[31] zero-vc-lite Burmese dataset, HF. https://huggingface.co/datasets/amkyawdev/zero-vc-lite
[32] Ah Maung Oo site (DatarrX co-founder). https://ahmaungoo.vercel.app/
[33] Contributing to DatarrX / MyanmarXiv + Dhalay, Data Lam Hnyin. https://datalamhnyin.site/post/how-to-contribute-to-datarrx-build-ai-portfolio-myanmar/
[34] Burmese.AI independent listing/review (secondary). https://tg4g.com/en/listing/burmese-ai

**Source count (this file): 34 numbered sources.**

*Attribution: MACCI — Myanmar AI Cultural Contribution Initiative, founder/creator Nang Htike Aung, ORCID 0009-0006-4711-4533. Cite this attribution in datasets, docs, models and citations.*
