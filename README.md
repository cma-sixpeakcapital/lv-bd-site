# LV Construction website

lvllc.com is published from `main` (Render service `lv-bd-site`, which rebuilds on every push to `main`). The redesign went live on 22 December 2026. Work on the `redesign` branch first: it publishes to the preview address https://lv-redesign-draft.onrender.com, then merge into `main`.

## What this is

The pages approved as mockups on 18 and 19 November 2026 ("Light editorial", banner option B), built as a real site:

| Page | Address |
|---|---|
| Homepage | `/` |
| How we price (with the four stages from ROM to GMP) | `/how-we-price` |
| Projects | `/projects` |
| Project pages, one per completed building | `/projects/crenshaw`, `/projects/berryman-1`, `/projects/berryman-2`, `/projects/reading`, `/projects/wilton`, `/projects/venice`, `/projects/oxford`, `/projects/kenmore`, `/projects/bonner` |
| Affordable housing | `/affordable-housing` |
| Team | `/team` |
| Contact us | `/contact` |
| Subcontractors | `/subcontractors` |

On 22 December 2026 (Chris's website updates document) the package page was removed and the ROM to GMP page was combined into How we price. `/package` now redirects to `/contact` and `/rom-to-gmp` to `/how-we-price` (`MOVED` in `app.py`). The old page functions `page_pkg` and `page_gmp` are still in the generator, unused. The site has no sitemap file.

## How it is put together

- `tools/sitegen/gen.py` and `gen2.py` hold the page content and layout (the same generator that drew the mockups).
- `tools/sitegen/build_site.py` writes `site/*.html` and `static/site/site.css`. Run it after any change: `python3 tools/sitegen/build_site.py`.
- `app.py` serves the built pages. Run locally with `python3 app.py`, then open http://localhost:5002.
- The nine project pages come from one template and the `BUILT` table in `gen2.py` (address, structure, architect, photos). Add a building there and rebuild.
- Photos used by the pages are in `static/site/img/` (project page photos in `static/site/img/projects/`). Team headshots are stored there too, not loaded from Squarespace.
- `static/images/` and `templates/` are the current live site's files, kept untouched for reference and for the project photo library.

Each page carries two layouts: desktop from 900px wide, phone below. Between 900px and 1199px the desktop layout is scaled to fit.

## Status

- Any address other than lvllc.com is kept out of search engines (`X-Robots-Tag: noindex` and a disallow-all `robots.txt`).
- The contact form posts to `/api/contact` in `app.py`. The site cannot send email until the settings under "Contact form" below are filled in. Until then, pressing Send opens the visitor's own email program with the note filled in and addressed to admin@lvllc.com (Chris, 22 December 2026), the address the previous site used.
- Moving parts (counting figures, the seven-step graphic on the homepage, the ROM to GMP explainer player, the project map and its filter tabs) are in `tools/sitegen/site.js` and `tools/sitegen/extra.css`. The map uses Leaflet (in `static/site/vendor/`) with OpenStreetMap tiles; pin positions are in `GEO` in `gen2.py`.
- The wording on the site went live on 22 December 2026 to be changed as comments come in (Chris). That includes the bidding wording and the seven steps. The one-page ROM to GMP PDF is still in `static/site/docs/` but no page links to it, and the explainer animation is no longer shown.
- Text in [square brackets] is content still to come. One is left: a photo of Albert Wolfe.

## Still to do

- Fill in the contact form settings (below) and send a test note, so notes arrive without the visitor's email program.
- Choose a map tile provider if traffic grows (the site uses the public OpenStreetMap tiles).
- Visitor tracking, share previews and social links.
- The cost library figures (413 bought-out trade lines, 33 trades, 16 projects, as of 1 December 2026) are in `COUNTERS`, `ASOF` and `NOTE_PKG` in `tools/sitegen/gen.py`. Update them after each monthly library update.
- The 70% figure on `/subcontractors` was verified with Grady on 19 November 2026.
- Merge into `main` only after Chris approves.

## Contact form

Once the settings below are filled in, each note from `/contact` is emailed to the addresses they name. Replying to the email answers the person who wrote.

Email is sent through Resend (resend.com) over HTTPS, because Render's free plan blocks the ordinary mail ports. Set these in the Render service under Environment. No address or key is stored in this repository.

| Setting | Value |
|---|---|
| `RESEND_API_KEY` | The sending key from the Resend account |
| `CONTACT_TO` | Who receives each note |
| `CONTACT_CC` | Optional. Who is copied (several addresses are separated by commas) |
| `CONTACT_FROM` | Optional. The sender shown, on a domain verified with Resend. Default: `LV Construction website <website@lvllc.com>` |

Notes sent from any address other than lvllc.com carry "[Draft site test]" in the subject. Junk is filtered by a hidden field, a two-second minimum and a limit of five notes an hour from one connection.

## Project photo galleries

Each completed-building page shows 10 to 14 photos, grouped as the building, shared spaces and apartments, with a full-screen viewer (arrows, arrow keys, swipe). The list and the sizing script are in `tools/project_photos/` (see its README). The viewer is in `tools/sitegen/site.js` and `extra.css`.

## The showcase building

Oxford is the showcase since 31 December 2026: it is the homepage photo, the first photo in Track record, the full-width first card on the Projects page and the default share picture. To change the showcase, reorder `DONE` and `HOME_ROWS` in `gen2.py`, change the photo and caption in `hero_home` in `gen.py`, and remake `static/site/img/share/home.jpg`. The homepage photo comes from `tools/project_photos/oxford_hero.py`.

Crenshaw (5365 Crenshaw Blvd, known as The Clark) was added as the ninth completed building the same day. Its large photo and share picture come from `tools/project_photos/crenshaw_hero.py`. Crenshaw counts apartments; the other completed buildings count leasable units (`UNIT_WORD` in `gen2.py`).

## Share previews and search engines

Every page carries a title, summary and a 1200 by 630 picture for link previews (`static/site/img/share/`), plus its full address. The homepage carries the company's details for search engines. `/sitemap.xml` lists the pages and is written at each build; `/robots.txt` points to it on lvllc.com only. All of it is set in `tools/sitegen/build_site.py` (`SHARE`, `COMPANY`, `SITE`). The preview site still tells search engines to stay out.

The homepage's Track record section shows one photo of each finished building (`track_record()` and `HOME_ROWS` in `tools/sitegen/gen2.py`).

Google Search Console (property `https://lvllc.com/`, in Chris Aiello's Google account) is verified by the file `/googled5f8b6f6688e61a6.html`, served from `app.py`. Do not remove it.
