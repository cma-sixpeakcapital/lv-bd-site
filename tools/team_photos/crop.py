#!/usr/bin/env python3
"""LV team headshots from the Six Peak website (22 Dec 2026, Schuyler's request, passed on by Chris).
Each photo is the file sixpeakcapital.com/team shows for that person, cropped square at the full width of the source,
as the Six Peak page does.
Mode 'sp':   the vertical position is Six Peak's own (its focal point).
Mode 'even': the gap between the top of the square and the top of the head (hair or hat included) is the same for
             everyone (Chris, 19 Nov 2026), as far as the source photo has room above the head.
Usage: crop.py <src dir> <people.tsv> <out dir> [sp|even]
Models (Google MediaPipe): models/selfie.tflite, models/face.tflite."""
import sys, os, glob, json
import numpy as np
from PIL import Image
import mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
SRC, TSV, OUT = sys.argv[1:4]; MODE = sys.argv[4] if len(sys.argv) > 4 else 'sp'
HERE = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(HERE, "..", "models")
os.makedirs(OUT, exist_ok=True)
GAP = 0.09
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=mpp.BaseOptions(model_asset_path=os.path.join(M, 'selfie.tflite')), output_confidence_masks=True))
fdet = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=mpp.BaseOptions(model_asset_path=os.path.join(M, 'face.tflite')), min_detection_confidence=0.3))
rep = {}
for line in open(TSV, encoding='utf-8'):
    name, _id, fp = line.rstrip('\n').split('\t'); fx, fy = map(float, fp.split(','))
    slug = name.lower().replace(' ', '-')
    path = glob.glob(os.path.join(SRC, slug + '.*'))[0]
    im = Image.open(path).convert('RGBA'); im = Image.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, 255)), im).convert('RGB')
    w, h = im.size; side = min(w, h)
    arr = np.ascontiguousarray(np.array(im)); mpi = mp.Image(image_format=mp.ImageFormat.SRGB, data=arr)
    mask = seg.segment(mpi).confidence_masks[0].numpy_view().reshape(h, w)
    rows = np.where((mask > 0.5).sum(axis=1) > w * 0.03)[0]
    head_top = int(rows[0]) if len(rows) else None
    det = fdet.detect(mpi).detections
    face = None
    if det:
        b = max(det, key=lambda d: d.bounding_box.width * d.bounding_box.height).bounding_box
        face = [b.origin_x, b.origin_y, b.width, b.height]
    x0 = round((w - side) * fx); y0 = round((h - side) * fy)
    if MODE == 'even' and head_top is not None:
        y0 = max(0, min(h - side, int(round(head_top - GAP * side))))
        if face is not None and w > side:
            x0 = int(round(max(0, min(w - side, face[0] + face[2] / 2 - side / 2))))
    im.crop((x0, y0, x0 + side, y0 + side)).resize((600, 600), Image.LANCZOS).save(os.path.join(OUT, slug + '.jpg'), quality=88, progressive=True)
    rep[slug] = dict(w=w, h=h, y0=y0, head_top=head_top, gap=None if head_top is None else round((head_top - y0) / side, 3),
                     face_h=None if face is None else round(face[3] / side, 3), face_cx=None if face is None else round((face[0] + face[2] / 2 - x0) / side, 3))
json.dump(rep, open(os.path.join(OUT, 'report.json'), 'w'), indent=1)
for k, v in rep.items(): print(f"{k:20s} {v['w']}x{v['h']} y0={v['y0']:4d} gap={v['gap']} face_h={v['face_h']} cx={v['face_cx']}")
