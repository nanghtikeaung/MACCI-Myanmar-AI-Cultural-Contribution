# MACCI LoRA Studio 2.0 — Module 6: Specialization Analysis

Founder: Nang Htike Aung · Date: 2026-12-30 · **Analysis only — no specialized LoRA is approved or started here.**
Rule applied throughout: **a specialization is proposed only where sufficient human-verified data exists.**
Counts below are taken directly from the LoRA package manifests on 2026-12-30
(`../lora/clothing_manifest.csv`, `../lora/architecture_manifest.csv`); nothing is estimated or inferred,
and no ethnicity/religion is inferred from images — labels come only from source metadata.

## Sufficiency threshold (declared before looking at candidates)

A specialized LoRA (e.g. "acheik textiles only", "Bagan only") is justified only when **all** hold:

1. **≥100 human-verified images** in that specialization (verified = `human_verified=True` in the
   manifest, i.e. a person checked image + caption; unverified records do not count toward the 100).
2. Captions verified with the images, trigger token present, no systematic caption errors.
3. Licence mix recorded per image and a release licence decided (clothing CC BY-SA question applies).
4. Reasonable diversity (sources, settings, periods) so the adapter learns the concept, not one photographer.
5. For dress of a named community: source-metadata labels only, plus community/cultural review before release.

Rationale: MACCI's general clothing LoRA already struggles at 237 images total; a specialization is a
subset of that, so a lower bar would train on a few dozen images and memorise them. 100 verified is a
floor, not a guarantee of quality.

## What the verified data actually is

| Package | Images | Human-verified | Category breakdown (manifest) | Licence mix |
|---|---|---|---|---|
| Clothing (`macci_myanmar_clothing`) | 237 | **20** (217 unverified) | clothing 215 · historical_clothing 9 · traditional_clothing 9 · culture 4 | CC BY-SA 156 (4.0:106, 3.0:31, 2.0:19) · PD 36 · CC BY 36 (2.0:21, 4.0:15) · CC0 9 |
| Architecture (`macci_myanmar_architecture`) | 400 | **0** (400 unverified) | architecture 400 (no subcategories recorded) | CC BY 285 (2.0:136, 4.0:107, 3.0:41, 2.5:1) · PD 76 · CC0 39 · no ShareAlike |

A separate traditional-clothing crawl (`../traditional_clothing_counts.json`, 508 images) is **not** the
LoRA training package and is not counted above. For context only, its largest buckets are
unspecified 287, textiles/silk 50, textiles/weaving 29, shan 26, historical/colonial 25, pao 24,
karen 17, textiles/embroidery 6, textiles/acheik 2 — every named subgroup is far below 100, most
images are unspecified, and verification status is not recorded there. It cannot justify a specialization.

## Verdict: no specialization meets the threshold

| Candidate specialization | Verified evidence | Verdict |
|---|---|---|
| Acheik textile / wave pattern | 2 acheik textile images in the crawl counts; no acheik subcategory or verified count in the clothing manifest | **Not sufficient — do not train** |
| Longyi / htamein only | No subcategory counts recorded in the manifest (215 generic "clothing"); verified subset is 20 total across everything | **Not sufficient — do not train** |
| Historical / Konbaung dress | historical_clothing 9 in manifest; crawl historical buckets 25 + 5, unverified | **Not sufficient — do not train** |
| Named-community dress (Shan, Karen, Pa'O, Kachin, Chin, Mon, Rakhine, Akha, Lahu, Kayah…) | Largest crawl bucket 26 (Shan), most ≤17, unspecified 287, verification unrecorded; sensitivity + review requirement also unmet | **Not sufficient — do not train; do not infer labels** |
| Thanaka | No count recorded anywhere in the manifests | **Not sufficient — do not train** |
| Bagan / pagoda architecture | 400 architecture images but 0 human-verified and no subcategory split recorded | **Not sufficient (verified) — do not train as a specialization** |
| Teak monastery / Mandalay palace | Same: no verified subcategory counts | **Not sufficient — do not train** |
| General clothing (existing) | 237 images, 20 verified | Continue as the **general** adapter only; verification debt noted below |
| General architecture (existing package) | 400 images, 0 verified | Package exists; **verify before the next training run** |

This is the honest result: splitting 20 verified clothing images (or 0 verified architecture images)
into specializations would produce memorising, mislabelled adapters and false cultural claims.
Module 6 therefore recommends **zero new specialized LoRAs at this time**.

## What unlocks specialization (in order)

1. **Verify what exists:** human-verify the 217 unverified clothing and 400 architecture records
   (image + caption + category + licence). This alone may reveal a ≥100 verified subcategory —
   or prove none exists. Add subcategories during verification (garment type, textile type,
   building type, place, period) using source metadata only.
2. **Decide the clothing licence** (CC BY-SA release vs PD/CC0/CC BY-only retrain on 81 images);
   a specialization inherits this decision.
3. **Grow the thinnest promising buckets** from permissioned sources (the garment-only,
   no-face route already used for the public dataset) toward 100 verified each — acheik textiles
   and Bagan architecture are the most distinctive MACCI signatures, but only after step 1 counts them.
4. **Re-run this analysis** with the new manifest counts; propose a specialization only for buckets
   that clear every threshold criterion, with community review for any named-community dress.
5. Until then, spend GPU quota on the general clothing matrix (`EXPERIMENT_MATRIX.md`) and on
   verification, not on narrower adapters.

## Risks if this rule is ignored

- Memorisation of a handful of source photos presented as "Myanmar tradition".
- Ethnic/religious mislabelling from inferred labels — reputational and cultural harm to MACCI.
- CC BY-SA obligations multiplied across many small adapters with no licence decision.
- Quota spent on adapters that must be discarded once verified data arrives.
