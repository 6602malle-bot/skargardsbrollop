"""Bygger Skärgårdsbröllop för GitHub Pages ur src/index.html och pub/places.json.

- index.html: publikt läge utan admin, riktig karta (Leaflet + OpenStreetMap),
  SEO-huvud (meta, Open Graph, Twitter, JSON-LD) och förrenderat innehåll.
- plats/<id>/ och skargard/<id>/: en indexerbar sida per plats och per skärgård.
- og/site.jpg, sitemap.xml, robots.txt, .nojekyll.
Webbadressen ställs in i tools/site.json."""
import html, json, os, re
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, 'tools', 'site.json')))
SITE = (json.load(open(os.path.join(ROOT, 'pub', 'places.json'))).get('site') or {})
# Inställningar från artefaktens Admin (synkade till pub/places.json) går före tools/site.json
CFG.setdefault('tiles', {})
if SITE.get('cartoKey'): CFG['tiles'] = {**CFG['tiles'], 'provider': 'carto', 'key': SITE['cartoKey']}
if SITE.get('goatcounter'): CFG['goatcounter'] = SITE['goatcounter']
URL = CFG['url'].rstrip('/') + '/'
# Kartbilder: CARTO med egen nyckel om den finns i site.json, annars OpenStreetMaps standardservrar.
_t = CFG.get('tiles') or {}
if _t.get('provider') == 'carto' and _t.get('key'):
    TILES = {'url': f"https://basemaps.cartocdn.com/rastertiles/{_t.get('style', 'light_all')}/{{z}}/{{x}}/{{y}}.png?key={_t['key']}", 'maxZoom': 20, 'maxNativeZoom': 18,
             'attribution': '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>-bidragsgivare, © <a href="https://carto.com/attribution/">CARTO</a>'}
else:
    TILES = {'url': 'https://tile.openstreetmap.org/{z}/{x}/{y}.png', 'maxZoom': 19, 'maxNativeZoom': 19,
             'attribution': '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>-bidragsgivare'}
GC = (CFG.get('goatcounter') or '').strip()
# Egen spårningskod från Admin. Med samtycke: koden ligger i <template> och körs först när besökaren sagt ja.
TH, TB = (SITE.get('trackingHead') or '').strip(), (SITE.get('trackingBody') or '').strip()
CONSENT = '''<template id="skg-track-head">{head}</template><template id="skg-track-body">{body}</template>
<div id="skg-consent" hidden style="position:fixed;left:16px;right:16px;bottom:16px;z-index:300;max-width:560px;margin:0 auto;background:#000;color:#fff;padding:18px 20px;font:15px/1.5 Inter,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.35)">
<p style="margin:0 0 12px">Vi vill använda kakor för att förstå hur sajten används. Är det okej?</p>
<button type="button" data-c="yes" style="background:#fff;color:#000;border:0;padding:10px 18px;font:600 12px/1 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer">Godkänn</button>
<button type="button" data-c="no" style="background:transparent;color:#fff;border:1px solid #fff;padding:10px 18px;font:600 12px/1 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer;margin-left:8px">Nej tack</button></div>
<script>(function(){{
function run(id,target){{var t=document.getElementById(id);if(!t)return;var f=t.content.cloneNode(true);f.querySelectorAll('script').forEach(function(o){{var n=document.createElement('script');for(var i=0;i<o.attributes.length;i++)n.setAttribute(o.attributes[i].name,o.attributes[i].value);n.text=o.textContent;o.replaceWith(n)}});target.appendChild(f)}}
function go(){{run('skg-track-head',document.head);run('skg-track-body',document.body)}}
var c=null;try{{c=localStorage.getItem('skg-consent')}}catch(e){{}}
var l=document.getElementById('cookie-settings');if(l){{l.hidden=false;l.addEventListener('click',function(e){{e.preventDefault();try{{localStorage.removeItem('skg-consent')}}catch(x){{}}location.reload()}})}}
if(c==='yes')go();else if(c!=='no'){{var b=document.getElementById('skg-consent');b.hidden=false;b.addEventListener('click',function(e){{var v=e.target.getAttribute('data-c');if(!v)return;try{{localStorage.setItem('skg-consent',v)}}catch(x){{}}b.hidden=true;if(v==='yes')go()}})}}
}})();</script>
'''

STATS = (f'<script data-goatcounter="https://{GC}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' if GC and __import__('re').fullmatch(r'[a-z0-9-]+', GC) else '')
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
    s = s.replace('<!--HEAD-->', (f'<base href="{base}">\n' if base else '') + headhtml + LEAF.replace('{B}', '') + STATS + (TH + '\n' if TH and SITE.get('trackingConsent') is False else ''))
    s = s.replace('/*STATIC*/', 'window.SKG_STATIC = true; window.SKG_TILES = ' + json.dumps(TILES).replace('<', '\\u003c') + ';' + (f" if (!location.hash) history.replaceState(null, '', '#{start}');" if start else ''))
    s = s.replace('<a href="#admin" data-nav="admin" id="nav-admin" hidden>Admin</a>', '<span id="nav-admin" hidden></span>')
    if (TH or TB) and SITE.get('trackingConsent') is not False:
        s = s.replace('</body>', CONSENT.format(head=TH, body=TB) + '</body>', 1)
    elif TB:
        s = s.replace('<body>', '<body>\n' + TB, 1)
    s = s.replace('<main id="app"><!--PRERENDER--></main>', f'<main id="app">{body}</main>')
    return s
def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True); open(p, 'w').write(s)
def plist(items, pre=''):
    return '<ul>' + ''.join(f'<li><a href="{pre}plats/{p["id"]}/">{E(p["name"])}</a> – {E(TYPES.get(p["type"], p["type"]))}, {E(p["area"])}</li>' for p in items) + '</ul>'


# ---------- GEO: geografiska metataggar och svar som AI-sökmotorer kan citera ----------
ISO = {'stockholm': 'SE-AB', 'vastkusten': 'SE-O', 'hogakusten': 'SE-Y', 'blekinge': 'SE-K', 'gotland': 'SE-I', 'ostergotland': 'SE-E'}
def geo_meta(lat, lng, region, placename):
    return (f'<meta name="geo.region" content="{ISO.get(region, "SE")}"><meta name="geo.placename" content="{E(placename)}">'
            f'<meta name="geo.position" content="{lat:.5f};{lng:.5f}"><meta name="ICBM" content="{lat:.5f}, {lng:.5f}">'
            f'<meta property="place:location:latitude" content="{lat:.5f}"><meta property="place:location:longitude" content="{lng:.5f}">\n')
def faq(qas):
    qas = [(q, a) for q, a in qas if a]
    html_ = '<section><h2>Vanliga frågor</h2>' + ''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in qas) + '</section>'
    return html_, {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qas]}
def facts(p, r, tn):
    rows = [('Typ', tn), ('Ort', p.get('area')), ('Skärgård', r.get('name')), ('Max antal gäster', p.get('guests')),
            ('Boende på plats', 'Ja' if p.get('stay') else 'Nej'), ('Nås med båt', 'Ja' if p.get('boat') else 'Nej'),
            ('Kommunal båt eller färja', 'Ja' if p.get('pt') else 'Nej'), ('Koordinater', f"{p['lat']:.4f}, {p['lng']:.4f}"),
            ('Uppgifterna senast kontrollerade', TODAY)]
    return '<h2>Snabbfakta</h2><dl>' + ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in rows if v not in (None, '')) + '</dl>'

# ---------- startsida ----------
body = f'<div class="wrap" style="padding:40px 0"><h1>{NAME}</h1><p>{E(DESC)}</p>' + ''.join(
    f'<h2><a href="skargard/{k}/">{E(r["name"])}</a></h2><p>{E(r["desc"])}</p>' + plist([p for p in places if p['region'] == k]) for k, r in REG.items()) + '</div>'
J = ld({'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebSite', '@id': URL + '#site', 'name': NAME, 'url': URL, 'inLanguage': 'sv-SE', 'publisher': {'@type': 'Organization', 'name': 'Bröllopsguiden', 'url': 'https://brollopsguiden.se/'}},
    {'@type': 'ItemList', 'name': 'Bröllopslokaler och leverantörer i Sveriges skärgårdar', 'numberOfItems': len(places),
     'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': URL + f"plats/{p['id']}/", 'name': p['name']} for i, p in enumerate(places)]}]})
counts = {k: sum(1 for p in places if p['region'] == k) for k in REG}
hf, hld = faq([
    ('Var kan man gifta sig i skärgården i Sverige?', f"{NAME} listar {len(places)} bröllopslokaler, hotell, båtar och leverantörer i sex skärgårdar: " + ', '.join(f"{REG[k]['name']} ({n})" for k, n in counts.items()) + '.'),
    ('Vilka skärgårdsplatser når gästerna med kollektivtrafik?', 'Med kommunal båt eller avgiftsfri färja når man bland annat ' + ', '.join(p['name'] for p in places if p.get('pt')) + '.'),
    ('Vilka platser har boende för bröllopsgästerna?', ', '.join(p['name'] for p in places if p.get('stay')) + '.'),
    ('Vad ska man tänka på inför ett skärgårdsbröllop?', 'Boka båtar och sista turen hem i god tid, ha en plan för vind och regen, låt gärna bröllopet bli en hel helg med boende, och tänk på att många öar bara har öppet maj–september.'),
])
body = body.replace('</div>', hf + '</div>', 1) if False else body[:-6] + hf + '</div>'
J = J[:-len('</script>')]
J = J.replace(']}', ', ' + json.dumps(hld, ensure_ascii=False).replace('<', '\\u003c') + ']}', 1) if False else J + '</script>' + ld({'@context': 'https://schema.org', **hld})
write('index.html', page(head(f'{NAME} – bröllopslokaler och leverantörer i Sveriges skärgårdar', DESC, URL, geo_meta(62.0, 16.0, '', 'Sverige') + J), body))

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
    rf, rld = faq([
        (f"Vilka bröllopslokaler finns i {r['name']}?", ', '.join(f"{p['name']} ({p['area']})" for p in items) + '.'),
        (f"Kan gästerna åka kollektivt till bröllopet i {r['name']}?", ' '.join(f"{p['name']}: {p['transit']}" for p in items if p.get('pt') and p.get('transit'))),
        (f"Vilka platser i {r['name']} har boende?", ', '.join(p['name'] for p in items if p.get('stay')) + ('.' if any(p.get('stay') for p in items) else '')),
    ])
    j += ld({'@context': 'https://schema.org', **rld})
    cr = r.get('credit') or {}
    b = f'<div class="wrap" style="padding:40px 0"><p><a href="./">{NAME}</a></p><h1>Bröllop i {E(r["name"])}</h1><p>{E(r["desc"])}</p>{plist(items)}{rf}' + (f'<p><small>Bild: {E(cr.get("caption"))} – foto {E(cr.get("author"))}, {E(cr.get("license"))}, <a href="{E(cr.get("source"))}">Wikimedia Commons</a></small></p>' if cr else '') + '</div>'
    write(f'skargard/{k}/index.html', page(head(t, d, u, geo_meta(r['lat'], r['lng'], k, r['name']) + j, URL + r['img'] if r.get('img') else None), b, base='../../', start=f'region/{k}')); urls.append((u, '0.8'))

# ---------- platser ----------
for p in places:
    u = URL + f"plats/{p['id']}/"; r = REG.get(p['region'], {}); tn = TYPES.get(p['type'], p['type'])
    t = f"{p['name']} – {tn.lower()} i {p['area']} | {NAME}"
    d = (p.get('desc') or '')[:300]
    j = ld({'@context': 'https://schema.org', '@graph': [dict(place_ld(p), **{'@context': None} if False else {}),
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': URL},
         {'@type': 'ListItem', 'position': 2, 'name': r.get('name', ''), 'item': URL + f"skargard/{p['region']}/"}, {'@type': 'ListItem', 'position': 3, 'name': p['name'], 'item': u}]}]})
    pf, pld = faq([
        (f"Hur tar man sig till {p['name']}?", p.get('transit') or (f"{p['name']} ligger i {p['area']} i {r.get('name', '')} och nås med bil eller buss." if not p.get('boat') else '')),
        (f"Hur många gäster får plats på {p['name']}?", f"Upp till {p['guests']} gäster enligt platsens egna uppgifter." if p.get('guests') else ''),
        (f"Finns det boende vid {p['name']}?", 'Ja, det finns boende på plats.' if p.get('stay') else ''),
    ])
    if pld['mainEntity']: j += ld({'@context': 'https://schema.org', **pld})
    links = ''.join(f'<li><a href="{E(UTM(x, "seo-" + p["id"]) if k == "profile" else x)}" rel="noopener">{lbl}</a></li>' for k, lbl in (('profile', 'Profil på Bröllopsguiden'), ('web', 'Webbplats')) if (x := p.get(k)))
    b = (f'<div class="wrap" style="padding:40px 0"><p><a href="./">{NAME}</a> › <a href="skargard/{p["region"]}/">{E(r.get("name", ""))}</a></p>'
         f'<h1>{E(p["name"])}</h1><p>{E(tn)} · {E(p["area"])} · {E(r.get("name", ""))}</p><p>{E(p.get("desc"))}</p>'
         + (f'<p>Upp till {p["guests"]} gäster.</p>' if p.get('guests') else '') + (f'<h2>Så tar ni er dit</h2><p>{E(p["transit"])}</p>' if p.get('transit') else '') + f'<ul>{links}</ul>' + facts(p, r, tn) + (pf if pld['mainEntity'] else '') + '</div>')
    write(f"plats/{p['id']}/index.html", page(head(t, d, u, geo_meta(p['lat'], p['lng'], p['region'], f"{p['area']}, {r.get('name', '')}") + j, pimg(p)), b, base='../../', start=f"plats/{p['id']}")); urls.append((u, '0.6'))

write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{E(u)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls) + '</urlset>\n')
AI = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Applebot-Extended', 'CCBot', 'Bingbot']
write('robots.txt', 'User-agent: *\nAllow: /\n\n' + ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in AI) + f'Sitemap: {URL}sitemap.xml\n')
import csv, io
buf = io.StringIO(); w = csv.writer(buf)
w.writerow(['namn', 'typ', 'ort', 'skargard', 'lat', 'lng', 'max_gaster', 'boende', 'nas_med_bat', 'kommunal_bat_farja', 'sa_tar_ni_er_dit', 'beskrivning', 'sida', 'profil', 'webbplats', 'kalla'])
for p in places:
    w.writerow([p['name'], TYPES.get(p['type'], p['type']), p.get('area'), REG.get(p['region'], {}).get('name'), p['lat'], p['lng'], p.get('guests') or '', 'ja' if p.get('stay') else 'nej', 'ja' if p.get('boat') else 'nej', 'ja' if p.get('pt') else 'nej', p.get('transit') or '', p.get('desc') or '', URL + f"plats/{p['id']}/", p.get('profile') or '', p.get('web') or '', p.get('src') or ''])
write('data/platser.csv', buf.getvalue())
llms = [f'# {NAME}', '', f'> {DESC}', '', f'Utgiven av Bröllopsguiden (https://brollopsguiden.se). Uppdaterad {TODAY}. Språk: svenska. Alla platser har koordinater, typ, kapacitet där den är känd, boende och hur man tar sig dit (båt, kommunal färja).', '',
        '## Data', f'- [Alla platser som CSV]({URL}data/platser.csv): namn, typ, ort, skärgård, koordinater, gäster, boende, kollektivtrafik, källa', f'- [Sitemap]({URL}sitemap.xml)', '']
for k, r in REG.items():
    llms += [f"## {r['name']}", f"- [Bröllop i {r['name']}]({URL}skargard/{k}/): {r['desc']}"]
    llms += [f"- [{p['name']}]({URL}plats/{p['id']}/): {TYPES.get(p['type'], p['type'])} i {p['area']}." + (f" Upp till {p['guests']} gäster." if p.get('guests') else '') + (' Boende på plats.' if p.get('stay') else '') + (' Kommunal båt/färja.' if p.get('pt') else '') for p in places if p['region'] == k]
    llms.append('')
write('llms.txt', '\n'.join(llms))
write('.nojekyll', '')
print(f'{len(places)} platser, {len(REG)} skärgårdar, {len(urls)} sidor')
