#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story in Indonesian (<=1000 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic, no network.
"""

import os
import sys

STORY = (
    "Di lantai tiga rumah susun yang catnya mengelupas, Dara menyimpan "
    "surat-surat ibunya dalam kaleng biskuit. Setiap malam ia melipat satu "
    "surat menjadi bangau kertas, lalu meletakkannya di ambang jendela. "
    "\u201cTerbanglah,\u201d bisiknya. \u201cBilang ke Ibu, aku sudah bisa "
    "mengikat tali sepatu sendiri.\u201d\n"
    "\n"
    "Suatu malam hujan, angin menerbangkan semua bangau dari jendela. Dara "
    "menangis di lantai, mengumpulkan kertas basah yang tintanya luntur dan "
    "menetes ke lantai. Di "
    "antara sobekan itu, ia menemukan kalimat yang belum pernah ia baca: "
    "\u201cKalau Ibu tidak pulang, jadilah rumah untuk dirimu sendiri.\u201d\n"
    "\n"
    "Pagi harinya, Dara tidak melipat bangau lagi. Ia mengambil kaleng "
    "biskuit itu, mengecatnya biru, menanam biji cabai di dalamnya, dan "
    "meletakkannya di ambang jendela \u2014 tempat pertama yang disinari "
    "matahari. Seminggu kemudian, tunas hijau muncul dari tanah itu. Di atas "
    "kaleng, ia menempel satu bangau terakhir, yang "
    "sayapnya ia lipat ke bawah. Yang ini tidak untuk terbang. Yang ini "
    "tinggal."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    # Self-check: valid gate input before writing.
    if not STORY.strip():
        print("error: story is empty", file=sys.stderr)
        return 1
    if len(STORY) > 1000:
        print(f"error: story is {len(STORY)} characters, over 1000", file=sys.stderr)
        return 1
    try:
        data = STORY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: story is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)

    # Self-check: read back and verify what was written.
    with open(out_path, "rb") as fh:
        written = fh.read()
    text = written.decode("utf-8")  # raises on invalid UTF-8
    if not (1 <= len(text) <= 1000) or not text.strip():
        print("error: written entry fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
