# Project photos

The galleries on the nine completed-building pages (`/projects/<building>`).

- `photos.py` lists, per building and in order, which photos show, their captions and descriptions, and where each came from.
- `build.py` sizes them into `static/site/img/projects/g/` (a large copy for the full-screen viewer and a 900-pixel copy for the page) and writes `tools/sitegen/gallery_data.py`, which the site generator reads.

To change a gallery: edit `photos.py`, run `build.py` with the three source folders (see its first lines), then run `python3 tools/sitegen/build_site.py`.

Sources: the previous lvllc.com photo library (commit `f9b82bc`, `static/images/projects/`) and the Six Peak Dropbox (`Investments/Los Angeles/Closed/`: Reading 8833, Bonner 5544, Melrose 4918 for Oxford). The originals are not kept in this repository.

Known limits (30 Dec 2026): Reading's photos exist only at 800 pixels wide; Wilton's are mixed sizes. Only Reading names a photographer (Envision Media).
