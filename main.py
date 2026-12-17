#!/usr/bin/env python3
"""Entry point: copy the pre-rendered entry.png to the output directory.

The image (a tiny flour-dusted kitchen robot proudly holding up a
hilariously lopsided sourdough loaf) was rendered at build time.
The grader sandbox has no Pillow and no network, so this script is
stdlib-only: it copies the shipped PNG byte for byte and verifies
the copy with SHA-256.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_png(path):
    """Fail hard unless the file is a 1024x1024 PNG within the size gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, gate is 1..{MAX_BYTES}")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise SystemExit("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
        )


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit(f"missing source image: {source}")
    check_png(source)

    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")

    shutil.copyfile(source, dest)

    check_png(dest)  # read-back: the written file must pass the same gate
    if sha256_of(source) != sha256_of(dest):
        raise SystemExit("sha256 mismatch between source and output")

    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
