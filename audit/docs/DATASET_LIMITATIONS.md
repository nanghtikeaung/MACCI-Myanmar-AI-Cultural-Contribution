# MACCI Dataset Limitations

Creator/curator: **Nang Htike Aung** · ORCID: [0009-0006-4711-4533](https://orcid.org/0009-0006-4711-4533)
DOI (reserved, publication pending at time of writing): [10.5281/zenodo.25744373](https://doi.org/10.5281/zenodo.25744373)

Read this before training on, evaluating with, or citing MACCI. These
limitations are known and disclosed deliberately; they define what the
dataset can and cannot support.

## 1. Coverage and representativeness

- **Category skew.** Environment/architecture records outnumber clothing,
  food, and daily-life records, reflecting what openly licensed sources hold.
  MACCI is not a balanced sample of Myanmar culture.
- **Ethnic and regional coverage is uneven.** Myanmar has 135 officially
  recognised ethnic groups; openly licensed imagery over-represents Bamar,
  Shan, and major tourist/heritage sites and under-represents many Chin,
  Kachin, Kayah, Kayin, Mon, Rakhine, and smaller communities, rural life,
  and contemporary urban life. Absence from MACCI is not absence from Myanmar
  culture.
- **Historical bias.** Museum and Commons holdings skew toward colonial-era
  and early-20th-century photography and famous monuments. Captions for
  historical material inherit source-era framing and terminology, corrected
  only where verified.
- **Garment-only bias.** Recent clothing additions are deliberately
  face-free museum garment photographs. They teach garment structure but not
  how clothing is worn, draped, or moves on a person.

## 2. Annotation quality

- **Review is ongoing.** MACCI does not claim every public record has
  completed individual human cultural review. Automated rights/provenance
  screening was applied to all records; deeper cultural review proceeds by
  risk-prioritised batches under `CULTURAL_REVIEW_PROTOCOL.md`.
- **Caption errors exist.** Bilingual captions may contain mistranslations,
  misidentified garments/sites/festivals, or over-general labels inherited
  from source metadata. Treat captions as a starting point, not ground truth,
  especially for ethnic dress attribution.
- **`UNKNOWN` means unknown.** Fields marked `UNKNOWN` were not verifiable
  from source metadata or inspection; do not impute them.
- **No inferred identity.** Ethnicity, religion, age, and identity are not
  labelled from appearance, so the dataset cannot support demographic
  fairness analyses of depicted people.

## 3. Licensing constraints

- **Mixed licences.** Records are Public Domain, CC0, CC BY, or CC BY-SA
  (majority CC BY-SA). There is no single dataset licence for the images;
  compliance is per record via the license registry.
- **ShareAlike propagation.** Adaptations of CC BY-SA records must be shared
  alike. Whether trained model weights are an adaptation is legally
  unsettled; MACCI takes no position that would mislead users — obtain your
  own advice before commercial release of derived models.
- **Licence metadata can be wrong at source.** Rights screening relied on
  source-stated licences. If a source mislabelled a work, MACCI may repeat
  the error; report suspected problems (see `CONTRIBUTOR_GUIDELINES.md`) and
  affected records will be withdrawn pending verification.
- **Personality/trademark rights are separate.** A CC licence from a
  photographer does not clear depicted persons' or brands' rights in every
  jurisdiction.

## 4. Technical limitations

- Image resolution, aspect ratio, colour fidelity, and photographic quality
  vary widely by source era and collection; no uniform preprocessing has
  been applied to archival masters.
- Near-duplicates may remain despite SHA-256/dHash screening; split
  train/test by source series, not purely at random, to avoid leakage.
- No standard train/validation/test split is prescribed in v1; the
  benchmark prompt set is an evaluation instrument, not a test split of the
  image data.
- Mirrors (Kaggle, ModelScope) are metadata/sample subsets and may lag the
  canonical Hugging Face / Zenodo counts.

## 5. Appropriate and inappropriate uses

Appropriate: cultural-accuracy evaluation, research, education, and model
training that respects per-record licences, with attribution.

Inappropriate: face recognition or identification of depicted people;
inferring ethnicity/religion of individuals; presenting generated imagery
as authentic documentary photographs; using historical or ceremonial imagery
to mock or misrepresent communities; any use that strips attribution or
ShareAlike obligations.

## 6. Known-issue reporting

Suspected mislabelling, rights problems, or culturally harmful content
should be reported via the GitHub repository issues with the record ID.
Confirmed rights/sensitivity issues result in withdrawal from the public
release and a changelog entry.
