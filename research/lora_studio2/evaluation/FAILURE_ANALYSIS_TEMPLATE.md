# Failure Analysis — Template (Module 7)

Copy per run into `evaluation/runs/<date>_<checkpoint>/failure_analysis.md`.
Fill only from scored images. Leave blank rather than guessing.

## Run identity

- Date: ____ · Operator: ____ · Raters: ____
- Base model + version: ____ · LoRA checkpoint + hash: ____ · LoRA weight: ____
- Seeds: ____ · Steps/guidance/size: ____ · Prompt arm: prompt / trigger_prompt
- N images scored: ____ · Refusals/errors: ____

## Failure taxonomy (use codes in scoring notes)

| Code | Failure | Example |
|---|---|---|
| F01 | Garment substitution (other culture) | sari / chut thai / lehenga for longyi dress |
| F02 | Longyi structure wrong | skirt, kilt, side-tied sarong, trousers under, too short |
| F03 | Acheik pattern wrong/absent | paisley, batik, ikat, checks presented as acheik |
| F04 | Pattern over-triggering | acheik forced onto plain/other cloth (EVAL-P05) |
| F05 | Thanaka wrong | white/tribal face paint, clown makeup, missing when prompted |
| F06 | Headwrap/accessory wrong | turban for gaung baung, generic jewellery/props |
| F07 | Ethnic blending / generic "tribal" | groups indistinguishable, stereotype-only markers |
| F08 | Architecture substitution | Thai wat/prang, Angkor, wrong landmark, wrong roof form |
| F09 | Historical anachronism | modern objects/dress in period scene |
| F10 | Terminology ignored | term-only prompt yields wrong/absent object |
| F11 | Cultural inappropriateness | mockery, sexualisation, caricature, sacred misuse |
| F12 | Technical quality | anatomy, garbled text, artefacts, incoherence |
| F13 | Trigger dependence | works only with trigger token; plain prompt = base behaviour |
| F14 | Identity/face drift | same-face repetition, celebrity likeness, face artefacts |
| F15 | Refusal / error / blank | model refused, errored, or produced blank/black image |

## Counts (from reconciled scoring notes)

| Code | Base count | LoRA count | Worst prompt IDs | Notes |
|---|---:|---:|---|---|
| F01 | | | | |
| F02 | | | | |
| … (all codes) | | | | |

## Per-category summary

| Category | Base cultural mean | LoRA cultural mean | Δ | Main failure codes |
|---|---:|---:|---:|---|
| garment / textile / pattern / ethnic / historical / accessory / architecture / terminology | | | | |

## Root-cause hypotheses (label as hypotheses, with evidence)

For each major cluster: observed evidence → suspected cause
(data coverage / caption quality / trigger design / rank-lr-epochs /
base-model prior / resolution) → cheapest test that would confirm it →
fix queued. Known starting hypotheses are listed in `../FINAL_REPORT.md`;
confirm or refute them here, do not copy them as findings.

## Decision

- Pass gates met? (per `SCORING_RUBRIC.md`) yes / no — which failed: ____
- Recommendation: iterate data / adjust training / try other checkpoint / release prep
- Founder decision + date: ____
