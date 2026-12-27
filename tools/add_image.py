#!/usr/bin/env python3
"""Prepare photos for the portfolio: resize, convert to WebP, strip EXIF (including location),
and print the line to paste into a project's img list.

usage: python3 tools/add_image.py photo.jpg [more.jpg ...] [--max 1600] [--quality 82] [--name custom-name]
"""
import argparse, io, os, re, sys
from PIL import Image, ImageCms, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images")

def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(s))[0].lower()).strip("-")
    return s or "image"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--max", type=int, default=1600, help="longest side in px (default 1600)")
    ap.add_argument("--quality", type=int, default=82)
    ap.add_argument("--name", help="output name (single file only)")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    for f in a.files:
        im = ImageOps.exif_transpose(Image.open(f)); icc = im.info.get("icc_profile")
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
        gray_or_cmyk = im.mode in ("L", "CMYK")
        im = im.convert("RGB")
        if icc and not gray_or_cmyk:   # iPhone photos and Procreate art use wide color: convert to sRGB so the colors stay right
            try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"), outputMode="RGB")
            except ImageCms.PyCMSError as e: print(f"# kept colors as they are for {f}: {e}", file=sys.stderr)
        im.thumbnail((a.max, a.max), Image.LANCZOS)
        name = slug(a.name if (a.name and len(a.files) == 1) else f)
        path = os.path.join(OUT, name + ".webp"); n = 2
        while os.path.exists(path):
            path = os.path.join(OUT, f"{name}-{n}.webp"); n += 1
        im.save(path, "WEBP", quality=a.quality, method=6)   # saved without EXIF, so no location data
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        print(f'{{src:"{rel}", w:{im.width}, h:{im.height}, alt:"", caption:""}}   # {os.path.getsize(path)//1024} KB')

if __name__ == "__main__":
    sys.exit(main())
