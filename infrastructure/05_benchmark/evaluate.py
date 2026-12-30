#!/usr/bin/env python3
"""Aggregate human ratings CSV (id,score,hallucination) — no invented scores. Creator: Nang Htike Aung."""
import csv,sys,statistics
rows=list(csv.DictReader(open(sys.argv[1],encoding="utf-8")))
scores=[float(r["score"]) for r in rows if r.get("score")]
print({"n_rated":len(scores),"mean":statistics.mean(scores) if scores else None,"hallucination_rate":(sum(r.get("hallucination")=="1" for r in rows)/len(rows) if rows else None)})
