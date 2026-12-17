import json, math
from shapely.geometry import shape, box, mapping
from shapely.ops import unary_union
BB = (10.3, 54.9, 24.8, 69.3)   # lon/lat
LAT0 = 62.0; K = math.cos(math.radians(LAT0))
W = 1000.0
sx = W / ((BB[2]-BB[0])*K)
H = (BB[3]-BB[1]) * sx
def P(lon, lat): return ((lon-BB[0])*K*sx, (BB[3]-lat)*sx)
clip = box(*BB)
def load(f): return json.load(open(f))['features']
def geoms(feats, flt=lambda p: True):
    out = []
    for f in feats:
        if not flt(f['properties']): continue
        g = shape(f['geometry'])
        if not g.intersects(clip): continue
        out.append(g.intersection(clip))
    return out
land = unary_union(geoms(load('/tmp/ne_10m_land.json')) + geoms(load('/tmp/ne_10m_minor_islands.json')))
swe = unary_union(geoms(load('/tmp/ne.json'), lambda p: p.get('ADM0_A3') == 'SWE'))
lakes = unary_union(geoms(load('/tmp/ne_10m_lakes.json')))
def path(g, tol):
    g = g.simplify(tol, preserve_topology=True)
    polys = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
    d = []
    for p in polys:
        if p.geom_type != 'Polygon' or p.area < tol*tol*0.6: continue
        for ring in [p.exterior] + list(p.interiors):
            pts = [P(x, y) for x, y in ring.coords]
            d.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts[:-1]) + 'Z')
    return ''.join(d)
T = 0.004
sl = land.intersection(swe.buffer(0.25))
out = {'w': W, 'h': round(H, 1), 'bb': BB, 'lat0': LAT0,
       'land': path(land.difference(sl), T*2),
       'swe': path(sl, T),
       'lakes': path(lakes.intersection(swe.buffer(0.05)), T*2)}
json.dump(out, open('pub/map.json', 'w'))
print({k: len(v) for k, v in out.items() if isinstance(v, str)}, out['h'])
