from pathlib import Path
from typing import List, Dict
from ..core.model import FileModel

def scan_path(root: str) -> Dict:
    p = Path(root)
    files = list(p.rglob("*"))
    summary = {"total_files": 0, "by_ext": {}}
    for f in files:
        if f.is_file():
            summary["total_files"] += 1
            ext = f.suffix.lower() or "<noext>"
            summary["by_ext"].setdefault(ext, 0)
            summary["by_ext"][ext] += 1
    return summary
