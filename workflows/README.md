# MACCI Workflows (CI)

Creator: **Nang Htike Aung** (ORCID https://orcid.org/0009-0006-4711-4533).

[`validate.yml`](validate.yml) is the repository validation workflow: it runs
`.github/scripts/validate_macci.py` (mirrored at
[`../tools/validate_macci.py`](../tools/validate_macci.py)) on push and pull
request.

**Token-scope note:** a previous audit found that the GitHub token available
to the MACCI automation lacks the `workflow` scope, so pushing files under
`.github/workflows/` may be rejected by the API. The workflow therefore also
lives here as `workflows/validate.yml`; to activate it, copy it to
`.github/workflows/validate.yml` with an account/token that has workflow
scope. Until then CI does not run automatically — validation is run manually
with `python tools/validate_macci.py`.

```yaml
name: MACCI validation

# Validates documentation, citation metadata, and (when present) dataset
# registries / benchmark files. Standard library only, no network, no secrets.
# Safe for forks and pull requests: read-only permissions, no pull_request_target.

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: validate-${{ github.ref }}
  cancel-in-progress: true

jobs:
  validate:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Validate MACCI docs, citation, registries, benchmark
        run: python3 .github/scripts/validate_macci.py

      - name: Check for accidental secrets in tracked text files
        run: |
          python3 - <<'PY'
          import pathlib, re, sys
          patterns = [
              r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}",
              r"hf_[A-Za-z0-9]{20,}", r"sk-[A-Za-z0-9]{20,}",
              r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
          ]
          bad = []
          for p in pathlib.Path(".").rglob("*"):
              if p.is_file() and p.suffix.lower() in {".md", ".yml", ".yaml", ".cff", ".csv", ".json", ".py", ".txt"}:
                  text = p.read_text(encoding="utf-8", errors="ignore")
                  for pat in patterns:
                      if re.search(pat, text):
                          bad.append(f"{p}: matches {pat}")
          if bad:
              print("\n".join(bad)); sys.exit(1)
          print("secret scan: clean")
          PY
```
