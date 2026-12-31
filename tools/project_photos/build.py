#!/usr/bin/env python3
"""Size the project gallery photos and write the list the site generator reads.

    python3 tools/project_photos/build.py <old-library-dir> <dropbox-los-angeles-closed-dir> <the-clark-photo-selects-dir>

<old-library-dir> is static/images/projects from commit f9b82bc of this repository (git archive f9b82bc static/images/projects | tar -x).
<dropbox-los-angeles-closed-dir> is a copy of the needed folders under Six Peak Dropbox/Investments/Los Angeles/Closed.
<the-clark-photo-selects-dir> is a copy of the 'Phase 1 Presentations' folder of The Clark (5365 Crenshaw) photo selects.

Writes static/site/img/projects/g/<slug>-NN.jpg (long side up to 1800 pixels, never enlarged) and <slug>-NN-m.jpg (up to 900 wide),
and tools/sitegen/gallery_data.py. Needs Pillow.
"""
import os, sys, pprint
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from photos import PHOTOS

OLD, DBX, CLK = sys.argv[1], sys.argv[2], sys.argv[3]
SRC = {'rdb': 'Reading 8833/Photos/8833-Reading-Ave-1', 'bdb': 'Bonner 5544/Photos/Professional Photos/WEB/Outdoors _ Web',
       'bdn': 'Bonner 5544/Photos/Completed Photos', 'odb': 'Melrose 4918/Photos/Professional Photos/Building Exterior'}
OUT = os.path.join(ROOT, 'static', 'site', 'img', 'projects', 'g')
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))


def save(im, path, q):
    im.save(path, 'JPEG', quality=q, optimize=True, progressive=True)


data = {}
for slug, (folder, groups) in PHOTOS.items():
    n, out = 0, []
    for label, items in groups:
        row = []
        for src, name, cap, alt in items:
            p = os.path.join(OLD, folder, name) if src == 'old' else os.path.join(CLK, name) if src == 'clk' else os.path.join(DBX, SRC[src], name)
            im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
            n += 1
            base = f'{slug}-{n:02d}'
            big = im.copy()
            big.thumbnail((1800, 1800), Image.LANCZOS)
            save(big, os.path.join(OUT, base + '.jpg'), 82)
            mid = im.copy()
            mid.thumbnail((900, 1350), Image.LANCZOS)
            save(mid, os.path.join(OUT, base + '-m.jpg'), 80)
            row.append(dict(f=base, w=big.width, h=big.height, mw=mid.width, cap=cap, alt=alt))
        out.append((label, row))
    data[slug] = out
    print(slug, n)

with open(os.path.join(ROOT, 'tools', 'sitegen', 'gallery_data.py'), 'w', encoding='utf-8') as fh:
    fh.write('"""Written by tools/project_photos/build.py. Edit tools/project_photos/photos.py and run that script again."""\n')
    fh.write('GALLERY = ' + pprint.pformat(data, width=180, sort_dicts=False) + '\n')
tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print(len(os.listdir(OUT)), 'files', round(tot / 1e6, 1), 'MB')
