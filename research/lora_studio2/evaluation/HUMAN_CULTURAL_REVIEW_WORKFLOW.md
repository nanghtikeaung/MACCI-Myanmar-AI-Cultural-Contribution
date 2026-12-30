# Human Cultural Review Workflow (Module 7)

Purpose: no MACCI LoRA is judged by its own training loss, cherry-picked
samples, or a single person's glance. Cultural correctness is a human call.

## Roles

| Role | Who | Duties |
|---|---|---|
| Founder / final approver | Nang Htike Aung | Confirms pass gates, licence, and any release; signs `FINAL_REPORT.md` |
| Rater A, Rater B | Two independent people familiar with Myanmar culture; at least one Myanmar rater strongly recommended | Blind-score every image |
| Ethnic-dress reviewer(s) | Reviewer(s) from / knowledgeable about the specific group for ethnic-category prompts (Shan, Kachin, Kayin, Mon, Chin, Rakhine, Kayah) | Check ethnic_specificity + appropriateness; can veto a "pass" on those prompts |
| Run operator | Whoever ran `evaluate.py` | Supplies manifest + grids; does **not** score their own run if avoidable |

If only one rater is available, say so in the report and label results
single-rater provisional — do not present them as the full protocol.

## Steps

1. **Freeze the run.** Record base model, checkpoint path + hash, LoRA
   weight, seeds, steps, guidance, size, prompt arm. No re-rolls,
   cherry-picking, or upscaling before scoring. Refusals/errors are
   recorded as results for that seed.
2. **Blind.** Rename/copy images to `EVAL-XXX_s<seed>_<arm-code>.png`
   where arm-code does not reveal base vs LoRA/checkpoint to raters;
   keep the key in the run manifest, sealed until scoring ends.
   Shuffle presentation order across arms.
3. **Score independently.** Each rater fills one
   `evaluation_template.csv` copy (one row per image), scoring against
   `expected_elements` / `common_failure_modes`, NA where inapplicable.
   Notes are mandatory for any cultural_appropriateness 0–1 and for any
   listed failure mode observed (use failure codes from
   `FAILURE_ANALYSIS_TEMPLATE.md`).
4. **Reconcile.** Where raters differ by ≥2 on a dimension, discuss
   against the rubric/expected elements; record reconciled score, keep
   raw scores. Report inter-rater agreement (mean absolute difference;
   optionally Cohen's κ on rounded scores).
5. **Ethnic + sacred review.** Ethnic-category images and any image with
   monks/religious content get the specialist check above. A veto or a
   cultural_appropriateness 0 blocks release until fixed and re-scored.
6. **Failure analysis.** Operator + raters complete
   `FAILURE_ANALYSIS_TEMPLATE.md` for the run: counts by failure code,
   worst prompts, base-vs-LoRA deltas, suspected root cause per cluster.
7. **Decision.** Founder reviews `evaluation_report.md` + failure
   analysis against the pass gates in `SCORING_RUBRIC.md` and records
   one of: iterate / re-train / approve for release prep. Approval to
   *prepare* a release is not approval to publish weights.
8. **Archive.** Keep prompts version, manifest, raw + reconciled CSVs,
   grids, and decision note together per run (e.g.
   `evaluation/runs/<date>_<checkpoint>/`). Never edit prompts mid-run;
   a prompt change increments the suite version.

## Hard rules

- No fabricated, estimated, or "expected" scores anywhere. Empty = not run.
- No auto-approval of cultural content; AI pre-screening may sort/flag,
  never pass.
- Example images in any public report need the output-licence check in
  `../release/LICENSE.md` and founder approval.
- Disagreements about a group's dress are resolved by that group's
  reviewer, not by majority vote of outsiders.
