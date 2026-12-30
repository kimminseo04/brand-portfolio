#!/usr/bin/env python3
"""Owner review fixes on GPT liquor photos, made without an image generator (GPT over its limit, 2026-12-10).

- P-03 FELIZ NOCHE: the liquid read as a neon "love potion". Magenta is pulled toward the pale rosé of real
  hibiscus-infused blanco (less saturation, a touch lighter), strongest inside the bottle; the pink bar behind is
  calmed a little too.
- P-04 SNOW RIOT: thin vertical lettering with an oversized name and no focal point. The old lettering is removed
  and a hanji-paper body label (tools/label_snow.html: bold name, large red 雪 seal, red rules) is wrapped onto the
  bottle's cylinder with the photo's own shading.

Reads the untouched originals in assets/_raw/nocturne/ and writes assets/_edit/nocturne/<name>.jpg; tools/photo_grade.py
grades an _edit file in place of the original when one exists. Delete the _edit file to go back.
  python3 tools/nocturne_fix.py
"""
import os
import subprocess

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'assets', '_raw', 'nocturne')
EDIT = os.path.join(ROOT, 'assets', '_edit', 'nocturne')


def arr(im):
    return np.asarray(im.convert('RGB')).astype(np.float32) / 255.0


def img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))


def hsv(a):
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn + 1e-6
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    return h, (mx - mn) / (mx + 1e-6), mx


def feliz(name, box, src=None):
    """box: the bottle (x0, y0, x1, y1) in this photo's pixels. src: start from an already edited file."""
    a = arr(Image.open(src or os.path.join(RAW, name + '.jpg')))
    h, s, v = hsv(a)
    magenta = np.exp(-(((h - .92) % 1 - 0) / .07) ** 2) + np.exp(-(((h - .92) % 1 - 1) / .07) ** 2)
    magenta = np.clip(magenta * np.clip((s - .25) / .3, 0, 1), 0, 1)
    H, W = h.shape
    yy, xx = np.mgrid[0:H, 0:W]
    x0, y0, x1, y1 = box
    inside = ((xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1)).astype(np.float32)
    inside = np.asarray(Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30))).astype(np.float32) / 255
    k = magenta * (.35 + .4 * inside)                      # how far to pull toward rosé
    lum = (a * [.3, .59, .11]).sum(-1, keepdims=True)
    rose = lum * np.array([1.08, .86, .86]) + .06          # pale blush, keeps the light and refraction
    out = a * (1 - k[..., None]) + rose * k[..., None]
    return img(out)


def render_label():
    """Flat label art from the HTML file, through the preinstalled Playwright."""
    png = os.path.join(EDIT, '_label_snow.png')
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1000}});"
          "await p.goto('file://%s');await p.waitForTimeout(1500);await (await p.$('#l')).screenshot({path:'%s'});await b.close()})()"
          % (os.path.join(ROOT, 'tools', 'label_snow.html'), png))
    subprocess.run(['node', '-e', js], check=True)
    return arr(Image.open(png))


def erase(a, xl, xr, ya, yb):
    """Rebuild a text band from the clean glass above and below it."""
    # down a cylinder the shading barely changes, across it it does: fill each column from the clean rows above and below
    T = a[ya - 6:ya, xl:xr].mean(0, keepdims=True)
    B = a[yb:yb + 6, xl:xr].mean(0, keepdims=True)
    t = np.linspace(0, 1, yb - ya)[:, None, None]
    a[ya:yb, xl:xr] = T * (1 - t) + B * t


_LABEL = None


def snow(name, cx, r, mid, bands):
    """Remove the old lettering (bands: x0, x1, y0, y1) and wrap the label on the cylinder centred at cx, radius r,
    vertically centred at mid. The label's height follows the arc it covers, so the art is never squeezed."""
    global _LABEL
    if _LABEL is None:
        _LABEL = render_label()
    a = arr(Image.open(os.path.join(RAW, name + '.jpg')))
    for b in bands:
        erase(a, *b)
    span = np.radians(72)
    arc = r * 2 * span
    lh = int(round(arc * _LABEL.shape[0] / _LABEL.shape[1]))
    top = int(mid - lh / 2)
    bot = top + lh
    lab = arr(img(_LABEL).resize((_LABEL.shape[1], lh), Image.LANCZOS))
    Lw = lab.shape[1]
    xs = np.arange(int(cx - r * np.sin(span)), int(cx + r * np.sin(span)) + 1)
    th = np.arcsin(np.clip((xs - cx) / r, -1, 1))
    u = ((th + span) / (2 * span) * (Lw - 1)).astype(int)
    patch = lab[:, u]
    glass = a[top:bot, xs[0]:xs[-1] + 1]
    lum = (glass * [.3, .59, .11]).sum(-1, keepdims=True)
    shade = np.clip(lum / np.percentile(lum, 97), .45, 1.06)
    edge = np.clip((np.cos(th) - .1) / .25, 0, 1)[None, :, None]
    a[top:bot, xs[0]:xs[-1] + 1] = glass * (1 - edge) + patch * shade * edge
    n = max(2, int(r / 40))
    a[bot:bot + n, xs[0]:xs[-1] + 1] *= np.linspace(.9, 1, n)[:, None, None]
    return img(a)


# bottle geometry measured on each photo (pixels of the original file)
SNOW = {
    'n05_snow': (1381, 214, 1166, [(1316, 1446, 790, 1570), (1262, 1502, 1490, 1575)]),
    'n_pack_snow': (809, 289, 1300, [(750, 890, 730, 1680), (680, 962, 1725, 1805)]),
    'n00_main_hero': (1540, 118, 640, [(1500, 1582, 425, 835), (1472, 1604, 836, 880)]),
    'n01_lineup': (1696, 82, 740, [(1668, 1724, 600, 862), (1652, 1740, 870, 900)]),
    'n11_main_square': (839, 77, 560, [(808, 870, 410, 664), (798, 882, 666, 694)]),
    'n12_card4_pour': (815, 72, 400, [(790, 842, 256, 496), (783, 858, 498, 524)]),
}
FELIZ = {
    'n04_feliz': (1580, 260, 2000, 1620), 'n_pack_feliz': (60, 100, 1580, 1980), 'n00_main_hero': (771, 980, 1312, 1675),
    'n01_lineup': (926, 465, 1265, 922), 'n11_main_square': (1286, 373, 1568, 731), 'n12_card4_pour': (1346, 231, 1624, 570),
}


def main():
    os.makedirs(EDIT, exist_ok=True)
    for name in sorted(set(SNOW) | set(FELIZ)):
        im = None
        if name in SNOW:
            im = snow(name, *SNOW[name])
            tmp = os.path.join(EDIT, '_tmp.jpg')
            im.save(tmp, quality=96)
        if name in FELIZ:
            src = os.path.join(EDIT, '_tmp.jpg') if im is not None else None
            im = feliz(name, FELIZ[name], src)
        im.save(os.path.join(EDIT, name + '.jpg'), quality=93)
    print('wrote', sorted(f for f in os.listdir(EDIT) if not f.startswith('_')))


if __name__ == '__main__':
    main()
