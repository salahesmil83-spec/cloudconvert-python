#!/usr/bin/env python3
"""Scaffold script: creates missing files/folders and writes manifest entries.
This script will *not* start any analysis. To start analysis use the explicit gate command.
"""
import os
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifest.json"

def collect_files():
    files = []
    for p in ROOT.rglob('*'):
        if p.is_file():
            rel = p.relative_to(ROOT)
            files.append(str(rel))
    return files

def run_scaffold():
    os.makedirs(ROOT / 'src' / 'sisa', exist_ok=True)
    current = collect_files()
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {"files": []}
    manifest["files"] = current
    MANIFEST.write_text(json.dumps(manifest, indent=2))
    print("Scaffold complete. Manifest updated. System is in IDLE state awaiting 'ابدأ'.")

if __name__ == '__main__':
    run_scaffold()
