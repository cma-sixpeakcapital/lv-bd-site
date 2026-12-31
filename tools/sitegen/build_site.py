#!/usr/bin/env python3
"""Build the draft LV Construction site from the approved round 2 mockups.

    python3 tools/sitegen/build_site.py

Writes one HTML file per page into site/ and the stylesheet into static/site/. Needs only the Python standard library.

How the pages are made
- gen.py and gen2.py are the mockup generator Chris reviewed on the design canvas (round 2, "Light editorial").
  Each page function returns the page body at desktop width or at phone width.
- This script calls every page function twice and puts both layouts in one page:
  the desktop layout shows from 900px up (scaled down between 900px and 1199px), the phone layout shows below 900px.
  Only the layout that is showing loads its photos.
- Copy, numbers and photos are edited in gen.py / gen2.py, then this script is run again. Do not edit site/*.html by hand.

Moving parts (counting figures, the seven-step graphic, the explainer player, the project map) are in site.js and extra.css
beside this script; the build copies them into static/site/. The map uses Leaflet, kept in static/site/vendor/.

The contact form posts to /api/contact in app.py, which emails Schuyler once the sending settings are in place (see the README).
"""
import datetime, hashlib, json, os, re, shutil, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import gen, gen2

# page key -> (route, file, browser title, description)
PAGES = {
    'Home': ('/', 'index.html', 'LV Construction | Los Angeles general contractor',
             'LV Construction builds wood-frame apartment and tax credit housing in Los Angeles, and prices your building from what its own buildings cost.'),
    'HowWePrice': ('/how-we-price', 'how-we-price.html', 'How we price | LV Construction',
                   'LV Construction estimates from subcontracts it has bought out on its own buildings: the cost library, the four stages from ROM to GMP, the process and what you receive.'),
    'Projects': ('/projects', 'projects.html', 'Projects | LV Construction',
                 'Wood-frame apartment buildings in the City of Los Angeles: completed, under construction and awarded.'),
    'Affordable': ('/affordable-housing', 'affordable-housing.html', 'Affordable housing | LV Construction',
                   'LV Affordable Construction LP builds 4% tax credit housing in Los Angeles, bonded, for sponsors, lenders and investors.'),
    'Team': ('/team', 'team.html', 'Team | LV Construction', 'The people who would build your job: LV Construction leadership, project management, superintendents and office.'),
    'Contact': ('/contact', 'contact.html', 'Contact us | LV Construction', 'Tell Schuyler Dietz what you are building and where it stands.'),
    'Subs': ('/subcontractors', 'subcontractors.html', 'Subcontractors | LV Construction',
             'The trade base LV Construction has built job by job: how trades are vetted and the divisions covered.'),
}

# mockup image key -> file under static/site/img/
IMG = '/static/site/img/'
ASSETS = {'berry': 'berryman-1-dusk.jpg', 'berry2': 'berryman-2.jpg', 'reading': 'reading.jpg', 'wilton': 'wilton.jpg', 'venice': 'venice.jpg',
          'oxford2': 'oxford.jpg', 'reading3': 'reading-corner.jpg', 'reading5': 'reading-street.jpg', 'reading10': 'reading-roof-deck.jpg',
          'reading8': 'reading-interior.jpg', 'grady': 'team/grady-lakamp.jpg', 'logo': 'lv-construction-logo.png'}
for k in list(gen.BLOB):
    gen.BLOB[k] = IMG + (ASSETS[k] if k in ASSETS else 'team/' + k[len('team_'):] + '.jpg')

gen.BLOB['francis'] = IMG + 'francis-rendering.jpg'
gen.BLOB['bonner'] = IMG + 'bonner.jpg'
gen.BLOB['clark'] = IMG + 'crenshaw.jpg'        # Crenshaw (The Clark): the project page's large photo and its card
gen.BLOB['oxhero'] = IMG + 'oxford-sunset.jpg'  # Oxford, the showcase building: the homepage photo
for _slug, _bd in gen2.BUILT.items():           # one page per completed building
    PAGES['Project_' + _slug] = ('/projects/' + _slug, 'projects-' + _slug + '.html', f'{_bd["name"]}, {_bd["hood"]} | LV Construction',
                                 f'{_bd["addr"]}, {_bd["hood"]}: {_bd["dev_short"]}.')
    for _k in [_bd['hero']] + [g[0] for g in _bd['gal']]:
        if _k.startswith('p_'):
            _, _s, _n = _k.split('_')
            gen.BLOB[_k] = IMG + f'projects/{_s}-{_n}.jpg'
gen.BLOB['kenmore'] = IMG + 'kenmore.jpg'
ONE_PAGER = '/static/site/docs/lv-rom-to-gmp-one-pager-draft.pdf'

gen2.target = lambda key, m: PAGES[key][0]     # links go to real routes instead of canvas artboards

# Schuyler's headshot: drop schuyler-dietz.jpg (square, 600px or more) into static/site/img/team/ and rebuild.
# Until then the photo spaces show the initials on the same tint.
BD_NAME = 'Schuyler Dietz'
BD_HEADSHOT = os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'static', 'site', 'img', 'team', 'schuyler-dietz.jpg'))
BD_SLOT = re.compile(r'<div style="([^"]*)">\[Photo: ' + BD_NAME + r'\]</div>')


def bd_photo(mo):
    st = mo.group(1)
    fixed = re.search(r'width: (\d+)px; height: \d+px', st)
    if BD_HEADSHOT:
        box = f'width: {fixed.group(1)}px; height: {fixed.group(1)}px; flex: none' if fixed else 'width: 100%; aspect-ratio: 1 / 1'
        return f'<img src="{IMG}team/schuyler-dietz.jpg" alt="{BD_NAME}" style="{box}; object-fit: cover; display: block">'
    st = re.sub(r'font-size: \d+px', f'font-size: {34 if fixed else 72}px', st)
    st = re.sub(r'(?<![-\w])color: #[0-9A-Fa-f]{6}', 'color: #0B1833', st)
    return f'<div role="img" aria-label="{BD_NAME}" style="{st}; font-family: \'DM Sans\', Inter, sans-serif; font-weight: 600; letter-spacing: 0.02em">SD</div>'


def body(fn, m):
    b = BD_SLOT.sub(bd_photo, fn(m))
    assert '[Photo: ' + BD_NAME + ']' not in b
    b = gen2.wire(b, m)
    # photos load only when their layout is showing; the logo loads at once
    b = re.sub(r'<img (?![^>]*alt="LV Construction")', '<img loading="lazy" decoding="async" ', b)
    b = b.replace('<img loading="lazy" decoding="async" ', '<img decoding="async" ', 1)     # the first photo on a page is at the top: load it at once
    b = re.sub(r'<a href="#"([^>]*)>Download the one-pager</a>', lambda mo: f'<a href="{ONE_PAGER}"{mo.group(1)}>Download the one-pager</a>', b)

    if m:   # the phone layout is a second copy of the page: keep element ids unique
        b = re.sub(r'\b(id|for|aria-labelledby|aria-describedby|aria-controls)="([^"]+)"', lambda mo: f'{mo.group(1)}="m-{mo.group(2)}"', b)
    assert '/_blob/' not in b and '.dc.html' not in b
    return b


t = gen2.t
SHELL = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="LV Construction">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{image_alt}">
<meta name="twitter:card" content="summary_large_image">
{ld}<link rel="icon" type="image/png" href="/static/site/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=DM+Sans:wght@500;600;700&amp;display=swap">
{head}<link rel="stylesheet" href="/static/site/site.css?v={ver}">
<script src="/static/site/site.js?v={ver}" defer></script>
</head>
<body>
<div class="lv vd">{desktop}</div>
<div class="lv vm">{phone}</div>
</body>
</html>
'''

CSS = f'''/* Written by tools/sitegen/build_site.py. Do not edit by hand. */
html {{ -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }}
body {{ margin: 0; background: {t["bg"]}; }}
.lv {{ width: 100%; box-sizing: border-box; background: {t["bg"]}; color: {t["text"]}; font-family: {gen.FONT}; font-size: 17px; line-height: 1.5; overflow-x: clip; }}
.lv a {{ color: {t["link"]}; }}
.lv a:hover {{ color: {t["linkh"]}; }}
.lv img {{ max-width: 100%; }}
.lv h1, .lv h2 {{ text-wrap: balance; }}
.lv :focus-visible {{ outline: 3px solid #E8935A; outline-offset: 2px; }}
{gen2.NAV_CSS}
/* Two layouts per page: desktop from 900px, phone below. */
.vm {{ display: none; }}
@media (max-width: 899.98px) {{ .vd {{ display: none; }} .vm {{ display: block; }} }}
/* The desktop layout is drawn for 1200px and wider; between 900px and 1199px it is scaled to fit. */
@media (min-width: 900px) and (max-width: 959.98px) {{ .vd {{ zoom: 0.75; }} }}
@media (min-width: 960px) and (max-width: 1019.98px) {{ .vd {{ zoom: 0.80; }} }}
@media (min-width: 1020px) and (max-width: 1079.98px) {{ .vd {{ zoom: 0.85; }} }}
@media (min-width: 1080px) and (max-width: 1139.98px) {{ .vd {{ zoom: 0.90; }} }}
@media (min-width: 1140px) and (max-width: 1199.98px) {{ .vd {{ zoom: 0.95; }} }}
/* On tablets the phone layout is wide: keep headshots from filling the screen. */
@media (min-width: 560px) and (max-width: 899.98px) {{ .vm img[style*="aspect-ratio: 1 / 1"] {{ max-width: 340px; }} }}
@media (prefers-reduced-motion: reduce) {{ .lv * {{ transition: none !important; }} }}
''' + open(os.path.join(HERE, 'extra.css'), encoding='utf-8').read()
JS = open(os.path.join(HERE, 'site.js'), encoding='utf-8').read()
VER = hashlib.sha1((CSS + JS).encode('utf-8')).hexdigest()[:10]      # changes whenever the stylesheet or script changes, so browsers fetch the new one
MAP_HEAD = ('<link rel="stylesheet" href="/static/site/vendor/leaflet/leaflet.css">\n<script src="/static/site/vendor/leaflet/leaflet.js" defer></script>\n')


# Share previews and search engines need full addresses. The preview site carries the same ones: it tells search engines to stay out.
SITE = 'https://lvllc.com'
SHARE = {'Home': ('home', 'Oxford seen from above at sunset'), 'Projects': ('projects', 'Oxford seen from above at sunset'),
         'Affordable': ('affordable', 'Rendering of 2859 Francis Ave'),
         **{'Project_' + _s: (_s, _b['hero_alt'].split(':')[0]) for _s, _b in gen2.BUILT.items()}}
COMPANY = {'@context': 'https://schema.org', '@type': 'GeneralContractor', 'name': 'LV Construction', 'url': SITE + '/',
           'logo': SITE + IMG + 'lv-construction-logo.png', 'image': SITE + IMG + 'share/home.jpg',
           'description': 'General contractor for wood-frame apartment and tax credit housing in Los Angeles.',
           'address': {'@type': 'PostalAddress', 'streetAddress': '560 Riverdale Dr', 'addressLocality': 'Glendale', 'addressRegion': 'CA',
                       'postalCode': '91204', 'addressCountry': 'US'},
           'areaServed': {'@type': 'City', 'name': 'Los Angeles'},
           'parentOrganization': {'@type': 'Organization', 'name': 'Six Peak Capital', 'url': gen2.SIXPEAK}}


def shell(title, desc, d, p, key=None, route=None):
    pic, alt = SHARE.get(key, SHARE['Home'])
    ld = ('<script type="application/ld+json">' + json.dumps(COMPANY, separators=(',', ':')) + '</script>\n') if key == 'Home' else ''
    return SHELL.format(title=html.escape(title), desc=html.escape(desc, quote=True), desktop=d, phone=p, ver=VER,
                        url=SITE + (route or '/'), image=f'{SITE}{IMG}share/{pic}.jpg', image_alt=html.escape(alt, quote=True), ld=ld,
                        head=MAP_HEAD if 'data-lvmap' in d else '')


def main():
    os.makedirs(os.path.join(ROOT, 'site'), exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'static', 'site'), exist_ok=True)
    used, dead = set(), {}
    for key, name, fn in gen2.PAGES:
        route, fname, title, desc = PAGES[key]
        d, p = body(fn, False), body(fn, True)
        page = shell(title, desc, d, p, key, route)
        assert '—' not in page, key
        open(os.path.join(ROOT, 'site', fname), 'w', encoding='utf-8').write(page)
        used |= set(re.findall(r'/static/site/img/([^"\') ,]+)', page))     # a srcset lists several files, separated by a width and a comma
        dead[fname] = sorted(set(re.findall(r'<a href="#"[^>]*>(?:<svg.*?</svg>)?([^<]{0,60})', d)))
        print(f'{route:22s} site/{fname:24s} {len(page) // 1024:4d} KB')
    open(os.path.join(ROOT, 'static', 'site', 'site.css'), 'w', encoding='utf-8').write(CSS)
    open(os.path.join(ROOT, 'static', 'site', 'site.js'), 'w', encoding='utf-8').write(JS)
    nf = lambda m: (gen2.nav(m, None) + gen2.sec(t, m, gen2.head(m, 'Page not found', 'That page is not here.', 'It may have moved when the site was rebuilt.')
                    + '<div style="height: 28px"></div>' + gen2.btn(t, m, 'Projects') + '&nbsp; ' + gen2.btn(t, m, 'Contact us', primary=False)) + gen.footer(t, m))
    open(os.path.join(ROOT, 'site', '404.html'), 'w', encoding='utf-8').write(
        re.sub(r'<link rel="canonical"[^>]*>\n(?:<meta (?:property="og:|name="twitter:)[^>]*>\n)*', '<meta name="robots" content="noindex">\n',
               shell('Page not found | LV Construction', 'Page not found.', body(nf, False), body(nf, True))))
    # the list of pages for search engines
    today = datetime.date.today().isoformat()
    urls = ''.join(f'  <url><loc>{SITE}{PAGES[key][0]}</loc><lastmod>{today}</lastmod></url>\n' for key, _, _ in gen2.PAGES)
    open(os.path.join(ROOT, 'site', 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    missing = sorted(u for u in used if not os.path.exists(os.path.join(ROOT, 'static', 'site', 'img', u)))
    print('images used:', len(used), '| missing files:', missing or 'none')
    print('links that lead nowhere yet:')
    for f, labels in dead.items():
        if labels:
            print(' ', f, labels)


if __name__ == '__main__':
    main()
