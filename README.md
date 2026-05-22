# dirsync 📂

**Quick sync, zero configuration**

`dirsync` copies every file from *src* to *dst*.
- If a file already exists in *dst* with identical content, it is skipped (duplicate detection).
- If a conflict with different content occurs, the incoming file is auto‑renamed with a numeric suffix.

## Install
```bash
# Requires Python 3.9+
pip install --user git+https://github.com/yourname/dirsync.git
```

## Usage
```bash
python -m dirsync /path/to/src /path/to/dst
```

## How it works
1. Walk the source directory.
2. For each file compute a SHA‑256 hash.
3. Compare the hash with any existing file at the destination path.
4. If hashes match → skip.
5. If hashes differ → find a free name like `file (1).ext` and copy.

## License
MIT – see the LICENSE file in the repository.
