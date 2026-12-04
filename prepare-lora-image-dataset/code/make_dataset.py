#!/usr/bin/env python3
"""Write a synthetic LoRA dataset of solid-colour PNGs (stdlib zlib). usage: make_dataset.py DIR good|bad"""
import os, struct, sys, zlib


def png(path, w, h, rgb):
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


d, mode = sys.argv[1], sys.argv[2]
os.makedirs(d, exist_ok=True)
for i in range(12):
    png(os.path.join(d, "img%02d.png" % i), 512, 640, (20 * i % 256, 90, 200 - 10 * i))
    open(os.path.join(d, "img%02d.txt" % i), "w").write("photo of zxq mug on a table, studio light")
if mode == "bad":
    os.remove(os.path.join(d, "img03.txt"))
    open(os.path.join(d, "img04.txt"), "w").write("photo of a mug")
    png(os.path.join(d, "img05.png"), 256, 256, (1, 2, 3))
    png(os.path.join(d, "img06.png"), 512, 640, (0, 90, 200))
print("dataset", mode, d)
