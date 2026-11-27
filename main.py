#!/usr/bin/env python3
"""World news in one image, 27 Nov 2026 — make.fun news-image-20261127.

Copies the pre-rendered entry image (entry.png, next to this file)
to /output/entry.png. Pure Python standard library, no network access,
fully deterministic: every run produces byte-identical output.
"""

import hashlib
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT_DIR / "entry.png"
EXPECTED_SHA256 = "6bd69ba1f82edb7a76eba211de089158628303d52c6183c15c9f745552f95bb6"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"entry image not found: {SOURCE}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    if sha256_of(DESTINATION) != EXPECTED_SHA256:
        raise RuntimeError("output hash mismatch: entry.png was modified")
    # Determinism check: the copy is byte-for-byte identical to the source,
    # so repeated runs always produce the same /output/entry.png.
    if sha256_of(SOURCE) != sha256_of(DESTINATION):
        raise RuntimeError("source and output differ after copy")
    print(f"Wrote {DESTINATION} ({DESTINATION.stat().st_size} bytes)")
    print(f"sha256: {EXPECTED_SHA256}")


if __name__ == "__main__":
    main()
