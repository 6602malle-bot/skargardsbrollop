"""Lägger in ändringar från artefaktens databas i den publika kopian (pub/places.json).

Användning: python3 tools/sync.py db.json && python3 tools/build.py
db.json är en lista av {"id": ..., "data": {...}} från samlingen "places".
En plats med "deleted": true tas bort. Bilder (images/<id>) följer inte med till Git."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'pub', 'places.json')
pub = json.load(open(P)); by = {p['id']: p for p in pub['places']}
docs = json.load(open(sys.argv[1]))
KEEP = ['name', 'type', 'region', 'area', 'lat', 'lng', 'guests', 'stay', 'boat', 'web', 'profile', 'email', 'instagram', 'src', 'desc', 'tags', 'published']
added = changed = removed = 0
for d in docs:
    i, x = d['id'], d.get('data') or {}
    if x.get('deleted'):
        removed += by.pop(i, None) is not None; continue
    new = {**by.get(i, {'id': i}), **{k: x[k] for k in KEEP if k in x}}
    if i not in by: added += 1
    elif new != by[i]: changed += 1
    by[i] = new
pub['places'] = sorted(by.values(), key=lambda p: (p['region'], p['name']))
json.dump(pub, open(P, 'w'), ensure_ascii=False, indent=1)
print(f'{added} nya, {changed} ändrade, {removed} borttagna – {len(by)} platser')
