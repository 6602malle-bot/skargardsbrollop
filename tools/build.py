"""Bygger Skärgårdsbröllop för GitHub Pages ur src/index.html och pub/places.json.

- index.html: publikt läge utan admin, riktig karta (Leaflet + OpenStreetMap),
  SEO-huvud (meta, Open Graph, Twitter, JSON-LD) och förrenderat innehåll.
- plats/<id>/ och skargard/<id>/: en indexerbar sida per plats och per skärgård.
- og/site.jpg, sitemap.xml, robots.txt, .nojekyll.
Webbadressen ställs in i tools/site.json."""
import html, json, os, re
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = json.load(open(os.path.join(ROOT, 'tools', 'site.json')))['url'].rstrip('/') + '/'
E = lambda s: html.escape(str(s or ''), quote=True)
data = json.load(open(os.path.join(ROOT, 'pub', 'places.json')))
REG, TYPES = data['regions'], data['types']
places = sorted([p for p in data['places'] if p.get('published', True)], key=lambda p: p['name'])
SRC = open(os.path.join(ROOT, 'src', 'index.html')).read()
TODAY = date.today().isoformat()
NAME = 'Skärgårdsbröllop'
DESC = 'Hitta bröllopslokaler, hotell, båtar och leverantörer för ett bröllop i skärgården – Stockholm, Bohuslän och Göteborg, Höga Kusten, Blekinge, Gotland och Östgötaskärgården. Allt på en karta.'
UTM = lambda u, c: (u + ('&' if '?' in u else '?') + f'utm_source=brollopsguiden&utm_medium=destination_site&utm_campaign=skargardsbrollop&utm_content={c}') if u and 'brollopsguiden.com' in u else u

# ---------- delningsbild ----------
from PIL import Image, ImageDraw, ImageFont
os.makedirs(os.path.join(ROOT, 'og'), exist_ok=True)
def font(size, serif=True):
    for f in (['/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'] if serif else ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']):
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()
def og():
    W, H = 1200, 630; im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    m = json.load(open(os.path.join(ROOT, 'pub', 'map.json')))
    # liten Sverigesiluett till höger
    sc = 560 / m['h']; ox = 760
    for part in re.findall(r'M([^Z]+)Z', m['swe']):
        pts = [(ox + float(a) * sc, 35 + float(b) * sc) for a, b in (q.split(',') for q in part.split('L'))]
        if len(pts) > 2: d.polygon(pts, fill=(255, 255, 255), outline=(0, 0, 0))
    K = __import__('math').cos(__import__('math').radians(m['lat0'])); sx = m['w'] / ((m['bb'][2] - m['bb'][0]) * K)
    for p in places:
        x = ox + (p['lng'] - m['bb'][0]) * K * sx * sc; y = 35 + (m['bb'][3] - p['lat']) * sx * sc; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(0, 0, 0))
    d.rectangle((0, 0, W, 34), fill=(0, 0, 0)); d.text((60, 9), 'BRÖLLOPSGUIDEN · BRÖLLOP I SVERIGES SKÄRGÅRDAR', font=font(15, False), fill=(255, 255, 255))
    try: logo = Image.open(os.path.join(ROOT, 'pub', 'logo.png')).convert('RGBA'); logo = logo.resize((int(logo.width * 70 / logo.height), 70)); im.paste(logo, (60, 110), logo)
    except Exception: pass
    d.text((60, 220), 'Skärgårds-', font=font(96), fill=(0, 0, 0)); d.text((60, 330), 'bröllop', font=font(96), fill=(0, 0, 0))
    d.text((60, 480), f'{len(places)} lokaler, hotell och leverantörer', font=font(30), fill=(85, 82, 76)); d.text((60, 522), 'i sex skärgårdar – på en karta', font=font(30), fill=(85, 82, 76))
    im.save(os.path.join(ROOT, 'og', 'site.jpg'), 'JPEG', quality=86)
og()

LEAF = '''<link rel="stylesheet" href="{B}vendor/leaflet.css">
<link rel="stylesheet" href="{B}vendor/MarkerCluster.css">
<script src="{B}vendor/leaflet.js"></script>
<script src="{B}vendor/leaflet.markercluster.js"></script>
<style>
.leaflet-container{font:inherit;background:#e6e4df}
.leaflet-tile-pane{filter:grayscale(1) contrast(1.05)}
.leaflet-bar a{border-radius:0!important;color:#000}
.leaflet-bar{border:1px solid #000!important;border-radius:0!important;box-shadow:none!important}
.marker-cluster{background:rgba(0,0,0,.18)!important;border-radius:50%}
.marker-cluster div{background:#000!important;color:#fff;font:600 13px/30px Inter,sans-serif;border-radius:50%;width:30px;height:30px;margin:5px;text-align:center}
.lpop .leaflet-popup-content-wrapper{border-radius:0;padding:0;overflow:hidden}
.lpop .leaflet-popup-content{margin:0;width:270px!important}
.lpop .pop:after{display:none}
.lpop a.leaflet-popup-close-button{display:none}
.leaflet-marker-icon .pin{display:block}
</style>'''
FAV = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23000'/%3E%3Cpath d='M32 54S16 37 16 26a16 16 0 0 1 32 0c0 11-16 28-16 28z' fill='%23fff'/%3E%3C/svg%3E"

def head(title, desc, url, extra='', image=None):
    image = image or URL + 'og/site.jpg'
    return f'''<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{E(url)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME} – Bröllopsguiden"><meta property="og:locale" content="sv_SE">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{E(url)}">
<meta property="og:image" content="{E(image)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{E(image)}">
<meta name="theme-color" content="#000000"><link rel="icon" href="{FAV}">
{extra}'''
def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
SCHEMA = {'lokal': 'EventVenue', 'hotell': 'Hotel', 'restaurang': 'Restaurant', 'bat': 'BoatTerminal', 'vigsel': 'Church', 'florist': 'Florist', 'planering': 'LocalBusiness'}
pimg = lambda p: (URL + p['imgSrc']) if p.get('imgSrc') else p.get('imgUrl') or ''
def place_ld(p):
    o = {'@type': SCHEMA.get(p['type'], 'LocalBusiness'), 'name': p['name'], 'description': p.get('desc', ''), 'url': URL + f"plats/{p['id']}/",
         'geo': {'@type': 'GeoCoordinates', 'latitude': p['lat'], 'longitude': p['lng']},
         'address': {'@type': 'PostalAddress', 'addressLocality': p.get('area', ''), 'addressRegion': REG.get(p['region'], {}).get('name', ''), 'addressCountry': 'SE'}}
    same = [u for u in (p.get('web'), p.get('profile')) if u]
    if same: o['sameAs'] = same
    if p.get('guests'): o['maximumAttendeeCapacity'] = p['guests']
    if pimg(p): o['image'] = pimg(p)
    return o

def page(headhtml, body, base='', start=''):
    s = SRC
    s = re.sub(r'<title>.*?</title>\n', '', s, flags=re.S)
    s = re.sub(r'<meta name="(claude:search|description)"[^>]*>\n', '', s)
    s = s.replace('<!--HEAD-->', (f'<base href="{base}">\n' if base else '') + headhtml + LEAF.replace('{B}', ''))
    s = s.replace('/*STATIC*/', 'window.SKG_STATIC = true;' + (f" if (!location.hash) history.replaceState(null, '', '#{start}');" if start else ''))
    s = s.replace('<a href="#admin" data-nav="admin" id="nav-admin" hidden>Admin</a>', '<span id="nav-admin" hidden></span>')
    s = s.replace('<main id="app"><!--PRERENDER--></main>', f'<main id="app">{body}</main>')
    return s
def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True); open(p, 'w').write(s)
def plist(items, pre=''):
    return '<ul>' + ''.join(f'<li><a href="{pre}plats/{p["id"]}/">{E(p["name"])}</a> – {E(TYPES.get(p["type"], p["type"]))}, {E(p["area"])}</li>' for p in items) + '</ul>'

# ---------- startsida ----------
body = f'<div class="wrap" style="padding:40px 0"><h1>{NAME}</h1><p>{E(DESC)}</p>' + ''.join(
    f'<h2><a href="skargard/{k}/">{E(r["name"])}</a></h2><p>{E(r["desc"])}</p>' + plist([p for p in places if p['region'] == k]) for k, r in REG.items()) + '</div>'
J = ld({'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebSite', '@id': URL + '#site', 'name': NAME, 'url': URL, 'inLanguage': 'sv-SE', 'publisher': {'@type': 'Organization', 'name': 'Bröllopsguiden', 'url': 'https://brollopsguiden.se/'}},
    {'@type': 'ItemList', 'name': 'Bröllopslokaler och leverantörer i Sveriges skärgårdar', 'numberOfItems': len(places),
     'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': URL + f"plats/{p['id']}/", 'name': p['name']} for i, p in enumerate(places)]}]})
write('index.html', page(head(f'{NAME} – bröllopslokaler och leverantörer i Sveriges skärgårdar', DESC, URL, J), body))

# ---------- skärgårdar ----------
urls = [(URL, '1.0')]
for k, r in REG.items():
    items = [p for p in places if p['region'] == k]; u = URL + f'skargard/{k}/'
    t = f'Bröllop i {r["name"]} – {len(items)} lokaler och leverantörer | {NAME}'
    d = f'{r["desc"]} Hitta bröllopslokaler, hotell, båtar och leverantörer i {r["name"]} på kartan.'
    j = ld({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': t, 'url': u, 'isPartOf': {'@id': URL + '#site'}, 'about': {'@type': 'Place', 'name': r['name'], 'geo': {'@type': 'GeoCoordinates', 'latitude': r['lat'], 'longitude': r['lng']}}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': URL}, {'@type': 'ListItem', 'position': 2, 'name': r['name'], 'item': u}]},
        {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': place_ld(p)} for i, p in enumerate(items)]}]})
    cr = r.get('credit') or {}
    b = f'<div class="wrap" style="padding:40px 0"><p><a href="./">{NAME}</a></p><h1>Bröllop i {E(r["name"])}</h1><p>{E(r["desc"])}</p>{plist(items)}' + (f'<p><small>Bild: {E(cr.get("caption"))} – foto {E(cr.get("author"))}, {E(cr.get("license"))}, <a href="{E(cr.get("source"))}">Wikimedia Commons</a></small></p>' if cr else '') + '</div>'
    write(f'skargard/{k}/index.html', page(head(t, d, u, j, URL + r['img'] if r.get('img') else None), b, base='../../', start=f'region/{k}')); urls.append((u, '0.8'))

# ---------- platser ----------
for p in places:
    u = URL + f"plats/{p['id']}/"; r = REG.get(p['region'], {}); tn = TYPES.get(p['type'], p['type'])
    t = f"{p['name']} – {tn.lower()} i {p['area']} | {NAME}"
    d = (p.get('desc') or '')[:300]
    j = ld({'@context': 'https://schema.org', '@graph': [dict(place_ld(p), **{'@context': None} if False else {}),
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': URL},
         {'@type': 'ListItem', 'position': 2, 'name': r.get('name', ''), 'item': URL + f"skargard/{p['region']}/"}, {'@type': 'ListItem', 'position': 3, 'name': p['name'], 'item': u}]}]})
    links = ''.join(f'<li><a href="{E(UTM(x, "seo-" + p["id"]) if k == "profile" else x)}" rel="noopener">{lbl}</a></li>' for k, lbl in (('profile', 'Profil på Bröllopsguiden'), ('web', 'Webbplats')) if (x := p.get(k)))
    b = (f'<div class="wrap" style="padding:40px 0"><p><a href="./">{NAME}</a> › <a href="skargard/{p["region"]}/">{E(r.get("name", ""))}</a></p>'
         f'<h1>{E(p["name"])}</h1><p>{E(tn)} · {E(p["area"])} · {E(r.get("name", ""))}</p><p>{E(p.get("desc"))}</p>'
         + (f'<p>Upp till {p["guests"]} gäster.</p>' if p.get('guests') else '') + (f'<h2>Så tar ni er dit</h2><p>{E(p["transit"])}</p>' if p.get('transit') else '') + f'<ul>{links}</ul></div>')
    write(f"plats/{p['id']}/index.html", page(head(t, d, u, j, pimg(p)), b, base='../../', start=f"plats/{p['id']}")); urls.append((u, '0.6'))

write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{E(u)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n')
write('.nojekyll', '')
print(f'{len(places)} platser, {len(REG)} skärgårdar, {len(urls)} sidor')
