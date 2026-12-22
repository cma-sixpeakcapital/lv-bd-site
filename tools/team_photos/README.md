# Team headshots

The team photos in `static/site/img/team/` are the ones shown on sixpeakcapital.com/team (22 December 2026), copied here and cropped square. They are stored with this site, not loaded from the Six Peak site, so a change there cannot break this page.

- `people.tsv`: name, the image file on the Six Peak site's image host, and that site's focal point.
- `crop.py`: crops each source at its full width, with the same gap between the top of the photo and the top of the head for everyone (9% of the photo). Run `python3 crop.py <folder of sources> people.tsv <output folder> even`. It needs Google MediaPipe's `selfie_segmenter.tflite` and `blaze_face_short_range.tflite` in a `models` folder beside `tools/team_photos`.
- Three photos have less room than the rule needs, as on the Six Peak site: Brisa Sanchez and Derek Sanders (the source is cut close above the head) and Jesus Castellanos (the head sits low in the source).
- Grady Lakamp keeps his earlier photo, the one with the mustache (Chris, 22 December 2026), so he is not in `people.tsv`.
- Justin Krueger is not on the Six Peak site; his photo is the earlier one. Albert Wolfe has no photo on either site.

To update one photo, replace the person's line in `people.tsv`, fetch the file, and run the script again.
