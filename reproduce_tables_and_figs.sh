#!/usr/bin/env bash
set -euo pipefail

diff -q data/figure_data.json docs/assets/figure_data.json
diff -q assets/overview.svg docs/assets/overview.svg
PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/zdefc_demo.py --mode splice >/dev/null
PYTHONDONTWRITEBYTECODE=1 python3 -B -c "import xml.etree.ElementTree as ET; [ET.parse(p) for p in ('assets/overview.svg','assets/walkthrough.svg','assets/results_frontier.svg')]"

python3 - <<'PY'
import json, pathlib
d = json.loads(pathlib.Path("data/figure_data.json").read_text())
assert sum(r["n"] for r in d["repos"]) == 100, "Lite-100 pair count mismatch"
assert sum(r["delta_vs_focc"] for r in d["repos"]) == 0, "Net delta vs File-OCC-Base must equal 0"
assert d["summary"]["ZDEFC"]["strict"] == 40 and d["summary"]["ZDEFC"]["sub"] == 35
assert d["summary"]["File-OCC-Base"]["strict"] == 40 and d["summary"]["File-OCC-Base"]["sub"] == 32
assert d["summary"]["ZDEFC-Base"]["strict"] == 36 and d["summary"]["ZDEFC-Base"]["conflicts"] == 0
print("[OK] Verified asset sync (figure_data.json + overview.svg), all 12 repositories (100 pairs), and Table 2 summary invariants!")
PY
