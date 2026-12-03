"""The versioned Bambu legacy catalog matches the Python DRAM definitions."""

import os
import subprocess
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
BAMBU = REPO / "src" / "ramulator" / "bambu"


def test_versioned_legacy_catalog_is_current(tmp_path):
    generated = tmp_path / "legacy_catalog.inc"
    env = dict(os.environ, PYTHONPATH=str(REPO / "python"))
    subprocess.run(
        [sys.executable, "-B", str(BAMBU / "generate_legacy_catalog.py"), str(generated)],
        check=True,
        env=env,
    )
    assert generated.read_bytes() == (BAMBU / "legacy_catalog.inc").read_bytes(), (
        "legacy_catalog.inc is stale: regenerate it with "
        "PYTHONPATH=python python3 src/ramulator/bambu/generate_legacy_catalog.py "
        "src/ramulator/bambu/legacy_catalog.inc"
    )
