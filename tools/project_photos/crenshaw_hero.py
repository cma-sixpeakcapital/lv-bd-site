#!/usr/bin/env python3
"""The large Crenshaw photo (homepage and project page) and the two share pictures made from it.

    python3 tools/project_photos/crenshaw_hero.py <the-clark-photo-selects-dir>

Source: TheClark_EAST-elevation_DSF9829.jpg (photograph by Daniel Rhone, 20 December 2026). The empty road at the bottom is cropped off.
Writes static/site/img/crenshaw.jpg (2000 x 1040), static/site/img/share/crenshaw.jpg and static/site/img/share/home.jpg (1200 x 630).
"""
import os, sys
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, 'static', 'site', 'img')
src = os.path.join(sys.argv[1], 'TheClark - Photo Selects - Elevation - EAST', 'TheClark_EAST-elevation_DSF9829.jpg')
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
w, h = im.size
hero = im.crop((0, round(h * 0.04), w, round(h * 0.82))).resize((2000, 1040), Image.LANCZOS)
hero.save(os.path.join(IMG, 'crenshaw.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
# share picture, 1200 x 630: the building in the middle, the road cropped off
sw = round(h * 0.70 * 1200 / 630)
x0 = round(w * 0.56 - sw / 2)
share = im.crop((x0, round(h * 0.10), x0 + sw, round(h * 0.80))).resize((1200, 630), Image.LANCZOS)
for name in ('crenshaw', 'home'):
    share.save(os.path.join(IMG, 'share', name + '.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
print('hero', hero.size, '| share', share.size)
