#!/usr/bin/env python3
"""dirsync – minimal directory synchroniser with duplicate detection.

Usage:
    python -m dirsync <src_dir> <dst_dir>
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

def file_hash(path: Path) -> str:
    """Return SHA‑256 hex digest of *path* (read in chunks)."""
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def unique_name(dst: Path) -> Path:
    """Generate a non‑conflicting filename by appending `` (n)`` before the suffix."""
    stem = dst.stem
    suffix = dst.suffix
    parent = dst.parent
    i = 1
    while True:
        candidate = parent / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def sync(src: Path, dst: Path) -> None:
    for root, _, files in os.walk(src):
        rel_root = Path(root).relative_to(src)
        for name in files:
            src_file = Path(root) / name
            dst_file = dst / rel_root / name
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            if dst_file.exists():
                if file_hash(src_file) == file_hash(dst_file):
                    # Duplicate – skip
                    continue
                # Conflict – auto‑rename
                dst_file = unique_name(dst_file)
            shutil.copy2(src_file, dst_file)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python -m dirsync <src> <dst>')
    src_path = Path(sys.argv[1]).resolve()
    dst_path = Path(sys.argv[2]).resolve()
    if not src_path.is_dir():
        sys.exit(f'Source "{src_path}" is not a directory')
    dst_path.mkdir(parents=True, exist_ok=True)
    sync(src_path, dst_path)
    print('Sync complete.')
