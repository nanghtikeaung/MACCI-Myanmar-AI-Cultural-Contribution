#!/usr/bin/env python3
"""MACCI clothing audit part C: add explicit label fields, no ethnicity inference.
Derives ethnic_group/garment_type/textile_type/period/confidence/review_status
ONLY from existing source-derived metadata (classification_basis, source title,
folder, source date). Never infers ethnicity from appearance/location.
Backs up originals, writes images.csv/jsonl, license_records.csv (canonical CC
URLs only), README/DATASET_CARD/LICENSE count fixes, and the review queue CSV.
"""
import csv, json, re, shutil, collections
from pathlib import Path

BASE = Path.home() / "workspace/MACCI/myanmar-traditional-clothing"
AUDIT = Path.home() / "workspace/MACCI/audit"
BACKUP = AUDIT / "backup" / "clothing_pre_audit_2026-12-30"
BACKUP.mkdir(parents=True, exist_ok=True)
for rel in ["metadata/images.csv", "metadata/images.jsonl", "metadata/license_records.csv",
            "README.md", "DATASET_CARD.md", "LICENSE.md"]:
    src = BASE / rel
    dst = BACKUP / rel.replace("/", "__")
    if src.exists() and not dst.exists():
        shutil.copy2(src, dst)

rows = list(csv.DictReader(open(BASE / "metadata/images.csv", encoding="utf-8")))
orig_fields = list(rows[0].keys())
NEW = ["ethnic_group", "garment_type", "textile_type", "period",
       "confidence", "review_status", "audit_flags"]
fields = [f for f in orig_fields if f not in NEW] + NEW

ETHNIC_BASIS = {  # classification_basis source term -> ethnic_group (source term kept)
    "shan": "Shan", "pa-oh": "Pa-O", "karen": "Karen", "akha": "Akha",
    "kayan": "Kayan", "kachin": "Kachin", "chin": "Chin", "mon": "Mon",
    "arakanese": "Arakanese (source term)", "lahu": "Lahu",
    "rakhine": "Rakhine", "kayah": "Kayah",
}
# ethnic terms stated verbatim in source title/original_title (historical folder
# priority hid some of these); kept verbatim, never converted/inferred
TITLE_ETHNIC = [
    (r"\bshan\b", "Shan"), (r"\bkaren\b", "Karen"), (r"\bkachin\b", "Kachin"),
    (r"\bchin\b", "Chin"), (r"\bmon\b", "Mon"), (r"\bkayan\b", "Kayan"),
    (r"\bpadaung\b", "Padaung (source term)"),
    (r"\bpa-?oh\b", "Pa-O"), (r"\blahu\b", "Lahu"), (r"\bakha\b", "Akha"),
    (r"\barakanese\b", "Arakanese (source term)"), (r"\brakhines?\b", "Rakhine"),
    (r"\bkayah\b", "Kayah"), (r"\bgaungto\b", "Gaungto (source term)"),
    (r"\bkekawngdu\b", "Kekawngdu (source term)"),
]
GARMENT = [  # explicit garment words in title/original/subcategory only
    (r"\bacheik\b.*\bhtamein", "Acheik htamein"), (r"\bhtamein\b|\bhtaman", "Htamein"),
    (r"\blongyi\b", "Longyi"), (r"\bpaso\b", "Paso"), (r"\bsarong\b", "Sarong"),
    (r"\bgaung ?baung\b", "Gaung baung (headwrap)"),
    (r"\bhnyat|phanat|sandal|footwear", "Footwear"),
    (r"\btrousers\b", "Trousers"), (r"\bskirt\b", "Skirt"),
    (r"\brobe\b", "Robe"), (r"\bensemble\b", "Ensemble"),
    (r"\bcostume\b|\bdress\b|\battire\b", "Traditional dress (generic, source term)"),
]
CANON_URL = {
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
}
src_counts = collections.Counter(r["source_url"] for r in rows)
seen_source = {}

for r in rows:
    flags = []
    title_txt = (r["title"] + " " + r["original_title"]).lower()
    basis = r["classification_basis"]
    m = re.match(r"source term '(.+)'", basis)
    basis_term = m.group(1) if m else None

    # --- ethnic_group: source-stated only ---
    ethnic = "Unspecified"
    ethnic_in_title = False
    title_ethnic = None
    for pat, label in TITLE_ETHNIC:
        if re.search(pat, title_txt):
            title_ethnic, ethnic_in_title = label, True
            break
    if basis_term in ETHNIC_BASIS:
        # basis (source description/category term) wins over a title place-name
        # e.g. MACCI-000166 "Shan Hills ... Karen Hills", basis 'karen'
        ethnic = ETHNIC_BASIS[basis_term]
        if title_ethnic is None:
            flags.append("ethnic_term_not_in_title_verify_source_description_or_category")
        elif title_ethnic != ethnic and not re.search(
                r"\b" + re.escape(basis_term) + r"s?\b", title_txt):
            flags.append(f"ethnic_title_vs_basis_mismatch:title={title_ethnic},basis={ethnic}")
    elif title_ethnic:
        ethnic = title_ethnic
    if r["subset_folder"] == "images/kayah" and basis_term == "kayan":
        flags.append("kayan_filed_under_kayah_folder_terminology_review")
    if "(source term)" in ethnic:
        flags.append("historical_or_exonym_source_term_terminology_review")
    if ethnic != "Unspecified" and not r["subset_folder"].startswith("images/"):
        flags.append("ethnic_stated_in_source_title_but_folder_priority_historical_or_textiles")
    r["ethnic_group"] = ethnic

    # --- garment_type ---
    garment = "Unspecified"
    gtxt = title_txt + " " + r["subcategory"].replace("_", " ")
    for pat, label in GARMENT:
        if re.search(pat, gtxt):
            garment = label
            break
    r["garment_type"] = garment
    if "thanaka" in title_txt and garment == "Unspecified":
        flags.append("thanaka_reference_no_garment_named_in_source_title")

    # --- textile_type ---
    textile = "Unspecified"
    if basis_term in ("acheik", "silk", "embroidery", "embroidered", "weaving"):
        textile = {"embroidered": "Embroidery"}.get(basis_term, basis_term.title())
    elif r["subset_folder"].startswith("textiles/"):
        textile = r["subset_folder"].split("/")[1].title()
    elif "acheik" in title_txt:
        textile = "Acheik"
    elif re.search(r"\bsilk\b", title_txt):
        textile = "Silk"
    elif "weaving" in title_txt:
        textile = "Weaving"
    r["textile_type"] = textile

    # --- period: folder + source date; date wins on conflict, folder not moved ---
    ym = re.search(r"\b(1[5-9]\d\d|20[0-2]\d)\b", r["publication_date"])
    year = int(ym.group(1)) if ym else None
    period = "Unspecified"
    if r["subset_folder"] == "historical/konbaung":
        period = "Konbaung"
        if year and year > 1885:
            period = "Colonial (by source date)"
            flags.append(f"folder_period_mismatch:konbaung_folder_but_source_date_{year}_after_1885")
    elif r["subset_folder"] == "historical/colonial":
        period = "Colonial"
        if year and year >= 1948:
            period = f"Post-1948 (source date {year})"
            flags.append(f"folder_period_mismatch:colonial_folder_but_source_date_{year}_not_pre_1948")
        elif year and year < 1824:
            period = f"Pre-colonial (source date {year})"
            flags.append(f"folder_period_mismatch:colonial_folder_but_source_date_{year}_pre_colonial")
    r["period"] = period

    # --- licence URL: canonical CC URL is deterministic from licence name ---
    if r["license_url"] in ("", "UNKNOWN"):
        if r["license"] in CANON_URL:
            r["license_url"] = CANON_URL[r["license"]]
            flags.append("license_url_filled_canonical_from_license_name_audit_2026-12-30")
        else:
            flags.append("license_url_missing_public_domain_basis_to_verify_on_source_page")
    if not r["creator"].strip() or r["creator"] == "UNKNOWN":
        flags.append("creator_unknown_or_blank")
    if "စက်ဖြင့်ရေးသားထားသော" in r["caption_my"]:
        flags.append("caption_my_machine_draft_marker_present")

    # --- duplicate source (same source_url, different file/resolution) ---
    if src_counts[r["source_url"]] > 1:
        if r["source_url"] in seen_source:
            flags.append(f"duplicate_source_url_of:{seen_source[r['source_url']]}")
        else:
            seen_source[r["source_url"]] = r["record_id"]
            flags.append("duplicate_source_url_first_copy")

    # --- confidence + review_status ---
    conflict = any(f.startswith(("folder_period_mismatch", "kayan_filed",
                                  "ethnic_term_not_in_title",
                                  "ethnic_title_vs_basis")) for f in flags) or \
        ethnic.startswith(("Padaung", "Gaungto", "Kekawngdu"))
    labelled = ethnic != "Unspecified" or textile != "Unspecified" or period != "Unspecified"
    if conflict:
        review = "Pending Cultural Review"
    elif r["human_verified"] == "True":
        review = "Verified"
    elif labelled:
        review = "Probable"
    else:
        review = "Unspecified"
    r["review_status"] = review
    if review == "Verified":
        conf = "High"
    elif conflict:
        conf = "Low"
    elif ethnic_in_title or (labelled and basis_term):
        conf = "Medium"
    elif labelled:
        conf = "Medium"
    else:
        conf = "Unspecified"
    r["confidence"] = conf
    r["audit_flags"] = ";".join(flags)

# write images.csv / .jsonl
with open(BASE / "metadata/images.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
with open(BASE / "metadata/images.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        o = {}
        for k in fields:
            v = r[k]
            if k in ("downloaded_width", "downloaded_height"):
                v = int(v)
            elif k == "human_verified":
                v = (v == "True")
            o[k] = v
        f.write(json.dumps(o, ensure_ascii=False) + "\n")

# license_records.csv: sync canonical URLs only
lic = list(csv.DictReader(open(BASE / "metadata/license_records.csv", encoding="utf-8")))
by_id = {r["record_id"]: r for r in rows}
for lr in lic:
    if lr["license_url"] in ("", "UNKNOWN") and lr["license"] in CANON_URL:
        lr["license_url"] = CANON_URL[lr["license"]]
with open(BASE / "metadata/license_records.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(lic[0].keys())); w.writeheader(); w.writerows(lic)

# human review queue: ethnic Unspecified OR review Unspecified/Pending
queue = []
for r in rows:
    if r["review_status"] != "Verified" and (r["ethnic_group"] == "Unspecified" or r["review_status"] in ("Unspecified", "Pending Cultural Review")):
        if r["review_status"] == "Pending Cultural Review":
            reason, prio = "Label conflict / terminology / unverifiable basis — cultural review", 1
        elif r["subset_folder"] == "images/unspecified":
            reason, prio = "No ethnic/textile/era term in source metadata — confirm Unspecified or supply source-stated label (do not infer from appearance)", 2
        else:
            reason, prio = "Ethnic group not stated in source (textile/period label only) — confirm Unspecified", 3
        queue.append({
            "priority": prio, "record_id": r["record_id"], "subset_path": r["subset_path"],
            "title": r["title"], "original_title": r["original_title"],
            "ethnic_group": r["ethnic_group"], "garment_type": r["garment_type"],
            "textile_type": r["textile_type"], "period": r["period"],
            "license": r["license"], "confidence": r["confidence"],
            "review_status": r["review_status"], "audit_flags": r["audit_flags"],
            "source_url": r["source_url"], "review_reason": reason,
            "reviewer_decision": "", "reviewer_notes": "",
        })
queue.sort(key=lambda q: (q["priority"], q["record_id"]))
qpath = AUDIT / "CLOTHING_HUMAN_REVIEW_QUEUE.csv"
with open(qpath, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(queue[0].keys())); w.writeheader(); w.writerows(queue)

stats = {k: dict(collections.Counter(r[k] for r in rows)) for k in
         ["ethnic_group", "garment_type", "textile_type", "period", "confidence",
          "review_status", "license", "subset_folder"]}
stats["queue_rows"] = len(queue)
stats["queue_by_priority"] = dict(collections.Counter(q["priority"] for q in queue))
stats["flags"] = dict(collections.Counter(
    fl.split(":")[0] for r in rows for fl in r["audit_flags"].split(";") if fl))
print(json.dumps(stats, indent=1, ensure_ascii=False))
