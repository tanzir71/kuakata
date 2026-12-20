#!/usr/bin/env python3
"""Turn transparent renders into pixel sprites: few colours, hard edges, one-pixel ink outline.

  python3 sprites.py RENDERS OUT --prefix boat_c_ --box 44x32
  python3 sprites.py RENDERS OUT --prefix face_c_ --height 18 --crop 0,0.38

Each sprite is written at twice its size, so one sprite pixel is 2 px. Show it at that size and never scale it.
For another size, run again with another --box. Needs numpy and opencv-python."""
import argparse, os
import cv2, numpy as np

INK = (0x2E, 0x2A, 0x0E)  # BGR of #0E2A2E

def sprite(src, dst, box=None, height=None, crop=None, up=2, colours=22):
    im = cv2.imread(src, cv2.IMREAD_UNCHANGED)
    if im is None or im.ndim < 3 or im.shape[2] < 4: raise SystemExit(f'{src}: needs a PNG with transparency')
    a = im[..., 3]; ys, xs = np.nonzero(a > 200); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    if crop:
        h = y1 - y0; y0, y1 = int(y0 + h * crop[0]), int(y0 + h * crop[1]); sub = np.nonzero((a[y0:y1] > 200).any(0))[0]; x0, x1 = sub.min(), sub.max() + 1
    im = im[y0:y1, x0:x1].astype(np.float32)
    s = height / (y1 - y0) if height else min(box[0] / (x1 - x0), box[1] / (y1 - y0)); w, h = max(1, round((x1 - x0) * s)), max(1, round((y1 - y0) * s))
    al = im[..., 3:] / 255; pm = cv2.resize(im[..., :3] * al, (w, h), interpolation=cv2.INTER_AREA).reshape(h, w, 3); A = cv2.resize(al, (w, h), interpolation=cv2.INTER_AREA).reshape(h, w)
    col = pm / np.maximum(A[..., None], 1e-3); on = A > .62; px = col[on].astype(np.float32)
    _, lab, cen = cv2.kmeans(px, min(colours, len(px)), None, (3, 40, .5), 3, cv2.KMEANS_PP_CENTERS)
    cen = cen.clip(0, 255); g = cen.mean(1, keepdims=True); cen = (cen - g) * 1.18 + g; cen = ((cen - 128) * 1.1 + 134).clip(0, 255)   # small sprites need a little more colour and contrast
    out = np.zeros((h + 2, w + 2, 4), np.uint8); q = np.zeros((h, w, 3)); q[on] = cen[lab[:, 0]]; out[1:-1, 1:-1, :3] = q; out[1:-1, 1:-1, 3] = on * 255
    m = (out[..., 3] > 0).astype(np.uint8); edge = (cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & (m == 0); out[edge] = (*INK, 255)
    cv2.imwrite(dst, cv2.resize(out, None, fx=up, fy=up, interpolation=cv2.INTER_NEAREST)); return out.shape[1] * up, out.shape[0] * up

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('renders'); p.add_argument('out'); p.add_argument('--prefix', default='')
    g = p.add_mutually_exclusive_group(required=True); g.add_argument('--box', help='WxH in sprite pixels'); g.add_argument('--height', type=int, help='height in sprite pixels')
    p.add_argument('--crop', help='top,bottom as shares of the height, 0,0.38 for a face'); p.add_argument('--colours', type=int, default=22); a = p.parse_args()
    cv2.setRNGSeed(3); os.makedirs(a.out, exist_ok=True)
    for f in sorted(os.listdir(a.renders)):
        if f.lower().endswith('.png'): print(a.prefix + f, *sprite(os.path.join(a.renders, f), os.path.join(a.out, a.prefix + f), tuple(map(int, a.box.split('x'))) if a.box else None, a.height, tuple(map(float, a.crop.split(','))) if a.crop else None, colours=a.colours))
