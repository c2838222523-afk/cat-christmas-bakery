"""Write the cat Christmas bakery picture to /output/entry.png.

The picture is a warm storybook scene: an orange tabby in a baker's apron
and Santa hat, caught mid-shift in a closed Christmas bakery at midnight.
This script validates the bundled PNG against the contest limits
(at most 1 MiB and at most 1024x1024) before copying it to /output.
"""
import os
import shutil
import struct

MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert header[12:16] == b"IHDR", "entry.png has no IHDR chunk"
    return struct.unpack(">II", header[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = os.path.getsize(src)
    assert 10_000 < size <= MAX_BYTES, f"entry.png is {size} bytes"
    width, height = png_size(src)
    assert width <= MAX_SIDE and height <= MAX_SIDE, f"entry.png is {width}x{height}"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
