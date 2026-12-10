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


def feliz(name, box):
    """box: the bottle (x0, y0, x1, y1) in this photo's pixels."""
    a = arr(Image.open(os.path.join(RAW, name + '.jpg')))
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
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:420}});"
          "await p.goto('file://%s');await p.waitForTimeout(1500);await (await p.$('#l')).screenshot({path:'%s'});await b.close()})()"
          % (os.path.join(ROOT, 'tools', 'label_snow.html'), png))
    subprocess.run(['node', '-e', js], check=True)
    return arr(Image.open(png))


def snow():
    a = arr(Image.open(os.path.join(RAW, 'n05_snow.jpg')))
    # 1) remove the old vertical lettering, seal and volume line: rebuild each row across the text band from the
    #    clean glass on both sides (the bottle's shading is smooth horizontally there)
    xl, xr, ya, yb = 1316, 1446, 790, 1570
    L = a[ya:yb, xl - 8:xl].mean(1, keepdims=True)
    R = a[ya:yb, xr:xr + 8].mean(1, keepdims=True)
    t = np.linspace(0, 1, xr - xl)[None, :, None]
    a[ya:yb, xl:xr] = L * (1 - t) + R * t
    # the volume line under the old seal is wider than the text band
    xl2, xr2, ya2, yb2 = 1262, 1502, 1490, 1575
    L2 = a[ya2:yb2, xl2 - 8:xl2].mean(1, keepdims=True)
    R2 = a[ya2:yb2, xr2:xr2 + 8].mean(1, keepdims=True)
    t2 = np.linspace(0, 1, xr2 - xl2)[None, :, None]
    a[ya2:yb2, xl2:xr2] = L2 * (1 - t2) + R2 * t2
    # 2) wrap the label on the cylinder: body centre and radius measured on this photo
    lab = render_label()
    cx, r = 1381, 214
    top, bot = 980, 1352
    span = np.radians(72)                                   # label runs from -72° to +72° around the front
    lab = arr(img(lab).resize((lab.shape[1], bot - top), Image.LANCZOS))
    Lh, Lw = lab.shape[:2]
    xs = np.arange(int(cx - r * np.sin(span)), int(cx + r * np.sin(span)) + 1)
    th = np.arcsin(np.clip((xs - cx) / r, -1, 1))
    u = ((th + span) / (2 * span) * (Lw - 1)).astype(int)
    patch = lab[:, u]                                       # (Lh, len(xs), 3)
    glass = a[top:bot, xs[0]:xs[-1] + 1]
    lum = (glass * [.3, .59, .11]).sum(-1, keepdims=True)
    shade = np.clip(lum / np.percentile(lum, 97), .45, 1.06)
    edge = np.clip((np.cos(th) - .1) / .25, 0, 1)[None, :, None]   # paper fades into the turn of the glass
    paper = patch * shade
    a[top:bot, xs[0]:xs[-1] + 1] = glass * (1 - edge) + paper * edge
    # paper edge shadow on the glass just below the label
    a[bot:bot + 5, xs[0]:xs[-1] + 1] *= np.linspace(.9, 1, 5)[:, None, None]
    return img(a)


def main():
    os.makedirs(EDIT, exist_ok=True)
    feliz('n04_feliz', (1580, 260, 2000, 1620)).save(os.path.join(EDIT, 'n04_feliz.jpg'), quality=93)
    snow().save(os.path.join(EDIT, 'n05_snow.jpg'), quality=93)
    print('wrote', sorted(os.listdir(EDIT)))


if __name__ == '__main__':
    main()
