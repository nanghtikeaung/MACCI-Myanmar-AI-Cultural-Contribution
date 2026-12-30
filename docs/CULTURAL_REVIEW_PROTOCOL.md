# MACCI Cultural Review Protocol

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)

This protocol governs human cultural review of MACCI records. It exists
because automated rights screening cannot judge cultural accuracy, and
because MACCI does not claim review that has not happened.

## 1. Review statuses

| Status | Meaning |
|---|---|
| `review_required` | Passed automated rights/provenance screening; individual human cultural review not yet completed. |
| `approved` | Individually reviewed against §3 and accepted. |
| `rejected` | Failed review (rights, accuracy, quality, or sensitivity); excluded. |
| `excluded_from_public_release` | Retained in internal registry for audit; withheld publicly (e.g. sensitivity). |
| `withdrawn` | Previously public; removed after a confirmed issue. Listed in changelog. |

Status changes are logged with reviewer, date, and reason. **No record is
auto-approved**, and bulk status upgrades without individual inspection are
prohibited.

## 2. Prioritisation

Review batches are ordered by risk and impact:

1. Records flagged for sensitivity (possible minors, protest, sacred
   contexts, identifiable private individuals).
2. Clothing/ethnic-dress records (highest misattribution risk and highest
   training value).
3. Festival/ceremony and historical records (context and dating risk).
4. Architecture, food, daily life, environment.
5. Records reported by the community or rights holders (immediate).

## 3. Review checklist (per record)

- [ ] Image matches its caption in both languages; garment/site/festival
      identification is correct and specific (not generic "Southeast Asian").
- [ ] Ethnic/regional attribution, if any, is supported by source metadata
      or unmistakable context — never guessed from appearance.
- [ ] Historical period/date claims are sourced; colonial-era terminology
      is corrected or contextualised.
- [ ] Licence re-verified at source; creator/credit/attribution text exact.
- [ ] Sensitivity screen: minors, nudity, protest/political content,
      sacred-content handling, identifiable private individuals.
- [ ] Quality: resolution and clarity adequate for stated use; not an
      AI-generated image presented as a photograph.
- [ ] Duplicates: not an exact/near duplicate of an approved record.

Outcome is recorded as approve / approve-with-caption-correction / reject /
exclude, with notes. Caption corrections preserve the original text in the
review log.

## 4. Reviewers

- The creator is accountable for final status decisions.
- Community/expert reviewers may be invited for specific categories
  (e.g. ethnic dress, historical photography). Reviewers declare conflicts,
  review only within their competence, and are credited (with permission)
  in release notes.
- Benchmark scoring uses independent raters under
  `benchmark/BENCHMARK_V1_SPEC.md`; dataset review and benchmark rating are
  separate roles.

## 5. Disputes and corrections

Anyone may dispute a record via GitHub issues citing the record ID.
Disputed records are flagged immediately; rights/sensitivity disputes are
withdrawn pending resolution. Resolutions and corrections appear in
`CHANGELOG.md` in the next release (or sooner for withdrawals).

## 6. Transparency

Each release states, in aggregate and without overstating, the review
state of the collection and the categories prioritised since the previous
release. Public wording must never claim universal human verification
unless and until it is true.
