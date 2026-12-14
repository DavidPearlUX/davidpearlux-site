#!/usr/bin/env python3
"""Add a photo album from a zip, then rebuild the site.

    python3 source/add_album.py Photos.zip [--name "Marrakesh"] [--country "Morocco"] [--year 2024] [--cover IMG_0446]

The folder inside the zip names the album: "Marrakesh_Morocco" becomes Marrakesh, Morocco.
The year comes from when most photos were taken. The cover is the first portrait-free pick
unless you pass --cover. Location and all other metadata are removed from the web copies.
"""
import argparse, collections, json, os, re, subprocess, sys, tempfile, zipfile
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = ROOT + "/source"
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}

def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def taken(im):
    e = im.getexif(); v = e.get_ifd(0x8769).get(36867) or e.get(306)
    return str(v) if v else ""

ap = argparse.ArgumentParser()
ap.add_argument("zip"); ap.add_argument("--name"); ap.add_argument("--country")
ap.add_argument("--year"); ap.add_argument("--cover")
a = ap.parse_args()

tmp = tempfile.mkdtemp()
zipfile.ZipFile(a.zip).extractall(tmp)
files = [os.path.join(d, f) for d, _, fs in os.walk(tmp) for f in fs
         if os.path.splitext(f)[1].lower() in EXTS and not f.startswith("._") and "__MACOSX" not in d]
if not files: sys.exit("No photos found in the zip.")
folder = os.path.basename(os.path.dirname(files[0]))
parts = re.split(r"[_]+", re.sub(r"(?i)_?prints?$", "", folder))
name = a.name or " ".join(parts[:-1] if len(parts) > 1 else parts).replace("-", " ").title()
country = a.country or (parts[-1].replace("-", " ").title() if len(parts) > 1 else "")
s = slug(name)
out = f"{ROOT}/site/photos/img/{s}"; os.makedirs(out, exist_ok=True)

photos = [p for p in json.load(open(SRC + "/photos.json")) if p["album"] != s]
years = collections.Counter(); new = []
for f in sorted(files):
    im = Image.open(f); t = taken(im)
    if t[:4].isdigit(): years[t[:4]] += 1
    im = ImageOps.exif_transpose(im).convert("RGB")
    base = slug(os.path.splitext(os.path.basename(f))[0])
    full = im.copy(); full.thumbnail((2048, 2048)); full.save(f"{out}/{base}.webp", quality=82)
    th = im.copy(); th.thumbnail((720, 720)); th.save(f"{out}/{base}-thumb.webp", quality=78)
    new.append({"album": s, "full": f"img/{s}/{base}.webp", "thumb": f"img/{s}/{base}-thumb.webp",
                "w": th.width, "h": th.height, "alt": "", "_t": t})
new.sort(key=lambda p: p["_t"], reverse=True)
for p in new: p.pop("_t")
json.dump(photos + new, open(SRC + "/photos.json", "w"), indent=0)

year = a.year or (years.most_common(1)[0][0] if years else "")
cover = slug(a.cover) if a.cover else os.path.basename(new[0]["full"])[:-5]
albums = [x for x in json.load(open(SRC + "/albums.json")) if x["slug"] != s]
albums.append({"slug": s, "name": name, "country": country, "year": year, "cover": cover})
albums.sort(key=lambda x: x["year"], reverse=True)
json.dump(albums, open(SRC + "/albums.json", "w"), indent=1)

subprocess.run([sys.executable, SRC + "/build.py"], check=True, cwd=ROOT)
print(f"Added {name}, {country}, {year}: {len(new)} photos. Cover: {cover}. Year counts: {dict(years)}")
