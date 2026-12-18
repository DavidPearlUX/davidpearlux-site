"""Cut each case study screenshot to the part a slot needs, ending at a natural break.
Run once after replacing a source screenshot: python3 source/make_crops.py
Sources live in source/static/img; crops are written to source/static/img/cut/."""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = ROOT + "/static/img"
OUT = IMG + "/cut"
os.makedirs(OUT, exist_ok=True)

# name: (source, top, bottom) in source pixels, full width kept
CROPS = {
    # home cards
    "card-provider-matching": ("provider-matching-1", 0, 735),    # prompt through the first provider's times
    "card-status-card": ("status-card-3", 0, 790),                # wallet card on its own
    "card-onboarding": ("onboarding-1", 135, 790),                # welcome modal through the benefit choices
    # decisions
    "dec-provider-matching-1": ("provider-matching-1", 0, 735),
    "dec-provider-matching-2": ("provider-matching-2", 0, 600),   # date list through the afternoon times
    "dec-provider-matching-3": ("provider-matching-3", 0, 575),   # explanation panel and the provider it explains
    "dec-provider-matching-4": ("provider-matching-4", 30, 668),  # message, reply and next options
    "dec-status-card-1": ("status-card-1", 56, 806),              # heading and the old printable card
    "dec-status-card-2": ("status-card-3", 0, 790),
    "dec-status-card-3": ("status-card-2", 0, 1050),
    "dec-onboarding-1": ("onboarding-1", 135, 790),
    "dec-onboarding-2": ("onboarding-2", 228, 898),               # breadcrumb through the page intro
    "dec-onboarding-3": ("onboarding-3", 159, 795),               # heading through eligibility
    # UW: the new home page on a phone, through the first school difference
    "card-uw": ("uw-mobile", 0, 745),
    "dec-uw-1": ("uw-mobile", 0, 745),
}

def wallet_bottom(im):
    """Find where the navy wallet card ends so the crop stops just below it."""
    px = im.convert("RGB").load(); w, h = im.size; x = w // 2; last = 0
    for y in range(h):
        r, g, b = px[x, y]
        if b > 70 and r < 60 and g < 70: last = y
    return last

# boxes cut on both axes: name -> (source, left, top, right, bottom)
BOXES = {
    "dec-status-card-3w": ("status-card-web", 390, 130, 1508, 735),   # VA.gov page heading, intro and the card
}
for name, (src, l, t, r, b) in BOXES.items():
    Image.open(f"{IMG}/{src}.webp").crop((l, t, r, b)).save(f"{OUT}/{name}.webp", quality=88, method=6)
    print(name, r - l, b - t)

for name, (src, top, bottom) in CROPS.items():
    im = Image.open(f"{IMG}/{src}.webp")
    if src == "status-card-3":
        bottom = min(im.height, wallet_bottom(im) + 48)
    bottom = min(bottom, im.height)
    im.crop((0, top, im.width, bottom)).save(f"{OUT}/{name}.webp", quality=88, method=6)
    print(name, im.width, bottom - top)
