#!/usr/bin/env python3
"""Validate MACCI JSON/JSONL + required fields. Creator: Nang Htike Aung."""
import json,pathlib,sys
root=pathlib.Path(__file__).parent.parent; bad=[]
for p in root.rglob("*.json"):
 try: json.loads(p.read_text(encoding="utf-8"))
 except Exception as e: bad.append((str(p),str(e)))
for p in root.rglob("*.jsonl"):
 for i,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
  try:
   r=json.loads(line); assert all(k in r for k in ["record_id","dataset_id","title","rights"])
  except Exception as e: bad.append((f"{p}:{i}",str(e)))
print({"valid":not bad,"errors":bad}); sys.exit(1 if bad else 0)
