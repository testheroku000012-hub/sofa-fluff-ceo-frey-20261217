#!/usr/bin/env python3
"""Per My Last Memo: Nothing Happened.

A deadpan CEO golden retriever sits proudly in the crater of an
exploded burgundy sofa, fluff everywhere, pretending he never
touched the cushion. This program validates the shipped cartoon
and writes it byte-for-byte to /output/entry.png.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB


def load_cartoon():
    """Read cartoon.png from beside this file and validate it."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "cartoon.png")
    with open(path, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise ValueError(f"cartoon.png is {len(data)} bytes, over 1 MiB")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("cartoon.png does not start with a PNG signature")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("cartoon.png is missing its IHDR chunk")

    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"cartoon.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return data


def main():
    data = load_cartoon()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
