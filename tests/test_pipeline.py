"""Committed-data regression: the offline pipeline reproduces the dashboard."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_raw_data_committed_and_nonempty():
    for f in (ROOT / "data" / "raw").glob("*.json"):
        assert len(json.loads(f.read_text())) > 50, f


def test_offline_pipeline_builds(tmp_path):
    out = subprocess.run(
        [sys.executable, str(ROOT / "run_pipeline.py"), "--offline"],
        capture_output=True, text=True, cwd=ROOT)
    assert out.returncode == 0, out.stderr
    html = (ROOT / "dashboard" / "index.html").read_text()
    for marker in ("GDP per capita", "Unemployment", "Italy",
                   "data:image/png;base64", "CC BY-4.0"):
        assert marker in html
    for png in (ROOT / "dashboard").glob("*.png"):
        assert png.stat().st_size > 5000, png
