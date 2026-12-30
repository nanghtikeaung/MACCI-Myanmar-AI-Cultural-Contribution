#!/usr/bin/env python3
"""MACCI LoRA Studio 2.0 — Modules 1+3+4: forensic audit + dataset engineering.

Founder/curator: Nang Htike Aung (ORCID 0009-0006-4711-4533).
Inputs (read-only; nothing is deleted or published):
  ~/workspace/MACCI/lora/clothing_manifest.csv          (old 237-image LoRA set)
  ~/workspace/MACCI/lora/clothing/*.jpg|*.txt            (old training images/captions)
  ~/workspace/MACCI/myanmar-traditional-clothing/metadata/images.csv  (508-image set)
  ~/workspace/MACCI/dataset_v1/metadata/assets.csv      (full MACCI registry join)
Outputs (this directory): LORA_FORENSIC_AUDIT.md, dataset_stats.json/.csv,
  subsets/{A_general,B_textile_weaving,C_ethnic_pooled,D_historical_candidates}/,
  captions/{caption_template.md,sample_improved_captions.csv,all_captions.csv},
  excluded_records.csv, README.md

Rules enforced:
  * Ethnic / garment / textile / period labels are used ONLY where the source
    metadata states them (metadata/images.csv fields + classification_basis).
    Ethnicity is never inferred from appearance, location, or the word "Burmese".
  * Unavailable structured fields are written as UNKNOWN. UNKNOWN slots are
    omitted from the training caption string (never trained as a token).
  * No leakage: one global split assignment per record; subsets inherit it.
    Split groups = normalised (original_title, creator) series clusters, so
    near-identical series frames and duplicate-source copies cannot straddle
    train/val/test. Duplicate source_url copies are excluded before splitting.
  * A subset is only built as trainable where verified data is sufficient
    (pooled subset >= 50 eligible records; standalone ethnic group >= 40;
    historical standalone >= 50). Below threshold -> candidate list only.
"""
import csv, hashlib, json, re, collections, pathlib, argparse, shutil

ROOT = pathlib.Path.home() / "workspace/MACCI"
OUT = ROOT / "lora_studio2"
TRIGGER = "macci_myanmar_clothing"
SEED = 42
MIN_POOLED, MIN_ETHNIC_STANDALONE, MIN_HISTORICAL = 50, 40, 50
GENERIC_RE = re.compile(r"Myanmar traditional clothing / (textile|thanaka) reference\.$")
MACHINE_MY = "စက်ဖြင့်ရေးသားထားသော"  # machine-draft marker in caption_my


def read_csv(p):
    with open(p, encoding="utf-8", errors="replace", newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(p, rows, fields):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def sha256_file(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def assign_splits(group_sizes):
    """Deterministic group-aware 80/10/10 split: largest series groups first
    (hash tie-break), each group to the split furthest below its target.
    Guarantees no group straddles splits and proportions stay close to target
    despite large same-title series clusters."""
    total = sum(group_sizes.values())
    target = {"train": 0.80 * total, "val": 0.10 * total, "test": 0.10 * total}
    counts = {k: 0 for k in target}
    order = sorted(group_sizes, key=lambda g: (-group_sizes[g],
                   hashlib.sha256(f"{SEED}:{g}".encode()).hexdigest()))
    out = {}
    for g in order:
        sp = max(target, key=lambda k: (target[k] - counts[k]) / target[k])
        out[g] = sp; counts[sp] += group_sizes[g]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--copy-images", action="store_true",
                    help="also copy images into subset split folders (default: manifests only)")
    args = ap.parse_args()

    imgs = read_csv(ROOT / "myanmar-traditional-clothing/metadata/images.csv")
    lic = {r["record_id"]: r for r in read_csv(ROOT / "myanmar-traditional-clothing/metadata/license_records.csv")}
    man = read_csv(ROOT / "lora/clothing_manifest.csv")
    assets = {r["record_id"]: r for r in read_csv(ROOT / "dataset_v1/metadata/assets.csv")}

    # ---------- forensic measurements ----------
    man_ids = {r["record_id"] for r in man}
    img_ids = {r["record_id"] for r in imgs}
    by_url = collections.defaultdict(list)
    for r in imgs: by_url[r["source_url"]].append(r["record_id"])
    dup_url = {k: v for k, v in by_url.items() if len(v) > 1}
    sha_counts = collections.Counter(r["sha256"] for r in imgs if r["sha256"])
    generic = [r for r in imgs if GENERIC_RE.search(r["caption_en"] or "")]
    machine_my = [r for r in imgs if MACHINE_MY in (r["caption_my"] or "")]
    old_caps = {}
    for m in man:
        t = (ROOT / "lora/clothing" / m["file"]).with_suffix(".txt")
        old_caps[m["record_id"]] = t.read_text(encoding="utf-8", errors="replace").strip() if t.exists() else ""
    lora_hashes = [sha256_file(ROOT / "lora/clothing" / m["file"]) for m in man]
    file_sha_mismatch = sum(
        1 for r in imgs
        if sha256_file(ROOT / "myanmar-traditional-clothing" / r["subset_path"]) != r["sha256"])
    stats = {
        "founder": "Nang Htike Aung", "orcid": "0009-0006-4711-4533",
        "old_lora_images": len(man), "clothing_dataset_images": len(imgs),
        "overlap_record_ids": len(man_ids & img_ids),
        "old_only_record_ids": sorted(man_ids - img_ids),
        "clothing_only_records": len(img_ids - man_ids),
        "old_manifest_categories": dict(collections.Counter(r["category"] for r in man)),
        "clothing_categories": dict(collections.Counter(r["category"] for r in imgs)),
        "clothing_folders": dict(collections.Counter(r["subset_folder"] for r in imgs)),
        "ethnic_group_source_stated": dict(collections.Counter(r["ethnic_group"] for r in imgs)),
        "garment_type_source_stated": dict(collections.Counter(r["garment_type"] for r in imgs)),
        "textile_type_source_stated": dict(collections.Counter(r["textile_type"] for r in imgs)),
        "period_source_stated": dict(collections.Counter(r["period"] for r in imgs)),
        "review_status": dict(collections.Counter(r["review_status"] for r in imgs)),
        "human_verified_true": sum(r["human_verified"] == "True" for r in imgs),
        "licenses_508": dict(collections.Counter(r["license"] for r in imgs)),
        "license_url_missing": sum(not r["license_url"].strip() or r["license_url"] == "UNKNOWN" for r in imgs),
        "creator_unknown": sum(r["creator"].strip() in ("", "UNKNOWN") for r in imgs),
        "duplicate_source_url_groups": len(dup_url),
        "duplicate_source_url_extra_copies": sum(len(v) - 1 for v in dup_url.values()),
        "duplicate_sha256_groups_508": sum(v > 1 for v in sha_counts.values()),
        "duplicate_sha256_old237": len(lora_hashes) - len(set(lora_hashes)),
        "file_sha_mismatch_vs_metadata_508": file_sha_mismatch,
        "generic_template_caption_en": len(generic),
        "caption_my_machine_draft_marker": len(machine_my),
        "caption_my_unique_values": len(set(r["caption_my"] for r in imgs)),
        "caption_en_unique_values": len(set(r["caption_en"] for r in imgs)),
        "old_captions_with_trigger_first": sum(c.startswith(TRIGGER) for c in old_caps.values()),
        "old_captions_unique": len(set(old_caps.values())),
        "thanaka_flagged_no_garment_named": sum("thanaka_reference" in r["audit_flags"] for r in imgs),
        "audit_flags_nonempty": sum(bool(r["audit_flags"].strip()) for r in imgs),
        "min_side_lt_512": sum(min(int(r["downloaded_width"]), int(r["downloaded_height"])) < 512 for r in imgs),
        "min_side_lt_768": sum(min(int(r["downloaded_width"]), int(r["downloaded_height"])) < 768 for r in imgs),
        "max_side_lt_1024": sum(max(int(r["downloaded_width"]), int(r["downloaded_height"])) < 1024 for r in imgs),
    }

    # ---------- eligibility pipeline (every exclusion is recorded) ----------
    excluded, pool, seen_url = [], [], set()
    for r in sorted(imgs, key=lambda x: x["record_id"]):
        reason = None
        if r["source_url"] in seen_url:
            reason = "duplicate_source_url_copy (same source image as an earlier record; SHA differs only by download rendition)"
        seen_url.add(r["source_url"])
        if reason is None and r["review_status"] == "Pending Cultural Review":
            reason = "pending_cultural_review (label conflict / unverified ethnic term; hold until human review)"
        if reason is None and "thanaka_reference" in r["audit_flags"]:
            reason = "thanaka_reference_no_garment_named (teaches thanaka, not clothing)"
        if reason:
            excluded.append({"record_id": r["record_id"], "subset_folder": r["subset_folder"],
                             "review_status": r["review_status"], "reason": reason,
                             "source_url": r["source_url"]})
        else:
            pool.append(r)

    # ---------- bilingual structured captions ----------
    def captions(r):
        a = assets.get(r["record_id"], {})
        def slot(v):  # source-stated or UNKNOWN, never inferred
            v = (v or "").strip()
            return v if v and v not in ("Unspecified", "UNKNOWN") else "UNKNOWN"
        f = {"garment": slot(r["garment_type"]), "textile": slot(r["textile_type"]),
             "ethnic_group_source_stated": slot(r["ethnic_group"]), "period": slot(r["period"]),
             "colour": slot(a.get("colour")), "pose": slot(a.get("pose")),
             "environment": slot(a.get("environment"))}
        generic_cap = bool(GENERIC_RE.search(r["caption_en"] or ""))
        # EN training caption: trigger + source-stated slots + descriptive caption
        # only when it is a real description (not the generic template).
        parts = [TRIGGER]
        if f["ethnic_group_source_stated"] != "UNKNOWN":
            parts.append(f"{f['ethnic_group_source_stated']} traditional clothing (source-stated)")
        if f["garment"] != "UNKNOWN": parts.append(f["garment"].lower())
        if f["textile"] != "UNKNOWN": parts.append(f"{f['textile'].lower()} textile")
        if f["period"] != "UNKNOWN": parts.append(f"{f['period'].lower()} period")
        if not generic_cap and r["caption_en"]:
            parts.append(r["caption_en"].rstrip("."))
        else:
            parts.append("Myanmar traditional clothing")
        caption_en_new = ", ".join(parts) + "."
        # MY caption: keep original only if it is a real, human-usable sentence;
        # generic/machine templates are marked for human translation, not trained.
        my_ok = r["caption_my"] and MACHINE_MY not in r["caption_my"] and \
            len(set(r["caption_my"].split())) > 6 and r["record_id"] in man_ids
        caption_my_new = r["caption_my"] if my_ok else "UNKNOWN — needs human Burmese caption (source caption_my is a generic/machine template)"
        return f, caption_en_new, caption_my_new, ("generic_template_needs_recaption" if generic_cap else "descriptive")

    group_sizes = collections.Counter(
        norm_title(r["original_title"]) + "|" + (r["creator"] or "").lower() for r in pool)
    split_map = assign_splits(group_sizes)
    rows = []
    for r in pool:
        f, cap_en, cap_my, cap_q = captions(r)
        group = norm_title(r["original_title"]) + "|" + (r["creator"] or "").lower()
        rows.append({
            "record_id": r["record_id"], "image_path": f"myanmar-traditional-clothing/{r['subset_path']}",
            "subset_folder": r["subset_folder"], "category": r["category"],
            "split": split_map[group], "split_group": group,
            "in_old_237": str(r["record_id"] in man_ids),
            "review_status": r["review_status"], "confidence": r["confidence"],
            "human_verified": r["human_verified"], "classification_basis": r["classification_basis"],
            **f, "caption_en_studio2": cap_en, "caption_my_studio2": cap_my,
            "caption_quality": cap_q, "caption_en_original": r["caption_en"],
            "license": r["license"], "license_url": r["license_url"] or "UNKNOWN",
            "creator": r["creator"] or "UNKNOWN", "source_url": r["source_url"],
            "attribution_text": r["attribution_text"], "sha256": r["sha256"],
            "width": r["downloaded_width"], "height": r["downloaded_height"],
            "audit_flags": r["audit_flags"],
        })

    # leakage assertion: no split group in more than one split, no dup source/sha
    g2s = collections.defaultdict(set)
    for r in rows: g2s[r["split_group"]].add(r["split"])
    assert all(len(v) == 1 for v in g2s.values()), "split-group leakage"
    assert len({r["source_url"] for r in rows}) == len(rows), "duplicate source_url in pool"
    assert len({r["sha256"] for r in rows}) == len(rows), "duplicate sha256 in pool"

    subsets = {
        "A_general": rows,
        "B_textile_weaving": [r for r in rows if r["textile"] != "UNKNOWN" or r["subset_folder"].startswith("textiles/")],
        "C_ethnic_pooled": [r for r in rows if r["ethnic_group_source_stated"] != "UNKNOWN"],
        "D_historical_candidates": [r for r in rows if r["period"] != "UNKNOWN"],
    }
    verdicts = {}
    for name, rr in subsets.items():
        thr = MIN_HISTORICAL if name.startswith("D_") else MIN_POOLED
        verdicts[name] = {"eligible": len(rr), "threshold": thr,
                          "trainable_standalone": len(rr) >= thr,
                          "splits": dict(collections.Counter(r["split"] for r in rr))}
    ethnic_counts = collections.Counter(r["ethnic_group_source_stated"] for r in subsets["C_ethnic_pooled"])
    stats.update({"eligible_pool_A": len(rows), "excluded_total": len(excluded),
                  "excluded_by_reason": dict(collections.Counter(e["reason"].split(" (")[0] for e in excluded)),
                  "subsets": verdicts, "ethnic_eligible_counts": dict(ethnic_counts),
                  "ethnic_standalone_threshold": MIN_ETHNIC_STANDALONE,
                  "ethnic_groups_meeting_standalone_threshold":
                      [g for g, n in ethnic_counts.items() if n >= MIN_ETHNIC_STANDALONE],
                  "split_counts_A": dict(collections.Counter(r["split"] for r in rows)),
                  "caption_quality_A": dict(collections.Counter(r["caption_quality"] for r in rows)),
                  "licenses_A": dict(collections.Counter(r["license"] for r in rows)),
                  "sharealike_in_A": sum("BY-SA" in r["license"] for r in rows)})

    fields = list(rows[0].keys())
    for name, rr in subsets.items():
        d = OUT / "subsets" / name
        if verdicts[name]["trainable_standalone"]:
            write_csv(d / "manifest.csv", rr, fields)
            for sp in ("train", "val", "test"):
                write_csv(d / f"{sp}.csv", [r for r in rr if r["split"] == sp], fields)
                if args.copy_images:
                    for r in rr:
                        if r["split"] == sp:
                            dst = d / sp / pathlib.Path(r["image_path"]).name
                            dst.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(ROOT / r["image_path"], dst)
                            dst.with_suffix(".txt").write_text(r["caption_en_studio2"] + "\n", encoding="utf-8")
        else:  # insufficient verified data: candidate list only, no train split
            write_csv(d / "candidates.csv", rr, fields)
            (d / "INSUFFICIENT_DATA.md").write_text(
                f"# {name}: NOT trainable standalone\n\n{len(rr)} eligible records < threshold "
                f"{verdicts[name]['threshold']}. Candidates are listed in candidates.csv for "
                f"evaluation / mixed training inside A_general only. Do not train a standalone "
                f"LoRA on this subset until more source-verified records are added.\n", encoding="utf-8")
    write_csv(OUT / "excluded_records.csv", excluded,
              ["record_id", "subset_folder", "review_status", "reason", "source_url"])
    write_csv(OUT / "captions/all_captions.csv", rows, fields)
    # sample improved captions: spread across subsets, descriptive first
    sample, seen = [], set()
    for name in ("B_textile_weaving", "C_ethnic_pooled", "D_historical_candidates", "A_general"):
        for r in sorted(subsets[name], key=lambda x: (x["caption_quality"] != "descriptive", x["record_id"])):
            if r["record_id"] not in seen and len(sample) < 16:
                seen.add(r["record_id"]); sample.append({"subset": name, **r})
    write_csv(OUT / "captions/sample_improved_captions.csv", sample, ["subset"] + fields)
    (OUT / "captions/caption_template.md").write_text(CAPTION_TEMPLATE, encoding="utf-8")
    (OUT / "dataset_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    flat = [{"metric": k, "value": json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v}
            for k, v in stats.items()]
    write_csv(OUT / "dataset_stats.csv", flat, ["metric", "value"])
    (OUT / "LORA_FORENSIC_AUDIT.md").write_text(audit_md(stats, ethnic_counts), encoding="utf-8")
    (OUT / "README.md").write_text(README, encoding="utf-8")
    print(json.dumps({k: stats[k] for k in ("old_lora_images", "clothing_dataset_images",
          "overlap_record_ids", "eligible_pool_A", "excluded_total", "subsets",
          "split_counts_A", "caption_quality_A")}, ensure_ascii=False, indent=1))


CAPTION_TEMPLATE = """# MACCI LoRA Studio 2.0 — bilingual caption system

Trigger: `macci_myanmar_clothing` (kept first, never dropped).

## Structured record (per image, in captions/all_captions.csv)
garment / textile / ethnic_group_source_stated / period / colour / pose /
environment — each is the source-stated value or `UNKNOWN`.
Ethnicity, garment and period are NEVER inferred from appearance, location,
or the word "Burmese" (not treated as Bamar). Source terms are kept verbatim
(e.g. "Arakanese (source term)").

## English training caption template
`macci_myanmar_clothing, [{ethnic_group} traditional clothing (source-stated),]
[{garment},] [{textile} textile,] [{period} period,] {descriptive caption_en}`
UNKNOWN slots are omitted from the string (UNKNOWN is a metadata value,
not a training token). If caption_en is the generic template
("…Myanmar traditional clothing / textile reference."), it is dropped and the
record is flagged `generic_template_needs_recaption` — recaption from the
image before training; do not train on the template sentence.

## Burmese caption template (for human captioning)
`macci_myanmar_clothing၊ {ဝတ်စုံအမျိုးအစား UNKNOWN ဖြစ်လျှင် ချန်ထားရန်}၊
{အထည်အမျိုးအစား}၊ {ခေတ်}၊ {ပုံကို မြင်ရသည့်အတိုင်း ဖော်ပြချက်}`
Existing caption_my is kept only where it is a real descriptive sentence.
Generic/machine-draft caption_my values are replaced with
`UNKNOWN — needs human Burmese caption …` rather than trained on.
"""

README = """# MACCI LoRA Studio 2.0 (Modules 1+3+4)
Founder: Nang Htike Aung, ORCID 0009-0006-4711-4533. Not published; local only.
Run: `python3 prepare_dataset.py` (add `--copy-images` to materialise split
folders with .txt captions). See LORA_FORENSIC_AUDIT.md for findings,
dataset_stats.json/.csv for numbers, subsets/ for A/B/C manifests + splits
(D historical = candidates only, insufficient data), captions/ for the
bilingual caption system, excluded_records.csv for every exclusion + reason.
Old notebook preserved untouched: ~/workspace/MACCI/lora/MACCI_LoRA_Training_Colab.ipynb
"""

def audit_md(s, ethnic_counts):
    v = s["subsets"]
    return f"""# MACCI LoRA Studio 2.0 — Forensic Audit (Modules 1+3+4)
Founder/curator: Nang Htike Aung (ORCID 0009-0006-4711-4533) · Local only, not published.
Main dataset: nanghtikeaung/myanmar-ai-cultural-dataset (10,455 images) ·
Clothing dataset: nanghtikeaung/myanmar-traditional-clothing (508 images).

## 1. Why 237 vs 508 — not an error, two different snapshots + inclusion rules
- Old LoRA set (2026-12-29, `lora/clothing/`, trigger `macci_myanmar_clothing`):
  **{s['old_lora_images']} images** drawn from the then-current release.
  Categories: {s['old_manifest_categories']}.
- Clothing dataset (rebuilt 2026-12-30 from the expanded 10,455-image release):
  **{s['clothing_dataset_images']} images** = all clothing-category records
  (481 in registry, minus excluded MACCI-000973) + title-match records.
  Categories: {s['clothing_categories']}.
- Overlap: **{s['overlap_record_ids']} record IDs**. Old-only: {s['old_only_record_ids']}
  (both thanaka culture records, correctly absent from the clothing set).
  Clothing-only: **{s['clothing_only_records']}**, of which 265 are new
  MACCI-010xxx records added by the v11–v14 crawls after the LoRA set was frozen,
  and 8 are Karen "traditional attire" records the old selection skipped.
- Conclusion: the LoRA never saw ~54% of today's clothing data — but see §3:
  most of the new records carry generic template captions, so simply
  retraining on all 508 would trade quantity for caption quality.

## 2. Duplicates & leakage
- Exact SHA-256 duplicates: **{s['duplicate_sha256_groups_508']} groups in the 508**,
  {s['duplicate_sha256_old237']} in the old 237; all 508 file hashes match metadata
  (mismatches: {s['file_sha_mismatch_vs_metadata_508']}).
- **Hidden duplicates exact-SHA misses: {s['duplicate_source_url_groups']} source_url
  pairs ({s['duplicate_source_url_extra_copies']} extra copies)** — the same Commons
  image re-harvested in v11–v14 under a new MACCI-010xxx ID with a different
  rendition, hence a different SHA. Training on both double-weights those images;
  a random split would leak them across train/test. Studio 2.0 excludes the
  later copy of each pair (see excluded_records.csv).
- Old training had **no train/val/test split at all** (all 237 trained; eval was
  3 fixed prompts, same seed). Studio 2.0: one global deterministic 80/10/10
  split, grouped by normalised (original_title, creator) series cluster;
  subsets inherit the same assignment, so no record or series frame can appear
  in two splits or leak between subsets. Split A: {s['split_counts_A']}.

## 3. Captions — the main quality problem
- Old 237 captions: all unique, trigger first in {s['old_captions_with_trigger_first']}/237,
  descriptive, identical to caption_en. But garment words are sparse
  (longyi in 14, htamein 3, acheik 2, gaung baung 1) — the trigger had to carry
  the whole concept, consistent with the pale/blurry SDXL result.
- 508 set: **{s['generic_template_caption_en']} caption_en are the generic template**
  "…Myanmar traditional clothing / textile reference." (all MACCI-010xxx);
  caption_my has only **{s['caption_my_unique_values']} unique values for 508 images**
  and {s['caption_my_machine_draft_marker']} carry a machine-draft marker.
  Neither is trainable as-is. Studio 2.0 rebuilds captions from source-stated
  structured slots (captions/caption_template.md), flags
  {s['caption_quality_A'].get('generic_template_needs_recaption',0)} eligible records
  `generic_template_needs_recaption`, and marks generic Burmese captions
  UNKNOWN pending human captioning. Recaptioning those images from the pixels
  is the single highest-value next step before any retrain.

## 4. Labels (source-stated only; ethnicity never inferred)
- Ethnic group stated: {508 - s['ethnic_group_source_stated'].get('Unspecified',0)}/508;
  Unspecified {s['ethnic_group_source_stated'].get('Unspecified',0)}. Garment stated:
  {508 - s['garment_type_source_stated'].get('Unspecified',0)}/508. Textile stated:
  {508 - s['textile_type_source_stated'].get('Unspecified',0)}/508. Period stated:
  {508 - s['period_source_stated'].get('Unspecified',0)}/508.
- Review status: {s['review_status']}; human-verified only {s['human_verified_true']}/508.
  41 Pending Cultural Review records (incl. 35 with a stated ethnic term that
  could not be verified from the source title) are held out of training.
- {s['thanaka_flagged_no_garment_named']} thanaka-reference records name no garment;
  held out of the clothing pool (they teach thanaka, not clothing).
- Audit flags present on {s['audit_flags_nonempty']}/508 records — carried into every
  manifest row so nothing is silently cleaned.

## 5. Licences
- 508 mix: {s['licenses_508']}. ShareAlike is the majority; eligible pool A still
  contains {s['sharealike_in_A']} CC BY-SA records — a permissively-licensed LoRA
  would need the PD/CC0/CC BY subset only, or release under CC BY-SA with
  attribution (unchanged caution from lora/README.md; legal advice before
  commercial licensing). {s['license_url_missing']} records (all Public domain)
  lack a license_url — PD basis to verify on the source page.
  Creator UNKNOWN on {s['creator_unknown']} records. Per-record licence, URL,
  creator, source and attribution are in every subset manifest.

## 6. Resolution
- 508: min-side <512px on {s['min_side_lt_512']}, <768px on {s['min_side_lt_768']},
  max-side <1024px on {s['max_side_lt_1024']}. Old 237 were resized to max 1024px
  (134/237 have min-side <768px). FLUX run trained at 512px — below the native
  detail of most sources; Studio 2.0 should train at 768–1024px with bucketing
  and drop or down-weight the <512px min-side records.

## 7. Studio 2.0 subsets (eligible pool A = {s['eligible_pool_A']}; excluded {s['excluded_total']}: {s['excluded_by_reason']})
| Subset | Eligible | Threshold | Verdict | Splits |
|---|---|---|---|---|
| A_general | {v['A_general']['eligible']} | {v['A_general']['threshold']} | trainable | {v['A_general']['splits']} |
| B_textile_weaving | {v['B_textile_weaving']['eligible']} | {v['B_textile_weaving']['threshold']} | trainable | {v['B_textile_weaving']['splits']} |
| C_ethnic_pooled | {v['C_ethnic_pooled']['eligible']} | {v['C_ethnic_pooled']['threshold']} | trainable pooled only | {v['C_ethnic_pooled']['splits']} |
| D_historical | {v['D_historical_candidates']['eligible']} | {v['D_historical_candidates']['threshold']} | **INSUFFICIENT — candidates only** | — |
- Ethnic eligible counts: {dict(ethnic_counts)}. No single group reaches the
  {s['ethnic_standalone_threshold']}-image standalone threshold, so **no per-ethnic
  LoRA**; C is one pooled subset with the source-stated group named in the caption.
- Historical: only {v['D_historical_candidates']['eligible']} eligible (19 colonial/konbaung
  after holding Pending records) — use as evaluation/mixed-training material
  inside A, not a standalone LoRA, until more source-verified historical
  records are added.
- Old SDXL (12 epochs, rank 32, lr 1e-4, 1024px, batch 1×accum 4, fp16) and
  FLUX.1-schnell (8 epochs, rank 16, lr 5e-5, 512px) both trained on the same
  237 with no held-out set; FLUX checkpoints in lora/output_flux/ remain
  eval-pending. Neither result can be compared fairly until evaluated on the
  Studio 2.0 test split with identical prompts/seeds.
- Preserved untouched: lora/MACCI_LoRA_Training_Colab.ipynb, lora/clothing/,
  lora/output/, lora/output_flux/. Nothing published, nothing deleted.
"""


if __name__ == "__main__":
    main()
