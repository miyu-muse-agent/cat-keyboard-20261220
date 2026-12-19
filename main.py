"""Write the cat-on-the-keyboard picture to /output/entry.png.

The picture ships beside this file as entry.png: a chubby orange tabby
sitting squarely on a keyboard at night, one paw still planted on the
keys, the other raised in a "who, me?" gesture, huge innocent denying
eyes aimed at the viewer while the monitor behind glows with the
gibberish it just typed. 1024x1024. This program verifies the shipped
PNG is whole and within the caps, then copies it to the output
directory byte for byte. Standard library only.
"""

import binascii
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB cap


def fail(message):
    raise SystemExit("cat-keyboard: " + message)


def check_png(data):
    """Return (width, height) if data is a whole PNG, else fail."""
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        fail("entry.png does not start with the PNG signature")
    if len(data) < 8 + 25:
        fail("entry.png is too short to hold an IHDR chunk")
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    if data[12:16] != b"IHDR" or ihdr_len != 13:
        fail("entry.png first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("entry.png is %dx%d, expected %dx%d"
             % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))
    # Walk every chunk: each declared length must fit inside the file,
    # each CRC must match, and the walk must end exactly at IEND with
    # nothing after it, so a truncated or padded file is caught here
    # rather than by the judge's gate.
    pos = 8
    seen_iend = False
    seen_idat = False
    while pos < len(data):
        if pos + 12 > len(data):
            fail("entry.png ends inside a chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail("entry.png chunk %r overruns the file" % kind)
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = binascii.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if crc_stored != crc_actual:
            fail("entry.png chunk %r has a bad CRC" % kind)
        if kind == b"IDAT":
            seen_idat = True
        pos = end
        if kind == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        fail("entry.png has no IEND chunk")
    if pos != len(data):
        fail("entry.png has %d trailing bytes after IEND"
             % (len(data) - pos))
    if not seen_idat:
        fail("entry.png has no IDAT chunk")
    return width, height


def output_dir():
    """Pick MAKEFUN_OUTPUT_DIR, else /output, creating it if needed."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    return target


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as f:
        data = f.read()
    width, height = check_png(data)
    dest = os.path.join(output_dir(), "entry.png")
    with open(dest, "wb") as f:
        f.write(data)
    os.chmod(dest, 0o644)
    with open(dest, "rb") as f:
        written = f.read()
    if written != data:
        fail("written entry.png differs from the shipped picture")
    print("cat-keyboard: wrote %s (%dx%d, %d bytes)"
          % (dest, width, height, len(data)))


if __name__ == "__main__":
    main()
