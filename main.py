#!/usr/bin/env python3
"""6 December 2026 in One Image -- make.fun news-image-20261206 entry.

Pure Python standard library. Copies the pre-rendered 1024x1024 PNG
(entry.png, built at build time by compose.py with Pillow) into
$MAKEFUN_OUTPUT_DIR, verifying the file's size, PNG structure, dimensions
and SHA-256 before and after the copy. No third-party packages are used,
so this runs in the official python:3.13 scoring image with only the
standard library available.
"""

import hashlib
import os
import shutil
import struct
import sys

DATE = "6 December 2026"

STORIES = [
    {
        "tag": "PAKISTAN",
        "title": "EIGHT HOSTAGES KILLED AT REKO DIQ MINE",
        "subtitle": "Militants attack the Reko Diq copper-gold mine in "
                    "Balochistan; operator Barrick suspends operations.",
        "source": "AP / AFP / Reuters — 6 December 2026",
        "date": DATE,
    },
    {
        "tag": "GAZA",
        "title": "ISRAEL KILLS HAMAS MILITARY CHIEF",
        "subtitle": "Nafez Sbeih killed in an overnight strike on Gaza "
                    "City; six dead in total, including two children.",
        "source": "Reuters / Xinhua — 6 December 2026",
        "date": DATE,
    },
    {
        "tag": "LEBANON",
        "title": "AOUN URGES CALM AFTER HEZBOLLAH PROTESTS",
        "subtitle": "President calls for de-escalation after protests "
                    "injure more than 80 soldiers and security personnel.",
        "source": "Reuters / TRT World — 6 December 2026",
        "date": DATE,
    },
    {
        "tag": "CHINA",
        "title": "COAST GUARD DRIVES OFF JAPANESE BOAT",
        "subtitle": "China says its coast guard expelled a Japanese "
                    "fishing boat near disputed East China Sea islands.",
        "source": "Reuters / Xinhua — 6 December 2026",
        "date": DATE,
    },
    {
        "tag": "USA",
        "title": "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
        "subtitle": "Nidal Hasan executed, the first U.S. military "
                    "execution since 1961; he killed 13 in the 2009 attack.",
        "source": "Reuters / Al Jazeera — 6 December 2026",
        "date": DATE,
    },
]

# SHA-256 of the rendered entry.png (see compose.py).
EXPECTED_SHA256 = "e2b2b267450a9a4b22986f1342e6c37ca07678cecd1bec94d247208df8758bb4"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_stories(stories):
    """Check the five stories are complete, distinct and in spec."""
    if len(stories) != 5:
        raise ValueError(f"expected 5 stories, got {len(stories)}")
    tags = set()
    for story in stories:
        tag = story["tag"]
        if tag in tags:
            raise ValueError(f"duplicate tag: {tag}")
        tags.add(tag)
        if len(story["title"]) > 60:
            raise ValueError(f"title too long ({len(story['title'])}): {tag}")
        subtitle = story["subtitle"]
        if len(subtitle) > 120:
            raise ValueError(
                f"subtitle too long ({len(subtitle)}): {tag}")
        if not subtitle.endswith("."):
            raise ValueError(f"subtitle must end with a period: {tag}")
        if story["date"] != DATE:
            raise ValueError(
                f"date must be {DATE!r}, got {story['date']!r}: {tag}")


def verify_png(path):
    """Verify a PNG file: size, signature, IHDR 1024x1024, SHA-256."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"{path}: {size} bytes exceeds {MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33:
        raise ValueError(f"{path}: file too short to be a PNG")
    if head[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path}: bad PNG signature")
    ihdr_len, ihdr_type = struct.unpack(">I4s", head[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError(f"{path}: IHDR chunk missing or malformed")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(
            f"{path}: expected 1024x1024, got {width}x{height}")
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    if digest.hexdigest() != EXPECTED_SHA256:
        raise ValueError(f"{path}: sha256 mismatch")
    with open(path, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if len(tail) != 12 or struct.unpack(">I4s", tail[:8])[1] != b"IEND":
        raise ValueError(f"{path}: missing IEND trailer")
    return size


def main():
    validate_stories(STORIES)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    size = verify_png(source)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or script_dir
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    verify_png(target)
    print(f"ok: entry.png ({size} bytes, sha256 {EXPECTED_SHA256[:16]}...) "
          f"-> {target}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
