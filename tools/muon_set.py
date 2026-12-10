#!/usr/bin/env python3
"""Photo-like product shots for the MUON SLOW SUPPER set (owner 2026-12-10: replace the illustrated plates with real
plate images; the dessert plate must not be the quatrefoil shape). GPT is over its limit, so:

- dinner plate: a crop of the real styled photo (m03_supper_top);
- dessert plate, deep bowl, mug and the three glaze colours: rendered here from the REAL glaze of the stoneware
  photos (speckled texture sampled from m04_plate_macro), lit like the other MUON shots and set on the same linen /
  wall, so the set reads as one shoot.

Writes assets/muon/m08_set_dinner.jpg, m08_set_dessert.jpg, m08_set_bowl.jpg, m08_set_mug.jpg (700x600) and
m09_glaze_cream.jpg, m09_glaze_sage.jpg, m09_glaze_terracotta.jpg (460x460).
"""
import os

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'assets', 'muon')
RAW = os.path.join(ROOT, 'assets', '_raw', 'muon')


def src(name):
    p = os.path.join(RAW, name + '.jpg')
    return Image.open(p if os.path.exists(p) else os.path.join(A, name + '.jpg')).convert('RGB')


def arr(im):
    return np.asarray(im).astype(np.float32) / 255.0


def img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))


def blur(a, r):
    return arr(img(a).filter(ImageFilter.GaussianBlur(r)))


# real glaze: flat-ish interior of the macro shot, low-frequency light removed so only speckle and pooling remain
_mac = arr(src('m04_plate_macro').crop((620, 880, 1100, 1360)))
_lo = blur(_mac, 40)
GLAZE = np.clip((1 + (_mac / (_lo + 1e-4) - 1) * .55) * np.array([.93, .9, .84]), 0, 1.2)


def glaze(w, h, seed, scale=.6):
    """Real glaze texture; scale < 1 makes the speckle finer, as it reads on a whole piece rather than a macro."""
    rng = np.random.default_rng(seed)
    t = GLAZE[::-1] if seed % 2 else GLAZE
    if scale != 1:
        t = arr(img(np.clip(t, 0, 1)).resize((int(t.shape[1] * scale), int(t.shape[0] * scale)), Image.LANCZOS))
    reps = (h // t.shape[0] + 2, w // t.shape[1] + 2, 1)
    big = np.tile(np.concatenate([t, t[:, ::-1]], 1), reps)
    y, x = rng.integers(0, t.shape[0]), rng.integers(0, t.shape[1])
    return big[y:y + h, x:x + w]


TINT = {
    'cream': None,
    'sage': (np.array([.44, .52, .45]), np.array([.80, .84, .76])),
    'terracotta': (np.array([.55, .30, .21]), np.array([.88, .66, .54])),
}


def tint(t, name):
    if TINT[name] is None:
        return t
    lo, hi = TINT[name]
    lum = (t * [.3, .59, .11]).sum(-1, keepdims=True)
    k = np.clip((lum - .45) / .55, 0, 1)
    return lo + (hi - lo) * k


def linen(w, h):
    """Linen cloth from the real supper photo (left lower corner), stretched to the tile."""
    return arr(src('m03_supper_top').crop((0, 900, 560, 1380)).resize((w, h), Image.LANCZOS))


def wall(w, h):
    return arr(src('m03_supper_top').crop((300, 0, 1122, 520)).resize((w, h), Image.LANCZOS))


def shadow(bg, mask, dx, dy, r, k):
    m = blur(np.repeat(mask[..., None], 3, -1), r)[..., :1]
    m = np.roll(np.roll(m, dy, 0), dx, 1)
    return bg * (1 - k * m)


def round_ware(w, h, R, kind, colour, seed):
    """Top-down plate (kind='plate') or deep bowl (kind='bowl') on linen."""
    bg = linen(w, h)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2 + 6
    th = np.arctan2(yy - cy, xx - cx)
    wob = 1 + .013 * np.sin(5 * th + seed) + .007 * np.sin(11 * th + 2 * seed)
    r = np.hypot(xx - cx, yy - cy) / (R * wob)
    body = (r <= 1).astype(np.float32)
    bg = shadow(bg, body, int(R * .05), int(R * .08), R * .09, .42)
    g = tint(glaze(w, h, seed), colour)
    L = np.array([-.55, -.65])                    # light from top-left
    nx, ny = (xx - cx) / R, (yy - cy) / R
    if kind == 'plate':
        rim = np.clip((r - .82) / .18, 0, 1)
        lit = 1 + .10 * np.sin(rim * np.pi) * -(nx * L[0] + ny * L[1]) / (np.hypot(nx, ny) + 1e-3)
        well = 1 - .07 * np.exp(-((r - .84) / .035) ** 2)
        shade = lit * well * (1 - .05 * r)
    else:
        inner = np.clip(r / .86, 0, 1)
        concave = (nx * L[0] + ny * L[1]) / (np.hypot(nx, ny) + 1e-3)
        shade = (1 - .22 * inner ** 1.6 * (1 - concave) / 2 - .10 * (1 - inner)) * (1 - .10 * np.exp(-((r - .88) / .03) ** 2))
        shade = np.where(r > .9, 1 + .06 * -concave, shade)
    col = g * shade[..., None]
    edge = np.clip((r - .965) / .035, 0, 1)[..., None]   # unglazed clay at the very edge
    col = col * (1 - .55 * edge) + np.array([.62, .47, .33]) * .55 * edge
    spec = np.exp(-(((xx - (cx - R * .55)) / (R * .16)) ** 2 + ((yy - (cy - R * .6)) / (R * .07)) ** 2))
    col = col + .10 * spec[..., None]
    a = blur(body[..., None].repeat(3, -1), 1.0)
    return bg * (1 - a) + col * a


def mug(w, h, seed):
    bg = seamless(w, h)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    bw, bh = w * .34, h * .5
    cx, base = w * .46, h * .84
    top = base - bh
    eh = bw * .16
    u = (xx - cx) / (bw / 2)
    in_body = (np.abs(u) <= 1) & (yy >= top) & (yy <= base + eh * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * .6)
    rim_ell = ((xx - cx) / (bw / 2)) ** 2 + ((yy - top) / eh) ** 2
    body = (in_body | (rim_ell <= 1)).astype(np.float32)
    # handle: thick ring on the right, partly behind the body edge
    hx, hy, hr, ht = cx + bw / 2 + bw * .14, top + bh * .47, bh * .27, bh * .085
    d = np.hypot((xx - hx) / 1.0, (yy - hy) / 1.25)
    ring = (np.abs(d - hr) <= ht) & (xx > cx + bw / 2 - 4)
    bg = shadow(bg, np.clip(body + ring, 0, 1), int(bw * .1), int(bh * .03), 12, .35)
    g = tint(glaze(w, h, seed), 'cream')
    shade_b = .62 + .38 * np.cos(np.clip(u, -1, 1) * 1.45 + .45)
    rings = 1 + .012 * np.sin((yy - top) / 7.0)                      # faint throwing rings
    col = g * (shade_b * rings)[..., None]
    streak = np.exp(-((u + .42) / .07) ** 2) * (yy > top + eh) * (yy < base)
    col = col + .10 * streak[..., None]
    inside = rim_ell <= .86
    col = np.where(inside[..., None], g * (.48 + .25 * ((yy - top) / eh + 1) / 2)[..., None], col)
    lip = (rim_ell > .78) & (rim_ell <= 1)
    col = np.where(lip[..., None], col * .7 + np.array([.62, .47, .33]) * .3, col)
    hn = (d - hr) / ht
    hshade = .7 + .3 * np.cos(hn * 1.4 + .6)
    hcol = g * hshade[..., None]
    out = bg
    out = np.where(ring[..., None], hcol, out)
    a = blur(body[..., None].repeat(3, -1), 1.0)
    out = out * (1 - a) + col * a
    foot = (np.abs(yy - (base + eh * .55)) < 3) & (np.abs(u) < .95)
    out = np.where(foot[..., None], out * .75, out)
    return out


def finish(a, seed):
    """Same camera character as tools/photo_grade.py: soft detail, fine grain, light vignette."""
    h, w, _ = a.shape
    a = a * .8 + blur(a, 1.0) * .2
    rng = np.random.default_rng(seed)
    a = a + rng.normal(0, .012, (h, w, 1))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.414
    return a * (1 - .14 * r ** 2.2)[..., None]


def seamless(w, h):
    """Real backdrop: wall and linen fold from the vase photo (m06), the same set as the other MUON shots."""
    a = arr(src('m06_vase').crop((0, 760, 460, 1154)).resize((w, h), Image.LANCZOS))
    yy = np.mgrid[0:h, 0:w][0].astype(np.float32)
    k = np.clip((yy - h * .62) / (h * .2), 0, 1)[..., None]
    return a * (1 - .12 * k)


def bowl34(w, h, colour, seed):
    """Deep bowl, three-quarter view, on the seamless backdrop."""
    bg = seamless(w, h)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, R = w / 2, w * .29
    rim_y = h * .86 - R * .78
    b = R * .36
    depth = R * .78
    top = ((xx - cx) / R) ** 2 + ((yy - rim_y) / b) ** 2 <= 1
    u = (xx - cx) / R
    lower = np.sqrt(np.clip(1 - u ** 2, 0, 1))
    body = (np.abs(u) <= 1) & (yy >= rim_y) & (yy <= rim_y + depth * lower ** .55)
    shape = (top | body).astype(np.float32)
    foot_y = rim_y + depth
    bg = shadow(bg, ((((xx - cx) / (R * .75)) ** 2 + ((yy - foot_y + 10) / (b * .5)) ** 2) <= 1).astype(np.float32), 10, 2, 10, .5)
    g = tint(glaze(w, h, seed), colour)
    side = (.6 + .4 * np.cos(np.clip(u, -1, 1) * 1.4 + .5)) * (1 - .18 * np.clip((yy - rim_y) / depth, 0, 1))
    col = g * side[..., None]
    inner = ((xx - cx) / (R * .94)) ** 2 + ((yy - rim_y - b * .06) / (b * .9)) ** 2 <= 1
    t = np.clip((yy - (rim_y - b)) / (2 * b), 0, 1)
    in_shade = .55 + .4 * t - .15 * np.clip(-(xx - cx) / R, 0, 1)
    col = np.where(inner[..., None], g * in_shade[..., None], col)
    lip = top & ~inner
    col = np.where(lip[..., None], col * .75 + np.array([.62, .47, .33]) * .25, col)
    a = blur(shape[..., None].repeat(3, -1), 1.0)
    return bg * (1 - a) + col * a


def real_crop(name, box, size):
    return src(name).crop(box).resize(size, Image.LANCZOS)


def dessert_sage():
    """The real wavy dish from the still life, re-glazed sage so it is not the dinner plate's cream."""
    a = arr(src('m00_main_still_life').crop((0, 860, 460, 1254)))
    h, w, _ = a.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    th = np.arctan2(yy - 254, xx - 230)
    rr = np.hypot((xx - 230) / 170, (yy - 254) / 72) / (1 + .03 * np.sin(4 * th + 1))
    m = np.clip((.97 - rr) / .05, 0, 1)
    m = blur(np.repeat(m[..., None], 3, -1), 1.5)
    lum = (a * [.3, .59, .11]).sum(-1, keepdims=True)
    lo, hi = np.array([.36, .42, .37]), np.array([.72, .76, .69])
    k = np.clip((lum - .35) / .6, 0, 1)
    sage = lo + (hi - lo) * k
    speck = np.clip((lum - blur(lum.repeat(3, -1), 3)[..., :1]) * 1.2, -.2, .1)   # keep the iron speckle
    out = a * (1 - m) + ((sage + speck) * .85 + a * .15) * m
    return img(out).resize((700, 600), Image.LANCZOS)


def main():
    real_crop('m03_supper_top', (40, 460, 1122, 1388), (700, 600)).save(os.path.join(A, 'm08_set_dinner.jpg'), quality=90)
    dessert_sage().save(os.path.join(A, 'm08_set_dessert.jpg'), quality=90)
    img(finish(bowl34(700, 600, 'terracotta', 5), 5)).save(os.path.join(A, 'm08_set_bowl.jpg'), quality=90)
    img(finish(mug(700, 600, 7), 7)).save(os.path.join(A, 'm08_set_mug.jpg'), quality=90)
    sw = arr(real_crop('m04_plate_macro', (560, 760, 1100, 1300), (460, 460)))
    for c in ('cream', 'sage', 'terracotta'):
        img(tint(sw, c) if c != 'cream' else sw).save(os.path.join(A, 'm09_glaze_%s.jpg' % c), quality=90)
    print('wrote MUON set shots')


if __name__ == '__main__':
    main()
