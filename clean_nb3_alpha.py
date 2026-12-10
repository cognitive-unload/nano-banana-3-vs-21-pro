#!/usr/bin/env python3
"""Zero RGB channels on fully transparent (alpha == 0) pixels in Nano Banana 3 PNGs.

Reproduces the Cognitive Unload head-to-head finding: Nano Banana 3 transparent PNGs
leave high-frequency gray diffusion noise inside alpha == 0 pixels, inflating file size
by ~59% (6.99 MB -> 2.87 MB on our 2048x2048 test sprite) with zero visual benefit.
"""
import argparse
from pathlib import Path
from PIL import Image


def clean_alpha_rgb(src: Path, dst: Path, alpha_threshold: int = 0) -> dict:
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    buf = bytearray(im.tobytes())
    total_px = w * h
    zero_a = 0
    dirty = 0
    for i in range(total_px):
        off = i * 4
        a = buf[off + 3]
        if a <= alpha_threshold:
            zero_a += 1
            if buf[off] or buf[off + 1] or buf[off + 2]:
                dirty += 1
            buf[off] = 0
            buf[off + 1] = 0
            buf[off + 2] = 0
            buf[off + 3] = 0
    out_im = Image.frombytes("RGBA", (w, h), bytes(buf))
    out_im.save(dst, format="PNG", compress_level=9)
    raw_bytes = src.stat().st_size
    clean_bytes = dst.stat().st_size
    return {
        "src": str(src),
        "dst": str(dst),
        "size": [w, h],
        "transparent_px": zero_a,
        "dirty_transparent_px": dirty,
        "dirty_pct": round(dirty / zero_a * 100.0, 2) if zero_a else 0.0,
        "raw_bytes": raw_bytes,
        "clean_bytes": clean_bytes,
        "savings_pct": round((1.0 - clean_bytes / raw_bytes) * 100.0, 2),
    }


def main():
    p = argparse.ArgumentParser(description="Strip hidden RGB noise from alpha=0 pixels in PNGs.")
    p.add_argument("input", type=Path, help="Input RGBA PNG")
    p.add_argument("output", type=Path, help="Output cleaned RGBA PNG")
    p.add_argument("--threshold", type=int, default=0, help="Zero RGB+A where alpha <= threshold (default: 0)")
    args = p.parse_args()
    res = clean_alpha_rgb(args.input, args.output, args.threshold)
    print(
        f"{res['src']} ({res['raw_bytes']:,} B) -> {res['dst']} ({res['clean_bytes']:,} B) | "
        f"-{res['savings_pct']}% | dirty alpha<={args.threshold}: {res['dirty_transparent_px']:,}/{res['transparent_px']:,} ({res['dirty_pct']}%)"
    )


if __name__ == "__main__":
    main()
