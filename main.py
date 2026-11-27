#!/usr/bin/env python3
"""Copy the bundled entry.png to /output/entry.png, verifying its SHA-256.

The image sums up the world news of Friday 27 November 2026 in one
1024x1024 page: 12 illustrated cards plus 28 one-line briefs, 40 stories
across 7 regions, all drawn programmatically at build time.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "9a21568ef8eb84bce62128dcf9b1c342787430a74ba4cd092bb8bbdd0d48f38e"
MAX_BYTES = 1048576  # competition cap: at most 1 MiB


def main() -> int:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    data = open(src, "rb").read()
    if len(data) > MAX_BYTES:
        print(f"image too large: {len(data)} > {MAX_BYTES} bytes", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"fingerprint mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    print(f"wrote {dst} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
