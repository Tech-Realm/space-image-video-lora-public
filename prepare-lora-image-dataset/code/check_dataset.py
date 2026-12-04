#!/usr/bin/env python3
"""Check an image LoRA dataset folder: every image has a caption .txt, captions carry the trigger word,
images meet the minimum size, no exact duplicates. Reads PNG/JPEG/WebP headers with the stdlib.

usage: check_dataset.py DIR --trigger TOKEN [--min-side 512] [--min-images 10]
exit 0 ok | 1 problems (listed)
"""
import argparse, hashlib, os, struct, sys

EXT = (".png", ".jpg", ".jpeg", ".webp")


def size(path):
    with open(path, "rb") as f:
        h = f.read(32)
        if h[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", h[16:24])
        if h[:4] == b"RIFF" and h[8:12] == b"WEBP":
            f.seek(0)
            d = f.read(40)
            if d[12:16] == b"VP8X":
                return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
            if d[12:16] == b"VP8 ":
                w, hh = struct.unpack("<HH", d[26:30])
                return w & 0x3FFF, hh & 0x3FFF
            return None
        if h[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                b = f.read(1)
                while b and b != b"\xff":
                    b = f.read(1)
                while b == b"\xff":
                    b = f.read(1)
                if not b:
                    return None
                if b[0] in (0xC0, 0xC1, 0xC2):
                    f.read(3)
                    hh, w = struct.unpack(">HH", f.read(4))
                    return w, hh
                ln = struct.unpack(">H", f.read(2))[0]
                f.seek(ln - 2, 1)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--trigger", required=True)
    ap.add_argument("--min-side", type=int, default=512)
    ap.add_argument("--min-images", type=int, default=10)
    a = ap.parse_args()
    probs, hashes, n = [], {}, 0
    for fn in sorted(os.listdir(a.dir)):
        if not fn.lower().endswith(EXT):
            continue
        n += 1
        p = os.path.join(a.dir, fn)
        cap = os.path.splitext(p)[0] + ".txt"
        if not os.path.isfile(cap):
            probs.append("%s: no caption" % fn)
        elif a.trigger.lower() not in open(cap).read().lower():
            probs.append("%s: caption lacks trigger %r" % (fn, a.trigger))
        sz = size(p)
        if not sz:
            probs.append("%s: unreadable image" % fn)
        elif min(sz) < a.min_side:
            probs.append("%s: %dx%d below %d" % (fn, sz[0], sz[1], a.min_side))
        hsh = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if hsh in hashes:
            probs.append("%s: duplicate of %s" % (fn, hashes[hsh]))
        hashes.setdefault(hsh, fn)
    if n < a.min_images:
        probs.append("only %d images (need >= %d)" % (n, a.min_images))
    for x in probs:
        print("PROBLEM " + x)
    print("%d images, %d problems" % (n, len(probs)))
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
