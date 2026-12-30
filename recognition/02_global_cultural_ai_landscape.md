# Global Cultural AI / Digital Heritage / Indigenous AI / Traditional Knowledge Datasets Landscape

**Prepared for:** MACCI — Myanmar AI Cultural Contribution Initiative  
**Founder / Creator / Attribution (all MACCI datasets, docs, models, citations):** Nang Htike Aung — ORCID 0009-0006-4711-4533  
**Date:** 2026-12-30 (Asia/Yangon)  
**Method:** Browser search of official/primary sources first (UNESCO, universities, museums, arXiv/ACL Anthology, Hugging Face dataset cards, project sites), then reputable secondary reporting. Every size/lead/licence claim below is tied to a numbered source. Where evidence was not found in this pass, the field is marked **UNVERIFIED** — do not cite it externally without re-checking. “Active” is only claimed where a dated source shows recent activity; otherwise status is **UNVERIFIED**.

> **Attribution rule for MACCI:** Cite MACCI as: *Nang Htike Aung (ORCID 0009-0006-4711-4533), founder/creator, MACCI — Myanmar AI Cultural Contribution Initiative.* Apply this attribution in datasets, documentation, models, and citations. This is an attribution instruction from the founder, not a claim of partnership with any organisation listed below.

## Executive summary — verified facts

1. **Cultural AI is now a policy field, not only a research niche.** UNESCO’s Culture Sector runs an AI project portfolio (contact clt-ai@unesco.org in the portfolio) covering heritage, museums, illicit trafficking, climate and youth [1], and joined the EU Horizon Europe CULTURAI project (nearly €5M, 11 partners, coordinated by KB National Library) to study responsible AI in cultural/creative sectors [2].
2. **Southeast Asia has a large open vision-language cultural dataset, but Myanmar is thin inside it.** SEA-VL gathered 1.28M culturally relevant images for SEA [3]; a Myanmar-filtered crowdsourcing subset contains only 493 rows [4] (see Myanmar report). This is the clearest quantitative gap MACCI can fill.
3. **The strongest models for MACCI to emulate are not the biggest labs, but rights-aware community datasets:** Te Hiku Media (Māori, Kaitiakitanga licence) [5], AI4Bharat (India, permissive Indic resources) [6][7], CODH/NIJL (Japan, open humanities training data) [8][9], and Europeana/Smithsonian open GLAM at scale [10][11].
4. **Licensing is the differentiator.** Verified range in this landscape: CC0 (Smithsonian) [11], CC BY 4.0 (EUFCC-340K derived from Europeana) [12], CC BY-NC / CC BY-NC-SA (several Khmer/Burmese corpora), Apache 2.0 / MIT (code/models), and community-restrictive licences (Te Hiku Kaitiakitanga) [5]. MACCI should state per-record licence, never a blanket claim over mixed sources.
5. **Traditional-knowledge risk is documented:** Indian textile digitisation reporting explicitly asks who owns culture when it becomes data, noting AI can reproduce crafts without artisans [13]. Any MACCI clothing/craft release needs provenance + artisan/community consent language, not only a CC tag.

## Assumptions / interpretation (separate from verified facts)

- **Assumption A:** Collaboration likelihood is highest where a project already publishes open datasets + a contact/GitHub/HF org (SEACrowd, AI4Bharat, CODH, Europeana, DatarrX/Burmese.AI in Myanmar report). This is inference from openness, not evidence of willingness.
- **Assumption B:** UNESCO programme alignment (2003 ICH Convention, 2005 Diversity Convention, 2021 AI Ethics Recommendation) helps MACCI framing, but does **not** imply UNESCO endorsement. No endorsement is claimed.
- **Assumption C:** Countries with only benchmark papers found (Laos, Bhutan, Nepal) likely have smaller institutional cultural-image datasets than Japan/Korea/Europe/US — absence in this search is not proof of absence.

## UNESCO programmes relevant to MACCI

| Programme / instrument | Verified relevance | Source |
|---|---|---|
| UNESCO Culture Sector AI project portfolio | 11 listed projects incl. AI for youth/world heritage, museums & AI peer exchange, heritage monitoring in crisis; partner-mapping purpose | [1] |
| CULTURAI (EU Horizon Europe, UNESCO partner) | Responsible AI in audiovisual + public cultural institutions; governance comparison across EU, Australia, Brazil, Korea, South Africa, UK, US | [2] |
| Recommendation on the Ethics of AI (2021) | First global standard-setting instrument per UNESCO; encourages AI in safeguarding/promoting intangible cultural heritage with participatory approach | [14][15] |
| 2003 Convention for Safeguarding of Intangible Cultural Heritage (ICH) | Normative frame discussed with generative AI safeguarding issues; benefit-sharing/IP cautions | [15] |
| 2005 Convention on Diversity of Cultural Expressions | Cited by UNESCO alongside AI ethics for cultural diversity in digital environment | [2][16] |
| TechCul Dialogues: AI and Future of Culture (Asia-Pacific, launched Mar 2026 per secondary reporting) | Regional dialogue across heritage/museums/languages — **secondary source only, verify on UNESCO site before citing** | [17] |

**Collaboration opportunity (interpretation):** Frame MACCI proposals in UNESCO language — participatory safeguarding, cultural diversity, endangered/indigenous languages and knowledges [14] — and cite founder attribution above. Do not claim UNESCO partnership without a written agreement.

## Landscape by country / region

### India
| Org / project | Lead (verified) | Website / GitHub / HF | Papers / datasets (size verified) | Licensing | Collaboration opportunity for MACCI |
|---|---|---|---|---|---|
| AI4Bharat, IIT Madras | UNVERIFIED lead name in sources retrieved | github.com/AI4Bharat/indicnlp_catalog [6]; github.com/AI4Bharat/indicnlp_suite [7] | IndicNLPSuite: 11 languages, 8.8B tokens monolingual corpora [18]; IndicLLMSuite/Sangraha: 22 languages, 251B tokens, 74.8M instruction pairs [19] | Permissive licences stated for IndicLLMSuite artefacts [19]; per-dataset check required | Methods exchange: cataloguing, deduplication, toxicity filtering for low-resource cultural corpora |
| DRISHTIKON (IndiaAI / BHASHINI onboarding) | Authors incl. Arijit Maji et al. (2025) [20] | aikosh.indiaai.gov.in dataset page [20] | 64,288 image-text instances, 15 Indian languages, festivals/attire/cuisine/architecture/folk/monuments [20] | CC BY-NC 4.0 [20] | Direct template for a Myanmar cultural VQA benchmark (attire/food/festival/architecture) |
| Bharatiya Vastra Shilpa Kosh (NIFT + C-DAC) + textile AI debate | UNVERIFIED | Named in reporting [13] | National textile portal; Rekh Sanganeri dataset (hand-block prints, annotated imperfections) [13] | UNVERIFIED | Clothing/craft provenance and artisan-rights framing; cautionary tale on extraction |
| IndusCraft (HF, independent) | vedantjadhav701 (HF handle) [21] | huggingface.co/datasets/vedantjadhav701/induscraft-dataset [21] | 11.4k rows, 19 craft classes [21] | UNVERIFIED in retrieved text | Small independent craft dataset comparable in scale to MACCI clothing subsets |

### Japan
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Center for Open Data in the Humanities (CODH), ROIS; NIJL | Asanobu Kitamoto, Director of CODH [22] | codh.rois.ac.jp [8][9]; github.com/rois-codh/kmnist (in paper) [23] | Pre-Modern Japanese Text (701 books with DOIs in retrieved text) [8]; Kuzushiji dataset 3,999 character types / 403,242 characters in 2019 paper [23]; KMNIST, Ukiyo-e faces, Edo maps/recipes [9] | Open data stated [8][9]; per-dataset terms UNVERIFIED | Best model for DOI-per-item, citizen-science + ML training data, historical script OCR |
| NIJL national digitisation project | UNVERIFIED | Via CODH [23] | Project from 2014 to digitise ~300,000 old Japanese books [23] | UNVERIFIED | Long-horizon digitisation governance |

### Korea (Republic of Korea)
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| National Museum of Korea, Digital Museum Division | Choi Seungae / Choi Seong-ae named as former DMD head / Jeju Museum director in reporting — spelling varies, **verify** [24][25] | Secondary reporting only in this pass [24][25] | Plan to digitise ~2.53M artifacts under K-Science from 2027 [25]; 10.8-billion-pixel Denny Taegeukgi dataset [24] | UNVERIFIED | Source-identifiable AI data design: users can check if AI answer relies on museum material [24] — adopt for MACCI RAG/citations |
| ETRI cultural heritage AI platform | Seohyun Baek et al., ETRI Content Research Division [26] | ISPRS/CIPA 2025 paper [26] | AI platform: digital archive, relational metadata, RTI/Gigapixel/GLB viewers; e-Museum national platform described [26] | UNVERIFIED | Metadata/3D viewer architecture reference |

### China
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| AI for Dunhuang / Dunhuang Academy + partners | UNVERIFIED lead in retrieved text | IJCV 2022 paper [27] | AI for Dunhuang v1.0: 10,000 restoration, 3,455 style-transfer, 6,147 retrieval images [27] | “Publicly available along with paper” [27]; exact licence UNVERIFIED | Mural/heritage restoration task design for Bagan/Pagan murals (with rights holders) |
| MuralDH | UNVERIFIED | Scientific Data 2024, PMC [28] | >5,000 images 512×512; 1,000 pixel-level damage annotations; 500 super-resolution [28]; hosted on Figshare per paper [28] | Check Figshare record — UNVERIFIED here | Damage-segmentation annotation protocol |
| CulTi | UNVERIFIED | github.com/yyyjjy/CulTi [29] | 5,726 image-text pairs, ancient silk + Dunhuang murals [29] | UNVERIFIED | Multimodal document retrieval for Myanmar manuscripts/textiles |

### Thailand
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| NECTEC / NSTDA (AI for Thai) | UNVERIFIED | aiforthai.in.th via LST20 card [30] | LST20: 3,164,002 words, 288,020 named entities, 74,180 sentences [30]; BEST 5M words, ORCHID 30k sentences in survey [31] | LST20 terms UNVERIFIED; BEST/ORCHID CC BY-NC-SA 3.0 TH in resource list [32] | Neighbour-language NLP infra; ASEAN MT corpora include Burmese links (see Myanmar report) |
| Mangosteen corpus (Thai) | UNVERIFIED authors in retrieved text | arXiv paper [33] | 47.4B-token Thai corpus, Thai-adapted cleaning, Royal Gazette/Wikipedia/OCR books/CC YouTube subtitles [33] | Open-source licence stated, exact licence UNVERIFIED [33] | Cultural-nuance filtering (e.g. gambling content illegal in Thailand) — lesson for Myanmar content filters |
| ThaiLLM sovereign programme | MHESI + NSTDA/NECTEC + DEF per secondary source [34] | playground.thaillm.or.th named in secondary source [34] | 100+B tokens claimed in secondary source — **UNVERIFIED, do not cite as fact** [34] | UNVERIFIED | Sovereign-AI framing only after primary verification |

### Vietnam
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| VinAI Research | Dat Quoc Nguyen (PhoBERT author, VinAI) [35] | github.com/VinAIResearch/PhoBERT [35] | PhoBERT trained on 20GB / 145M sentences [35][36]; PhoMT 3.02M pairs, PhoST 508 audio hours / 331K triplets [36] | PhoBERT MIT per slides [37] | Monolingual-first model strategy for Burmese; MT/speech dataset scale targets |
| UIT NLP (ViSoBERT) | UNVERIFIED | huggingface.co/uitnlp/visobert [38] | Social-media Vietnamese PLM; research-only release stated [38] | Research only [38] | Social-media domain corpus design |

### Indonesia
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| IndoNLP / IndoNLU consortium (ITB, UMN, HKUST, UI, Gojek, Prosa.AI) | Authors incl. Bryan Wilie, Ayu Purwarianti [39] | github.com/IndoNLP/indonlu [40] | IndoNLU 12 tasks; Indo4B ~4B words / 23GB [39][40] | UNVERIFIED per dataset | University+industry consortium model |
| NusaCrowd / SEACrowd contributors | Samuel Cahyawijaya et al. (SEA-VL first author) [3] | SEACrowd HF [41] | NusaCrowd: 137 datasets, 118 loaders for Indonesian/local languages [42]; SEA-VL 1.28M images [3] | SEA-VL MIT in catalogue [43]; crowdsourcing subset CC BY-SA 4.0 [4] — check component | **Highest priority:** contribute Myanmar cultural images/captions; MACCI as Myanmar node |
| IndoNLG | UNVERIFIED lead | ACL Anthology via author page [42] | Indonesian/Javanese/Sundanese generation benchmark, Indo4B-Plus [42] | UNVERIFIED | Local-language (ethnic languages of Myanmar) benchmark design |

### Malaysia
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Mesolitica / MaLLaM | Husein Zolkepli, Aisyah Razak (paper authors) [44] | arXiv MaLLaM [44]; HF Mesolitica collection named in paper [44] | 1.1B/3B/5B models, 349GB / 90B tokens Malaysian context [44]; AWS says 197 datasets, ~200B tokens (later claim) [45] — figures differ by date, cite with date | UNVERIFIED | Sovereign LLM + dialect/slang handling |
| MyCulture benchmark | Universiti-affiliated authors, names UNVERIFIED in retrieved text | arXiv [46] | 2,652 questions (1,326 closed + 1,326 open), 6 pillars: arts/attire/customs/entertainment/food/religion [46] | UNVERIFIED | Direct template: “MyanmarCulture” benchmark with same 6 pillars |

### Cambodia
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Cambodia Academy of Digital Technology (CADT) | UNVERIFIED | educationcambodia.org report [47] | KQuAD >22,100 QA; KhmerEduDoc >65,200 pages; khmer-sala-ocr-16k >16,300 textbook pages [47] | CC BY-NC 4.0 stated [47] | OCR/QA dataset release pattern for Burmese textbooks |
| Angkorian-AI / Angkorian-KSI | Dr. Nimol Thuon per Medium article — **secondary, verify** [48] | angkorianai.github.io named in article [48] | Khmer stone inscription benchmarks KSI-LA/B/C; KSI-B-Small on HF [48] | UNVERIFIED | Epigraphy pipeline for Myanmar stone inscriptions (Bagan etc.) |
| Independent Khmer corpus | Phearum Nop [49] | huggingface.co/datasets/nphearum/khmer-raw-text-3M [49] | ~50,000 records / 3M text segments [49] | Apache 2.0 [49] | Independent-researcher scale comparator |

### Laos
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| LaoBench (BAAI, Peking University et al.) | Jian Gao et al. [50] | huggingface.co/datasets/BAAI/LaoBench [50] | 17,000+ samples: knowledge, K12, Lao-Chinese-English translation; 7k open + 10k held-out + 500 open-ended [50] | Apache-2.0 in catalogue [51] | Held-out anti-contamination benchmark design for Myanmar culture/language |

### Nepal
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| PRONE (Nepali proverbs) | Surendrabikram Thapa et al. [52] | github.com/therealthapa/prone [52] | 2,830 Nepali proverbs, 5 thematic categories [52] | UNVERIFIED | Proverb/idiom cultural benchmark — Myanmar proverbs equivalent |
| NeCCo | Sanket Shrestha et al., Sunway College Kathmandu [53] | ACL Anthology [53] | Cultural commonsense MCQ, 5 domains incl. kinship/festivals/idioms/food [53]; size UNVERIFIED in retrieved text | UNVERIFIED | Kinship/honorific reasoning — highly relevant to Burmese |
| Nepali-Datasets catalogue (independent) | pemagrg1 (GitHub handle) [54] | github.com/pemagrg1/Nepali-Datasets [54] | Claims 100+ datasets catalogued [54] — catalogue claim, verify entries | Mixed | Catalogue-first community building |

### Bhutan
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| DZEN benchmark | Md. Tanzib Hosain et al. [55] | github.com/kraritt/llm_dzongkha_evaluation [55] | >5K Dzongkha-English exam questions [55] | UNVERIFIED | Parallel exam-question benchmark from national curriculum |
| College of Science & Technology + Dept. of Culture & Dzongkha Development | Thinley Norbu (project page) [56] | thinleynorbu.vercel.app [56] | English⇄Dzongkha MT fine-tuning NLLB on DCDD parallel corpus; corpus size UNVERIFIED [56] | UNVERIFIED | Government culture-department corpus partnership model |
| NoMind / Aplos Labs (Bhutan) | UNVERIFIED lead | aploslab.com/lab [57] | Site claims Dzongkha speech 150h, Tshangla 30h, translation items (Dec 2026 update) [57] — self-reported | Consented data stated [57]; licence UNVERIFIED | Paid, consented contributor model for ethnic languages |

### Taiwan
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Academia Sinica Institute of Linguistics / FormosanBench | Kaiying Kevin Lin, Hsiyu Chen, Haopeng Zhang [58] | github.com/HsiYuGit/FormosanBench [58] | Atayal/Amis/Paiwan MT/ASR/summarisation; ~5,000 MT pairs per language [58] | UNVERIFIED | Endangered indigenous language benchmark + e-dictionary sourcing |
| TaiwanVQA (Academia Sinica, NYCU, NCU, NTU) | Hsin Yi Hsieh et al.; Hen-Hsen Huang (Academia Sinica IIS) [59] | huggingface.co/datasets/hhhuang/TaiwanVQA; github.com/hhhuang/TaiwanVQA [59] | 2,736 images, 5,472 questions; benchmark split 1,000 images / 2,000 questions [59] | UNVERIFIED | Cultural VQA design (food/signs/festivals/landmarks) |
| MODA + Academia Sinica Sovereign AI Training Corpus | Ministry of Digital Affairs [60] | taic.moda.gov.tw named in release [60] | >3,000 datasets, >1.2B tokens claimed Apr 2026; Academia Sinica release 6.2M tokens [60] | Application access stated [60] | Sovereign corpus governance; history/culture collections |

### New Zealand
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Te Hiku Media (iwi-owned, Kaitaia) | Keoni Mahelona named in NVIDIA blog [5] | NVIDIA blog [5]; project sites UNVERIFIED here | Whare Kōrero >1,000h native-speaker speech; Kōrero Māori 300+h labelled, 200,000+ phrases, 2,500+ contributors in 10 days; ASR 92% te reo, 82% bilingual [5] | Kaitiakitanga licence: data only for benefit of Māori people [5] | **Governance template:** community licence, no extraction, benefit-sharing for Myanmar ethnic data |

### Australia
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Indigenous Data Network, University of Melbourne + community partners | Rose, Langton, Smith, Clinch (2023 paper) [61] | AIATSIS-hosted PDF [61] | Governance framework paper, not a dataset [61] | N/A | InDatOCS ownership/custodianship/stewardship model |
| Centre for Global Indigenous Futures, Macquarie University gathering | 40+ Aboriginal/Torres Strait Islander researchers/practitioners (Jan 2025) [62] | Communiqué PDF [62] | AI futures communiqué grounded in Indigenous Data Sovereignty / ICIP [62] | N/A | FPIC + cultural protocol encoding in AI systems |

### United States
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Smithsonian Open Access | Effie Kapsalis led strategy per Smithsonian [11] | si.edu/OpenAccess named in release [63] | Launch 2.8M images, >3M by late 2020 planned; 2D/3D + metadata bulk [63]; CC0 [11] | CC0 [11] | Open GLAM at scale; API/GitHub/AWS public dataset distribution [11][64] |
| Revolution Crossroads (Smithsonian + Library of Congress) | Becky Kobberod named in secondary reporting — verify [65] | huggingface.co/RevolutionCrossroads named in secondary source [65] | ~10,000 objects 1770–1810 in secondary reporting [65]; HF subset card: 12,667 records, ~4,000 images, CC0 [66] | CC0-1.0 on subset card [66] | AI + human review to surface under-documented people — relevant to Myanmar archives |

### United Kingdom
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Living with Machines (Alan Turing Institute, British Library, Cambridge, East Anglia, Exeter, QMUL, King's) | UNVERIFIED single lead | British Library repository [67]; UKRI project AH/S01179X/1 [67] | 224 repository items [67]; 19th-century books ~47,685 books / ~5.1B tokens in language-model paper [68] | Mixed; examples CC BY 4.0, MIT [67] | GLAM + university + national institute consortium; crowdsourcing (5,500+ volunteers in secondary summary [69]) |

### Europe (pan-European)
| Org / project | Lead | Links | Datasets / size | Licensing | Opportunity |
|---|---|---|---|---|---|
| Europeana / Common European Data Space for Cultural Heritage | Europeana Initiative as deployer per secondary post [70]; EC recommendation [10] | Europeana platform [10] | EC aim: digitise at-risk monuments/sites by 2030, half of highly frequented [10] | Mixed per provider; open reusability filtering exists [12] | Interoperability (EDM/RDF), data-space participation model |
| EUFCC-340K | Net Barnés, Francesc; Gomez, Lluis [12] | Zenodo via FAIRdata record [12] | 346,324 annotated images, 358 providers, Getty AAT facets [12] | CC BY 4.0 [12] | Hierarchical facet taxonomy (materials/object types/subjects) for MACCI metadata |
| CULTURAI consortium | Coordinated by KB National Library; partners incl. TU Delft, CNR Italy, Edinburgh, Europeana Foundation, UNESCO [2] | UNESCO article [2] | Governance/survey project, not a dataset [2] | N/A | Policy/governance collaboration, cultural AI literacy |

## Cross-cutting patterns (verified examples, interpretation labelled)

- **Benchmarks are proliferating faster than training corpora** for culture: DRISHTIKON [20], MyCulture [46], TaiwanVQA [59], LaoBench [50], PRONE/NeCCo [52][53]. *Interpretation:* MACCI can gain recognition quickly with a Myanmar cultural benchmark + datasheet, while the image corpus grows.
- **Consent/licence innovation is concentrated in Indigenous contexts:** Te Hiku Kaitiakitanga [5], Australian Indigenous Data Sovereignty/ICIP [61][62]. *Interpretation:* MACCI ethnic-language/clothing data should not default to CC0 without community discussion.
- **Source-identifiability is emerging as a quality mark:** National Museum of Korea building data so users can verify AI answers against museum sources [24]; Dhalay page-cited entries in Myanmar (see Myanmar report). *Interpretation:* per-record provenance is MACCI's competitive edge.

## Priority collaboration shortlist for MACCI (interpretation, not commitments)

1. **SEACrowd / SEA-VL** — Myanmar representation gap is quantified (493 crowdsourced rows) [4]; contribute MACCI subsets with founder attribution.
2. **AI4Bharat + IndoNLP/NusaCrowd** — cataloguing and local-language methods [6][42].
3. **CODH (Japan)** — open humanities training data + DOI practice [8][9].
4. **Te Hiku Media / Indigenous data governance networks** — licence/governance learning, not data extraction [5][61].
5. **Europeana / Smithsonian open GLAM** — interoperability and CC0/CC BY distribution lessons [10][11].
6. **UNESCO Culture AI / CULTURAI / TechCul** — policy alignment; verify current calls on UNESCO site before outreach [1][2].

## Sources

[1] UNESCO Culture AI project portfolio (PDF). https://www.unesco.org/sites/default/files/medias/fichiers/2026/06/AI%20CLT%20project%20portfolio%20June%202026.pdf?hub=171169
[2] UNESCO joins CULTURAI. https://www.unesco.org/en/articles/unesco-joins-eu-funded-culturai-project-advance-responsible-ai-cultural-and-creative-sectors
[3] SEA-VL, arXiv:2503.07920. https://arxiv.org/abs/2503.07920
[4] SEA-VL Myanmar subset, HF. https://huggingface.co/datasets/ThuraAung1601/sea-vl_crowdsourcing-myanmar
[5] NVIDIA blog, Te Hiku Media. https://blogs.nvidia.com/blog/te-hiku-media-maori-speech-ai/
[6] AI4Bharat Indic NLP Catalog. https://github.com/AI4Bharat/indicnlp_catalog
[7] AI4Bharat indicnlp_suite. https://github.com/AI4Bharat/indicnlp_suite
[8] CODH About. https://codh.rois.ac.jp/about/index.html.en
[9] CODH home/datasets. https://codh.rois.ac.jp/index.html.en
[10] Creative Commons on EC cultural heritage data space. https://creativecommons.org/2021/11/19/creative-commons-welcomes-ec-recommendation-on-common-european-data-space-for-cultural-heritage/
[11] Smithsonian Open Access diffusion. https://www.si.edu/openaccess/updates/21st-century-diffusion
[12] EUFCC-340K record. https://fairdata.ai/dataset/10.5281/zenodo.21508458
[13] India textile traditions / AI ownership reporting. https://finwire.io/news/world-news/who-owns-indias-textile-traditions-in-age-of-ai-enabled-mass-production
[14] UNESCO AI and Culture (Arab Region) / 2021 Recommendation. https://unesdoc.unesco.org/ark:/48223/pf0000399436
[15] ICH Courier, safeguarding ICH with generative AI. https://ichcourier.unesco-ichcap.org/board.es?mid=a10102000000&bid=A102&b_list=12&act=view&list_no=648
[16] UNESCO G20 Culture. https://www.unesco.org/en/g20/culture
[17] Berlin Global on TechCul (secondary). https://berlinglobal.org/index.php?can-ai-change-the-way-we-experience-museums
[18] IndicNLPSuite, ACL Anthology. https://aclanthology.org/2020.findings-emnlp.445.pdf
[19] IndicLLMSuite summary. https://hyper.ai/en/papers/acl__2024__2024.acl-long.843
[20] DRISHTIKON, IndiaAI AIKosh. https://aikosh.indiaai.gov.in/home/datasets/details/drishtikon_a_multimodal_multilingual_benchmark_for_testing_language_models_understanding_on_indian_culture.html
[21] IndusCraft, HF. https://huggingface.co/datasets/vedantjadhav701/induscraft-dataset
[22] ROIS Science Report, CODH director. https://sr.rois.ac.jp/en/article/sr/034.html
[23] Deep Learning for Classical Japanese Literature, arXiv. https://arxiv.org/pdf/1812.01718
[24] National Museum of Korea AI data strategy (secondary). https://www.aib.vote/en/news/national-museum-korea-ai-data-strategy
[25] National Museum of Korea digitise 2.53M (secondary). https://www.aib.vote/en/news/national-museum-korea-digital-heritage-data
[26] ETRI cultural heritage AI platform, ISPRS/CIPA. https://openreview.net/pdf?id=lbZ0Uyqs4B
[27] AI for Dunhuang, IJCV 2022. https://pure.uva.nl/ws/files/116463605/s11263_022_01665_x.pdf
[28] MuralDH, Scientific Data / PMC. https://pmc.ncbi.nlm.nih.gov/articles/PMC11369152/
[29] CulTi, arXiv. https://arxiv.org/pdf/2505.10921
[30] LST20 card (mirror). https://repo.tinix.ai/en/project/hf-lst-nectec-lst20-93436c2c-d58e-459b-b707-4fcc35cf1453
[31] Survey on Thai NLP resources, LREC. http://www.lrec-conf.org/proceedings/lrec2022/media/posters/144.pdf
[32] Thai NLP resources list. https://github.com/kobkrit/nlp_thai_resources
[33] Mangosteen, arXiv HTML. https://ar5iv.labs.arxiv.org/html/2507.14664
[34] ThaiLLM secondary review — UNVERIFIED claims. https://enersys.co.th/en/insights/thaillm-sovereign-ai-thailand-2026
[35] PhoBERT, arXiv. https://arxiv.org/html/2003.00744v2
[36] VinAI, Communications of the ACM. https://cacm.acm.org/research/building-and-nurturing-ai-development-in-vietnam/
[37] PhoBERT slides, Dat Quoc Nguyen. https://datquocnguyen.github.io/resources/DatQuocNguyen_AIDay2020_FinalVersion.pdf
[38] ViSoBERT, arXiv. https://arxiv.org/html/2310.11166v1
[39] IndoNLU, arXiv. https://arxiv.org/pdf/2009.05387
[40] IndoNLU GitHub. https://github.com/IndoNLP/indonlu
[41] SEACrowd SEA-VL Phase 1. https://seacrowd.org/projects/2025-seavl-phase-1.html
[42] ACL Anthology author page summarising NusaCrowd/IndoNLG/SEA-VL. https://aclanthology.org/people/karissa-vincentio/
[43] SEA-VL catalogue record. https://www.atlas-data.ai/eval/resource/sea-vl
[44] MaLLaM, arXiv. https://arxiv.org/html/2401.14680v2
[45] AWS press, Mesolitica MaLLaM. https://press.aboutamazon.com/aws/2024/12/mesolitica-builds-malaysian-large-language-model-for-generative-ai-assistants-on-aws
[46] MyCulture, arXiv. https://arxiv.org/pdf/2508.05429v2.pdf
[47] CADT Khmer datasets report. https://educationcambodia.org/cadt-releases-three-khmer-ai-datasets-for-education-and-research/34373/
[48] Angkorian-AI, Medium (secondary). https://otmresearchcambodia.medium.com/angkorian-ai-bridging-epigraphy-and-ai-for-cambodia-and-southeast-asian-cultural-heritage-03b022aec520?source=rss------ai-5
[49] Khmer raw text 3M, HF. https://huggingface.co/datasets/nphearum/khmer-raw-text-3M
[50] LaoBench, arXiv. https://arxiv.org/pdf/2511.11334v3.pdf
[51] LaoBench catalogue record. https://www.atlas-data.ai/eval/resource/laobench
[52] PRONE, ACL Anthology. https://aclanthology.org/2025.codi-1.11.pdf
[53] NeCCo, ACL Anthology. https://aclanthology.org/2026.chipsal-1.15.pdf
[54] Nepali-Datasets catalogue. https://github.com/pemagrg1/Nepali-Datasets
[55] DZEN, arXiv. https://arxiv.org/html/2505.18638v2
[56] Dzongkha NLP project page. https://thinleynorbu.vercel.app/projects/dzongkha-nlp
[57] Aplos Labs (self-reported). https://www.aploslab.com/lab
[58] FormosanBench, ACL Anthology. https://aclanthology.org/2025.findings-emnlp.897.pdf
[59] TaiwanVQA, NeurIPS 2025 listing. https://santerre.ai/neurips2025/paper/121559.html
[60] Taiwan MODA sovereign corpus release. https://ipfs.moda.gov.tw/en/press/press-releases/19430.html
[61] Indigenous Data Governance in Australia. https://yumi-sabe.aiatsis.gov.au/sites/default/files/outputs/2023-11/Indigenous%20Data%20Governance%20in%20Australia.pdf
[62] Envisioning Aboriginal and Torres Strait Islander AI Futures Communiqué. https://research-management.mq.edu.au/ws/portalfiles/portal/424078379/Publisher_version.pdf
[63] Smithsonian Open Access launch release. https://www.si.edu/newsdesk/releases/smithsonian-releases-28-million-free-images-broader-public-use
[64] AWS Smithsonian Open Access. https://aws.amazon.com/blogs/publicsector/smithsonian-3-million-images-smithsonian-open-access-initiative/
[65] Revolution Crossroads secondary reporting. https://rftuv.ai/news/smithsonian-ai-find-people-history-forgot
[66] Smithsonian Revolutionary Era subset card (mirror). https://repo.tinix.ai/en/project/hf-quirkydatascientist-si_us_revolutionary_era_collections-09e21150-c5d8-427d-b37a-969c21172f0b
[67] Living with Machines, British Library repository. https://bl.iro.bl.uk/collections/1ecde964-4860-4f66-af33-e2b8ba487bf9?locale=en-&view=gallery
[68] Neural Language Models for 19th-Century English. https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.48
[69] Living with Machines summary, Springer Professional. https://www.springerprofessional.de/assessing-nineteenth-century-library-collections-with-the-living/51834700
[70] Common European data space strategy post (secondary). https://www.linkedin.com/posts/katerina-moutogianni-096b6a45_explore-the-strategy-2025-2030-for-the-common-activity-7435746612578000896-4zHf

**Source count (this file): 70 numbered sources.**

*Attribution: MACCI — Myanmar AI Cultural Contribution Initiative, founder/creator Nang Htike Aung, ORCID 0009-0006-4711-4533. Cite this attribution in datasets, docs, models and citations.*
