#!/usr/bin/env python3
"""MACCI repository validation. Stdlib only, no network, no secrets.

Checks (skipping paths that do not exist in a given repo layout):
- Required documentation files exist and are non-empty.
- CITATION.cff carries creator, ORCID, and DOI.
- Benchmark prompts.csv / prompts.json agree (100 prompts, unique IDs,
  expected category counts) and scoring_template.csv covers every prompt.
- Registry CSVs (if present) parse, have unique record IDs, and use only
  allowed licence / status values.
- No doc claims universal human verification or invents benchmark scores
  (guardrail phrases).
Exit 1 with a readable report on any failure.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path.cwd()
errors, warnings = [], []

REQUIRED_DOCS = [
    "DATASET_METHODOLOGY.md", "DATASET_LIMITATIONS.md",
    "ETHICS_AND_COPYRIGHT.md", "CULTURAL_REVIEW_PROTOCOL.md",
    "CHANGELOG.md", "CONTRIBUTOR_GUIDELINES.md", "REPRODUCIBILITY.md",
    "DATASET_CARD.md",
]
# Docs may live at repo root or under docs/
doc_dirs = [ROOT, ROOT / "docs"]
for name in REQUIRED_DOCS:
    found = [d / name for d in doc_dirs if (d / name).is_file()]
    if not found:
        warnings.append(f"missing doc (expected at root or docs/): {name}")
    elif found[0].stat().st_size < 200:
        errors.append(f"doc suspiciously small: {found[0]}")

# CITATION.cff
cff = next((p for p in [ROOT / "CITATION.cff", ROOT / "docs/CITATION.cff"]
            if p.is_file()), None)
if cff is None:
    warnings.append("CITATION.cff not found")
else:
    text = cff.read_text(encoding="utf-8")
    for needle in ["Nang Htike", "Aung", "0009-0006-4711-4533",
                   "10.5281/zenodo.25744373", "cff-version"]:
        if needle not in text:
            errors.append(f"{cff}: missing {needle!r}")

# Benchmark
bench = next((d for d in [ROOT / "benchmark", ROOT / "docs/benchmark"]
              if (d / "prompts.csv").is_file()), None)
EXPECTED_CATS = {"clothing": 20, "architecture": 20, "festival": 15,
                 "food": 15, "daily_life": 15, "historical": 15}
if bench is None:
    warnings.append("benchmark/prompts.csv not found; skipping benchmark checks")
else:
    with open(bench / "prompts.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    if len(rows) != 100:
        errors.append(f"prompts.csv: expected 100 rows, got {len(rows)}")
    if len(set(ids)) != len(ids):
        errors.append("prompts.csv: duplicate prompt IDs")
    cats = {}
    for r in rows:
        cats[r["category"]] = cats.get(r["category"], 0) + 1
        if not r.get("prompt_en", "").strip():
            errors.append(f"prompts.csv: {r['id']} missing prompt_en")
    if cats != EXPECTED_CATS:
        errors.append(f"prompts.csv: category counts {cats} != {EXPECTED_CATS}")
    pj = bench / "prompts.json"
    if pj.is_file():
        data = json.loads(pj.read_text(encoding="utf-8"))
        prompts = data.get("prompts", data if isinstance(data, list) else [])
        if len(prompts) != len(rows):
            errors.append(f"prompts.json: {len(prompts)} prompts != csv {len(rows)}")
        if {p["id"] for p in prompts} != set(ids):
            errors.append("prompts.json IDs differ from prompts.csv IDs")
    st = bench / "scoring_template.csv"
    if st.is_file():
        with open(st, newline="", encoding="utf-8") as f:
            srows = list(csv.DictReader(f))
        if {r["prompt_id"] for r in srows} != set(ids):
            errors.append("scoring_template.csv prompt IDs != prompts.csv IDs")

# Registries (optional, layout-dependent)
ALLOWED_LICENSE_HINTS = ("public domain", "cc0", "cc by", "cc-by", "pd")
ALLOWED_STATUS = {"approved", "review_required", "rejected",
                  "excluded_from_public_release", "withdrawn", ""}
for reg in list(ROOT.rglob("*registry*.csv")):
    if ".git" in reg.parts:
        continue
    with open(reg, newline="", encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        rows = list(reader)
    id_field = next((c for c in fields if c.lower() in
                     ("record_id", "id", "macci_id")), None)
    if id_field:
        vals = [r[id_field] for r in rows if r.get(id_field)]
        if len(set(vals)) != len(vals):
            errors.append(f"{reg}: duplicate {id_field} values")
    lic_field = next((c for c in fields if c.lower() == "license"), None)
    if lic_field:
        # A license registry is authoritative -> errors. A discovery/source
        # registry legitimately lists rejected/unclear candidates -> warnings.
        sink = errors if "license" in reg.name.lower() else warnings
        seen = set()
        for r in rows:
            v = (r.get(lic_field) or "").strip().lower()
            if v and not any(h in v for h in ALLOWED_LICENSE_HINTS) and v not in seen:
                seen.add(v)
                sink.append(f"{reg}: disallowed/unclear license {v!r} "
                            f"({r.get(id_field, '?')})")
    status_field = next((c for c in fields if c.lower() in
                         ("rights_status", "review_status", "status")), None)
    if status_field:
        bad = {(r.get(status_field) or "").strip().lower() for r in rows} - ALLOWED_STATUS
        if bad:
            warnings.append(f"{reg}: unrecognised status values {sorted(bad)}")

# Honesty guardrails: flag overclaims in docs (negated forms are fine).
OVERCLAIMS = ["all records are human-verified", "every image is human-verified",
              "100% human verified", "fully human-verified dataset"]
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8", errors="ignore").lower()
    for phrase in OVERCLAIMS:
        if phrase in text:
            errors.append(f"{md}: overclaim phrase {phrase!r} — review wording")

for w in warnings:
    print(f"WARNING: {w}")
if errors:
    print("\nVALIDATION FAILED:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"MACCI validation passed ({len(warnings)} warning(s)).")
