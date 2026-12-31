#!/usr/bin/env python3
"""The large Oxford photo on the homepage (Oxford is the showcase building since 31 December 2026) and the default share picture.

    python3 tools/project_photos/oxford_hero.py <dropbox-los-angeles-closed-dir>

Source: Melrose 4918/Photos/Professional Photos/Building Exterior/DJI_0549.jpg (Melrose 4918 is the Oxford building), the whole frame.
The homepage shows it 16 by 9 on a computer, cut from the top so the tower is whole, and 4 by 3 on a phone.
Writes static/site/img/oxford-sunset.jpg (2000 pixels wide) and copies share/oxford.jpg to share/home.jpg.
"""
import os, shutil, sys
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, 'static', 'site', 'img')
src = os.path.join(sys.argv[1], 'Melrose 4918', 'Photos', 'Professional Photos', 'Building Exterior', 'DJI_0549.jpg')
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
im = im.resize((2000, round(2000 * im.height / im.width)), Image.LANCZOS)
im.save(os.path.join(IMG, 'oxford-sunset.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
shutil.copyfile(os.path.join(IMG, 'share', 'oxford.jpg'), os.path.join(IMG, 'share', 'home.jpg'))
print('homepage photo', im.size)
