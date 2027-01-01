# Myanmar AI Cultural Contribution Initiative (MACCI)

**Creator and curator: Nang Htike Aung** — Independent AI Researcher & Dataset Creator

MACCI is an independent initiative by Nang Htike Aung to build a legally reusable Myanmar cultural dataset for international AI image, video, and multimodal research. Generative AI systems frequently render Myanmar clothing and culture inaccurately — longyi, htamein, acheik textiles, thanaka, traditional hairstyles and jewellery, historical dress, festivals, dance, crafts, food, and architecture. MACCI addresses that gap with curated images, bilingual Burmese–English captions, verified provenance, and a per-record license registry.

## Dataset

- **Public dataset:** https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset
- **Myanmar Traditional Clothing subset (515 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing — structured by ethnic group, textile type and historical era; docs/metadata in `myanmar-traditional-clothing/`
- **Myanmar Thanaka subset (32 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka — dedicated thanaka dataset (face paint, bark logs, grinding stone/kyauk-pyin, market, paste) with bilingual captions and per-record licences
- **Myanmar Acheik subset (10 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik
- **Myanmar Thingyan subset (68 images):** https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival
- **Zenodo archive / DOI (current, v1.1):** [10.5281/zenodo.25788222](https://doi.org/10.5281/zenodo.25788222) (https://zenodo.org/records/25788222)
- Historical v1.0 DOI: [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373) (https://zenodo.org/records/25744373) — superseded by v1.1, retained for citation history
- **10,625 public images** with bilingual (Burmese–English) captions and structured cultural annotations
- **21,303 registry items** documenting discovered sources, rights screening, and inclusion decisions (`registry/registry_items.csv`)
- Sources include Wikimedia Commons and Smithsonian Open Access (Cooper Hewitt), collected only where the applicable license permits collection and redistribution
- Every record carries its original title, source URL, creator, license name and URL, attribution text, and usage conditions — see `schema/` for the full field description

Coverage spans traditional and historical clothing, cultural practice (weddings, Thingyan, dance, instruments, crafts, food), architecture and environments (Bagan, Mandalay, Yangon, Inle Lake, villages, teak houses, monasteries), and daily life.

## MACCI Master Registry

MACCI is organised as one master collection with thematic subsets. Full registry (license policy and source per subset): [`master_registry/REGISTRY.md`](master_registry/REGISTRY.md) · [`registry.csv`](master_registry/registry.csv) · [`registry.json`](master_registry/registry.json). Shared metadata schema, license policy, review protocol, citation and versioning: [`master_registry/SHARED_INFRASTRUCTURE.md`](master_registry/SHARED_INFRASTRUCTURE.md).

Statuses verified against the Hugging Face API on 2026-12-30. **Pending subsets are planned names only — not live, not linked, and not to be cited as published.** Subset counts overlap the main dataset and each other; do not sum them. Acheik, Thanaka and Thingyan records stay in MACCI main and are also published as separate dedicated datasets.

| Subset | Hugging Face dataset | Count | Status |
|---|---|---:|---|
| MACCI Master (main dataset) | [nanghtikeaung/myanmar-ai-cultural-dataset](https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset) | 10,625 | **Published** |
| Clothing | [nanghtikeaung/myanmar-traditional-clothing](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-clothing) | 515 | **Published** |
| Thanaka | [nanghtikeaung/myanmar-thanaka](https://huggingface.co/datasets/nanghtikeaung/myanmar-thanaka) | 32 | **Published** |
| Acheik | [nanghtikeaung/myanmar-acheik](https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik) | 10 | **Published** |
| Htamane (ထမနဲ) | [nanghtikeaung/myanmar-htamane](https://huggingface.co/datasets/nanghtikeaung/myanmar-htamane) | 10 | **Published** |
| Thingyan | [nanghtikeaung/myanmar-thingyan-water-festival](https://huggingface.co/datasets/nanghtikeaung/myanmar-thingyan-water-festival) | 68 | **Published** |
| Lacquerware | [nanghtikeaung/myanmar-lacquerware](https://huggingface.co/datasets/nanghtikeaung/myanmar-lacquerware) | 16 | **Published** |
| Performing Arts | [nanghtikeaung/myanmar-performing-arts](https://huggingface.co/datasets/nanghtikeaung/myanmar-performing-arts) | 163 | **Published** |
| Food | `nanghtikeaung/myanmar-food` (repo created, empty) | 0 | Pending — repo created, dataset not yet published |
| Crafts | `nanghtikeaung/myanmar-crafts` (repo created, empty) | 0 | Pending — repo created, dataset not yet published |
| Ethnic Cultures | `nanghtikeaung/myanmar-ethnic-cultures` (planned) | — | Pending — not live |
| Festivals | `nanghtikeaung/myanmar-festivals` (planned) | — | Pending — not live |
| Traditional Knowledge | [nanghtikeaung/myanmar-traditional-knowledge](https://huggingface.co/datasets/nanghtikeaung/myanmar-traditional-knowledge) | 670 | **Published** |
| Architecture | `nanghtikeaung/myanmar-architecture` (repo created, empty) | 0 | Pending — repo created, dataset not yet published |
| Oral Traditions | [nanghtikeaung/myanmar-oral-traditions](https://huggingface.co/datasets/nanghtikeaung/myanmar-oral-traditions) | 534 sentences (text only, no audio yet) | **Published** |

## Filtering acheik (အချိတ် / luntaya)

Acheik is filterable inside MACCI main and the clothing subset, and is also
available as a separate dataset:
[nanghtikeaung/myanmar-acheik](https://huggingface.co/datasets/nanghtikeaung/myanmar-acheik).
Every record carries `is_acheik` (boolean), `subset_tags` (contains `acheik`
when true) and `acheik_evidence`. Tagging is evidence-only: the source
title / original title / source description / caption must explicitly state
*acheik* or *luntaya* (အချိတ် / လွန်းတရာ) as a standalone term; appearance
alone never tags a record, and *ngacheik / nga cheik* (glutinous rice) is
explicitly excluded. Counts: **3 of 10,625** in MACCI main and **2 of 515**
in Myanmar Traditional Clothing (`MACCI-000001` and `MACCI-010042`; the third main record is `MACCI-010508`).

```python
from datasets import load_dataset
ds = load_dataset("nanghtikeaung/myanmar-ai-cultural-dataset", split="train")
acheik = ds.filter(lambda x: x["is_acheik"])          # 3 records

import pandas as pd
df = pd.read_json(
    "hf://datasets/nanghtikeaung/myanmar-traditional-clothing/metadata/images.jsonl",
    lines=True,
)
acheik_clothing = df[df["is_acheik"]]                 # MACCI-000001, MACCI-010042
```

## Creator

- **Nang Htike Aung** — Independent AI Researcher & Dataset Creator; AI Business Strategic Educator; founder of Yellow Institute
- ORCID: https://orcid.org/0009-0006-4711-4533
- Hugging Face: https://huggingface.co/nanghtikeaung
- LinkedIn: https://www.linkedin.com/in/nanghtikeaung
- GitHub: https://github.com/nanghtikeaung

Research interests: Generative AI, Multimodal AI, Computer Vision, AI Video Generation, Cultural AI Representation, Myanmar Cultural Heritage, Burmese Language AI, Open Dataset Development.

## Repository structure

```text
registry/        master registry (md/csv/json) + source & rights registry
schemas/         metadata, dataset and licence JSON schemas
datasets/        one folder per subset: card, LICENSE.md, metadata/
  clothing/ thanaka/ acheik/ thingyan/ lacquerware/ performing-arts/
  food/ crafts/ ethnic/ festivals/ traditional-knowledge/ architecture/ oral/
benchmarks/      cultural generation benchmark prompts, rubric, templates
models/          LoRA packages/research documentation (no weights published)
tools/           validation script + pipeline script list
research/        LoRA research, LoRA Studio 2.0, audit links
documentation/   methodology, ethics, cultural review, reproducibility
workflows/       CI validation workflow (see token-scope note there)
infrastructure/  stages 1-10: audit, schema, knowledge graph, benchmark, API, website, governance, release, maintenance
recognition/     researcher profile, citation/attribution policy, roadmaps, collaboration database (no partnership claimed)
ecosystem/       Myanmar AI ecosystem map: datasets, models, researchers, organisations, publications (listing is not endorsement)
```

Subset status (published vs pending) is verified against the Hugging Face
API and recorded in [`datasets/README.md`](datasets/README.md) and the
master registry above; pending subsets are planned names only and must not
be cited as published. Subset counts overlap the main dataset — do not sum
them.

## Repository contents

| Path | Contents |
|---|---|
| `docs/` | Research overview, dataset specification, collection methodology, ethics and copyright policy, quality assurance, contribution and recognition documents, master contribution plan |
| `proposals/` | Contribution proposals prepared for model and dataset communities (Alibaba Wan, Alibaba Qwen, Tencent Hunyuan, Hugging Face, Mozilla Common Voice) |
| `entity/` | Creator profile page and press kit |
| `schema/` | Metadata field descriptions for the dataset records and registries |
| `myanmar-traditional-clothing/` | Structured clothing subset docs + metadata (515 images; image files on Hugging Face) |
| `registry/` | Source and rights registry (21,303 items) |
| `master_registry/` | MACCI Master Registry: main dataset + thematic subsets with verified published/pending status (`REGISTRY.md`, `registry.csv`, `registry.json`) and shared infrastructure rules (`SHARED_INFRASTRUCTURE.md`) |
| `infrastructure/` | Stages 1–10 infrastructure: audit, schema/taxonomy, research engine, knowledge graph, benchmark v2, static API (`infrastructure/06_api/api/v1/`), website, governance, release pipeline, maintenance |
| `recognition/` | Recognition & attribution pack: researcher profile, citation policy, landscape/roadmap/strategy documents, collaboration database — no partnership, endorsement or adoption is claimed |
| `ecosystem/` | Myanmar AI ecosystem map (datasets, models, researchers, organisations, publications, projects, reports) — a context catalogue; listing is not endorsement or partnership, and unverified rows are flagged in the files |
| `CITATION.cff` | Citation metadata (v1.1) |
| `LICENSE` | License for the original documentation and code in this repository |

## Licensing

The images in the dataset are third-party works and remain under their original per-record licenses (public domain, CC0, CC BY, and CC BY-SA variants). There is no single blanket license over the image collection; the license registry travelling with the dataset is authoritative, and CC BY-SA ShareAlike conditions must be honoured. The `LICENSE` file in this repository covers only the original documentation and code written for MACCI — it does **not** cover the third-party images.

## Ethics

- Publicly accessible does not mean free to reuse: only assets whose license permits the intended collection and redistribution are included.
- Ethnicity, religion, identity, or other sensitive personal characteristics are never inferred from appearance.
- Unverified information is recorded as `UNKNOWN`; historical facts are never invented.
- AI-generated images are never presented as authentic historical references.
- Curation status for each record is recorded in the dataset metadata, and captions are refined through ongoing curation.

## Citation

If you use the MACCI dataset, please cite it as below and credit per-record image creators from the license registry.

```bibtex
@dataset{nanghtikeaung_macci_2026,
  author    = {Nang Htike Aung},
  title     = {Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/datasets/nanghtikeaung/myanmar-ai-cultural-dataset},
  doi       = {10.5281/zenodo.25788222},
  version   = {1.1},
  note      = {ORCID: 0009-0006-4711-4533}
}
```

## Roadmap

MACCI continues beyond images: consented Burmese voice data, licensed video and motion references for dance and ceremony, a Burmese–English cultural terminology glossary, and a Myanmar cultural generation evaluation benchmark. See `docs/09_master_contribution_plan.md`.

Contributions are welcome under documented consent and attribution — see `docs/08_contributor_recognition_request.md`.

## Publications, audit and research

- **Dataset paper (SSRN):** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7885340
- **Forensic audit (2026-12-30):** [`audit/`](audit/) — audit, fix, validation, license and clothing reports for the 10,455-image release and 508-image clothing subset (historical audit snapshot; current counts above)
- **Myanmar LoRA research:** [`research/lora/`](research/lora/) — existing-model registry, license audit, benchmark prompts and comparison reports
- **LoRA Studio 2.0:** [`research/lora_studio2/`](research/lora_studio2/) — forensic audit, dataset/caption engineering, training configs and evaluation suite (no weights published pending evaluation and licence decision)
- **Kaggle mirror:** https://www.kaggle.com/datasets/nanghtikeaung/macci-myanmar-cultural-dataset
- **Zenodo v1.1 (current):** https://doi.org/10.5281/zenodo.25788222 · historical v1.0: https://doi.org/10.5281/zenodo.25744373
- **Infrastructure:** [`infrastructure/`](infrastructure/) — including the static API source in `infrastructure/06_api/api/v1/`
- **Recognition & attribution:** [`recognition/`](recognition/) — start with `recognition/CITATION_POLICY.md`
- **Myanmar AI ecosystem map:** [`ecosystem/`](ecosystem/) — see `ecosystem/README.md` and `ecosystem/SUMMARY.md`
- **Landing page:** https://nanghtikeaung.github.io/ · MACCI page: https://nanghtikeaung.github.io/macci.html · static API: https://nanghtikeaung.github.io/api/v1/datasets.json
