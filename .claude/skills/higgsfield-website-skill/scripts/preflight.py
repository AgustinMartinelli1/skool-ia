#!/usr/bin/env python3
"""Say what this machine can do for the site build. Installs and changes nothing.

    python3 scripts/preflight.py
"""
import importlib.util
import platform
import shutil
import sys


def main():
    py_ok = sys.version_info >= (3, 9)
    pil = importlib.util.find_spec("PIL") is not None
    npy = importlib.util.find_spec("numpy") is not None
    mac = platform.system() == "Darwin"
    swift = bool(shutil.which("swiftc"))
    ffmpeg = bool(shutil.which("ffmpeg"))
    rows = [
        ("Python 3.9+", py_ok, "the check scripts"),
        ("Pillow", pil, "resizing pictures, building 360 frames"),
        ("NumPy", npy, "building 360 frames"),
        ("swiftc on macOS", mac and swift, "video to frames (frames.swift)"),
        ("ffmpeg", ffmpeg, "video to frames, the other way"),
    ]
    width = max(len(r[0]) for r in rows)
    for name, ok, used in rows:
        print(("ok       " if ok else "missing  ") + name.ljust(width) + "  used for: " + used)
    print()
    print("Site pages, bag, popup, builder, quiz, slider, hotspots: need nothing from this list.")
    if pil and npy and ((mac and swift) or ffmpeg):
        print("360 spins: possible here.")
    else:
        need = []
        if not (pil and npy):
            need.append("Pillow and NumPy")
        if not ((mac and swift) or ffmpeg):
            need.append("a frame extractor (swiftc on macOS, or ffmpeg)")
        print("360 spins: not possible here until " + " and ".join(need) + " are available.")
        print("Ask the user before installing anything, or build without spins and say so.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
