"""Lägger in ändringar från artefaktens databas i den publika kopian (pub/).

Användning: python3 tools/sync.py db.json && python3 tools/build.py
db.json: {"places": [{"id", "data"}], "site": {...}, "images": {"<bild-id eller asset-id>": "data:image/jpeg;base64,… eller sökväg till nedladdad fil"}}
- En plats med "deleted": true tas bort.
- Uppladdade bilder sparas som pub/img/<id>.jpg (platser) och pub/hero.jpg (startsidan)."""
import base64, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'pub', 'places.json')
pub = json.load(open(P)); by = {p['id']: p for p in pub['places']}
db = json.load(open(sys.argv[1])); images = db.get('images', {})
def save_img(key, rel):
    data = images.get(key, '') or ''
    path = os.path.join(ROOT, 'pub', rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    if data.startswith('data:image/'): open(path, 'wb').write(base64.b64decode(data.split(',', 1)[1])); return True
    if data and os.path.isfile(data): open(path, 'wb').write(open(data, 'rb').read()); return True
    return False
KEEP = ['name', 'type', 'region', 'area', 'lat', 'lng', 'guests', 'stay', 'boat', 'web', 'profile', 'email', 'instagram', 'src', 'desc', 'tags', 'published', 'imgUrl', 'premium', 'pt', 'transit']
added = changed = removed = 0
for d in db.get('places', []):
    i, x = d['id'], d.get('data') or {}
    if x.get('deleted'):
        removed += by.pop(i, None) is not None; continue
    new = {**by.get(i, {'id': i}), **{k: x[k] for k in KEEP if k in x}}
    if x.get('imgAsset') and save_img(x['imgAsset'], f'img/{i}.jpg'): new['imgSrc'] = f'pub/img/{i}.jpg'
    elif 'img' in x:
        if x['img'] and save_img(x['img'], f'img/{i}.jpg'): new['imgSrc'] = f'pub/img/{i}.jpg'
        elif not x['img']: new.pop('imgSrc', None)
    if 'gallery' in x:
        gal = []
        for n, g in enumerate(x.get('gallery') or []):
            key = g.get('asset') or g.get('img')
            if key and (save_img(key, f'img/{i}-{n + 2}.jpg') or os.path.isfile(os.path.join(ROOT, 'pub', 'img', f'{i}-{n + 2}.jpg'))): gal.append({'src': f'pub/img/{i}-{n + 2}.jpg'})
            elif str(g.get('src', '')).startswith('pub/'): gal.append({'src': g['src']})
        new['gallery'] = gal
    if i not in by: added += 1
    elif new != by[i]: changed += 1
    by[i] = new
site = db.get('site') or {}
st = pub.setdefault('site', {})
for k in ('heroPos', 'heroUrl', 'goatcounter', 'cartoKey', 'trackingHead', 'trackingBody', 'trackingConsent', 'mapWidth'):
    if k in site: st[k] = site[k]
if site.get('heroAsset') and save_img(site['heroAsset'], 'hero.jpg'): st['heroSrc'] = 'pub/hero.jpg'
elif 'heroImg' in site:
    if site['heroImg'] and save_img(site['heroImg'], 'hero.jpg'): st['heroSrc'] = 'pub/hero.jpg'
    elif not site['heroImg']: st.pop('heroSrc', None)
pub['places'] = sorted(by.values(), key=lambda p: (p['region'], p['name']))
json.dump(pub, open(P, 'w'), ensure_ascii=False, indent=1)
print(f'{added} nya, {changed} ändrade, {removed} borttagna – {len(by)} platser')
