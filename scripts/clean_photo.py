#!/usr/bin/env python3
"""Prepares a photo for the wall: resizes it and removes all metadata
(place, date, camera). Needs Pillow.

    python3 scripts/clean_photo.py submissions/photo.jpg lyon-01.jpg

Then add the photo to data/wall.yaml. Never commit the original.
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps

MAX_WIDTH = 1400

if len(sys.argv) != 3 or "/" in sys.argv[2] or not sys.argv[2].endswith(".jpg"):
    sys.exit(__doc__)
dest = Path(__file__).resolve().parent.parent / "static" / "wall" / sys.argv[2]
dest.parent.mkdir(exist_ok=True)
# apply the rotation stored in the metadata before dropping it
im = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
if im.width > MAX_WIDTH:
    im = im.resize((MAX_WIDTH, im.height * MAX_WIDTH // im.width), Image.Resampling.LANCZOS)
clean = Image.new("RGB", im.size)
clean.paste(im)
clean.save(dest, "JPEG", quality=80, optimize=True, progressive=True)
left = Image.open(dest)
if left.getexif() or "icc_profile" in left.info or "comment" in left.info:
    dest.unlink()
    sys.exit("STOP: metadata survived, file removed.")
print(f"{dest}: {dest.stat().st_size // 1024} kB, no metadata")
