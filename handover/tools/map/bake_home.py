#!/usr/bin/env python3
"""Bake the real coast around Kuakata into public/world/home.bin. Already done: run it again only to change the area or the scale.

  python3 bake_home.py geoBoundaries-BGD-ADM4.geojson OUT_FOLDER

Source: geoBoundaries gbOpen BGD ADM4 (Bangladesh Bureau of Statistics, OCHA ROAP), CC BY 3.0 IGO, 341 MB, not included here.
Needs numpy, scipy, opencv-python and shapely. 1 game metre = 10 real metres, +x east, +z south, origin at Kuakata beach (21.8211 N, 90.1197 E).
home.bin is raw int16, little endian, row by row from the north-west corner: signed distance to the shore in game metres x 8. Water is positive."""
import json, math, sys, os
import numpy as np, cv2
from scipy.ndimage import distance_transform_edt as edt
from shapely.geometry import shape, box, LineString, MultiLineString
from shapely.ops import unary_union, linemerge

SRC, OUT = sys.argv[1:3]
LON0, LAT0, SCALE = 90.1197, 21.8211, 10.0
KX, KY = 111320 * math.cos(math.radians(LAT0)) / SCALE, 110700 / SCALE
X0, Z0, CELL, W, H = -3840, -3520, 8, 1280, 832            # 10,240 x 6,656 game metres
to = lambda lon, lat: ((np.asarray(lon) - LON0) * KX, -(np.asarray(lat) - LAT0) * KY)
win = box(LON0 + (X0 - 400) / KX, LAT0 - (Z0 + H * CELL + 400) / KY, LON0 + (X0 + W * CELL + 400) / KX, LAT0 - (Z0 - 400) / KY)

units = {}
for line in open(SRC, encoding='utf-8'):
    if line.startswith('{ "type": "Feature",'):
        f = json.loads(line.rstrip().rstrip(',')); g = shape(f['geometry'])
        if g.intersects(win): units.setdefault(f['properties']['shapeName'], []).append(g.buffer(0).intersection(win))
units = {k: unary_union(v) for k, v in units.items()}; land = unary_union(list(units.values()))

UP = 4                                                      # draw four times finer, then measure distance
def px(c): x, z = to([p[0] for p in c], [p[1] for p in c]); return (np.stack([(x - X0) / CELL * UP, (z - Z0) / CELL * UP], 1) * 16).round().astype(np.int32)
m = np.zeros((H * UP, W * UP), np.uint8)
for g in getattr(land, 'geoms', [land]):
    cv2.fillPoly(m, [px(g.exterior.coords)] + [px(r.coords) for r in g.interiors], 255, shift=4)
fine = CELL / UP; water = m == 0

# Small channels would vanish at 1:10, so they are widened by a curve: w = max(real, 44 x (real x 10 / 250) ^ 0.5), up to 130 m. Wide water is left alone.
dw = edt(water) * fine; ridge = water & (dw >= cv2.dilate(dw.astype(np.float32), np.ones((3, 3)))) & (dw < 45) & (dw > 1.2)
ys, xs = np.nonzero(ridge)
for y, x in zip(ys, xs):
    w = dw[y, x] * 2; t = min(130, 44 * (w * 10 / 250) ** .5)
    if t > w: cv2.circle(m, (int(x), int(y)), int(t / 2 / fine), 0, -1)

# The Khaprabhanga (Shibbaria) canal past Alipur and Mohipur is not cut out of the source. Union borders follow it, so it is carved along the border.
south = unary_union([units[k] for k in ('Lata Chapli', 'Dhulasar')]); north = unary_union([units[k] for k in ('Khaprabhanga', 'Dalbuganj', 'Baliatali', 'Mithaganj') if k in units])
edge = south.buffer(2e-4).boundary.intersection(north.buffer(2e-4)); line = linemerge(edge) if isinstance(edge, MultiLineString) else edge
pen = int(52 / fine); ends = []
for lo, hi in ((-400, 590), (1060, 1600)):                  # between these the border leaves the river, so the two ends are joined with a gentle curve
    part = line.intersection(box(LON0 + lo / KX, LAT0 - .2, LON0 + hi / KX, LAT0 + .2)); P = []
    for l in getattr(part, 'geoms', [part]):
        if isinstance(l, LineString): cv2.polylines(m, [px(l.coords)], False, 0, pen, shift=4); P += list(l.coords)
    ends.append(max(P) if lo < 0 else min(P))
(a, b), (c, d) = ends; mid = [(a + (c - a) * t, b + (d - b) * t + .004 * math.sin(t * math.pi * 2)) for t in np.linspace(0, 1, 24)]; cv2.polylines(m, [px(mid)], False, 0, pen, shift=4)

water = m == 0
sd = np.where(water, edt(water), -edt(~water)) * fine
sd = cv2.GaussianBlur(sd.astype(np.float32), (0, 0), UP * .8)
sd = sd.reshape(H, UP, W, UP).mean((1, 3))
os.makedirs(OUT, exist_ok=True); (np.clip(np.round(sd * 8), -32000, 32000)).astype('<i2').tofile(os.path.join(OUT, 'home.bin'))
json.dump(dict(x0=X0, z0=Z0, cell=CELL, w=W, h=H, unit=8, scale='1 game metre = 10 real metres', origin=dict(lat=LAT0, lon=LON0), source='geoBoundaries gbOpen BGD ADM4, Bangladesh Bureau of Statistics and OCHA ROAP, CC BY 3.0 IGO'), open(os.path.join(OUT, 'home.json'), 'w'), indent=1)
cv2.imwrite(os.path.join('/tmp', 'home.png'), np.where((sd > 0)[..., None], np.array([150, 120, 80], np.uint8), np.array([120, 170, 150], np.uint8)).astype(np.uint8))
print('water', round(float((sd > 0).mean()), 2), 'range', sd.min(), sd.max())
