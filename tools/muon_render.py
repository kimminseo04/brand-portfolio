#!/usr/bin/env python3
"""Studio product shots of the MUON SLOW SUPPER 4-piece set, ray-marched (signed distance fields) in numpy.

Owner 2026-12-10: remake all four pieces after real ceramic brands (Pottery Barn, 스칸디리빙, 너븐재, 구을, 솔솔푸른솔),
without copying any one of them. Design cues taken, then mixed into one MUON set:
- dinner plate 27cm: wide-rim "ring" plate in soft matte white-porcelain glaze (백자 feel), thin clay edge
- dessert plate 20cm: rimless coupe in a speckled oatmeal reactive glaze that breaks brown at the edge
- deep bowl 15cm: round smooth-curved bowl, matte charcoal outside / cream inside (흑백 two-tone), foot ring
- mug 350ml: chunky rounded handle (Nordic), dipped glaze with the raw clay foot left bare (handmade)
All four are lit the same (soft key from upper left, fill, contact shadows) on the same warm seamless paper.

Add-ons the owner allowed (popular pieces with a strong handmade-ceramic feel that suit MUON):
- rice bowl 11.5cm (밥공기): soft white porcelain with a pale celadon pool in the well, tall unglazed foot
- oval platter 28 x 19cm: sage reactive glaze, paler where it breaks over the rim

Writes assets/muon/m08_set_<dinner|dessert|bowl|mug|rice|oval>.jpg (700 x 600).
"""
import os

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'muon')
F = np.float32


def norm(v):
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-8)


def seg2d(px, py, ax, ay, bx, by):
    """Distance from points (px, py) to the segment a-b in 2D."""
    dx, dy = bx - ax, by - ay
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(px - ax - t * dx, py - ay - t * dy)


def profile_sdf(q, y, pts, thick):
    """Surface of revolution: distance to a polyline profile (r, y) in the (radius, height) plane, minus half thickness."""
    d = np.full(q.shape, 1e9, F)
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        d = np.minimum(d, seg2d(q, y, ax, ay, bx, by))
    return d - thick


def smooth_curve(ctrl, n=24):
    """Catmull-Rom through control points, for soft ceramic profiles."""
    P = np.array(ctrl, F)
    P = np.vstack([P[0], P, P[-1]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-2])
    return [tuple(p) for p in out]


def hash3(p, s):
    v = np.sin(p[..., 0] * 12.9898 * s + p[..., 1] * 78.233 * s + p[..., 2] * 37.719 * s) * 43758.5453
    return v - np.floor(v)


def vnoise(p, f):
    """Value noise (trilinear) at frequency f."""
    q = p * f
    i = np.floor(q)
    t = q - i
    t = t * t * (3 - 2 * t)
    acc = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (t[..., 0] if dx else 1 - t[..., 0]) * (t[..., 1] if dy else 1 - t[..., 1]) * (t[..., 2] if dz else 1 - t[..., 2])
                acc = acc + w * hash3(i + np.array([dx, dy, dz], F), 1.0)
    return acc


def speckle(p, density, size):
    """Iron speckle: sparse dark dots like real reduction-fired stoneware."""
    n = vnoise(p, 1.0 / size)
    return np.clip((n - (1 - density)) / (density * .5 + 1e-3), 0, 1)


# ---------------------------------------------------------------- pieces (units: cm, y up)

def piece(kind):
    if kind == 'dinner':
        prof = smooth_curve([(0, .55), (9.2, .55), (10.0, .95), (10.5, 1.35), (10.9, 1.45), (11.3, 1.38), (13.2, 1.62), (13.5, 1.72)], 10)
        foot = [(8.6, .0), (8.9, .25)]
        th = .28
    elif kind == 'dessert':
        prof = smooth_curve([(0, .5), (5.5, .5), (8.0, .9), (9.4, 1.5), (10.0, 1.95)], 14)
        foot = [(5.0, .0), (5.3, .22)]
        th = .26
    elif kind == 'bowl':
        prof = smooth_curve([(0, .7), (3.2, .7), (5.0, 1.7), (6.4, 3.4), (7.2, 5.3), (7.5, 6.6)], 16)
        foot = [(3.4, .0), (3.6, .65)]
        th = .32
    elif kind == 'rice':     # 밥공기 11.5cm, tall foot
        prof = smooth_curve([(0, .75), (2.3, .75), (4.0, 1.8), (5.2, 3.6), (5.75, 5.7)], 16)
        foot = [(2.45, .0), (2.65, .78)]
        th = .28
    elif kind == 'oval':     # 오벌 플래터 28 x 19cm: a coupe stretched along x
        prof = smooth_curve([(0, .45), (6.0, .45), (8.2, .8), (9.2, 1.35), (9.6, 1.75)], 14)
        foot = [(6.2, .0), (6.5, .2)]
        th = .26
    else:  # mug body
        prof = smooth_curve([(0, .5), (3.2, .5), (3.95, .9), (4.15, 2.0), (4.2, 6.0), (4.15, 9.6)], 14)
        foot = [(3.3, .0), (3.6, .5)]
        th = .3

    sx = 1.45 if kind == 'oval' else 1.0

    def sdf(p):
        x = p[..., 0] / sx
        q = np.hypot(x, p[..., 2])
        # hand-thrown: the rim wanders a little and walls are never perfectly true
        th_ = np.arctan2(p[..., 2], x)
        wob = .05 * np.sin(3 * th_ + 1.3) + .035 * np.sin(5 * th_ + .4)
        q = q + wob * np.clip(p[..., 1] / 2.0, 0, 1)
        d = profile_sdf(q, p[..., 1], prof, th / 2)
        d = np.minimum(d, profile_sdf(q, p[..., 1], foot, .14))
        if sx != 1.0:
            d = d * (1 / sx) ** .5
        if kind == 'mug':
            # chunky rounded handle: a torus in the x-y plane on the +x side, outside the body only
            hx, hy, R, r = 5.9, 5.2, 2.35, .62
            px, py, pz = p[..., 0] - hx, p[..., 1] - hy, p[..., 2]
            ring = np.hypot(np.hypot(px, py * .82) - R, pz) - r
            ring = np.maximum(ring, 4.05 - p[..., 0])
            d = np.minimum(d, ring)
        return d.astype(F)
    return sdf, prof, th


def material(kind, p, n):
    """Albedo, roughness and a clay mask per piece."""
    q = np.hypot(p[..., 0] / (1.45 if kind == 'oval' else 1), p[..., 2])
    y = p[..., 1]
    up = n[..., 1]
    sp_fine = speckle(p, .035, .09)
    if kind == 'dinner':
        base = np.array([.925, .912, .885], F)
        alb = base * (1 - .05 * vnoise(p, 1.3)[..., None]) - .25 * sp_fine[..., None] * np.array([.55, .6, .7], F) * .5
        clay = np.clip((q - 13.25) / .2, 0, 1) * np.clip((y - 1.3) / .3, 0, 1)
        clay = np.maximum(clay, (y < .26).astype(F))
        rough = np.full(q.shape, .55, F)
    elif kind == 'dessert':
        base = np.array([.84, .78, .67], F)
        var = vnoise(p, .9)[..., None]
        alb = base * (.94 + .1 * var) - .45 * speckle(p, .08, .07)[..., None] * np.array([.5, .62, .75], F)
        brk = np.clip((q - 9.2) / .7, 0, 1) * (up > .2)               # glaze thins and breaks brown at the rim
        alb = alb * (1 - .45 * brk[..., None]) + np.array([.55, .38, .24], F) * .45 * brk[..., None]
        clay = (y < .24).astype(F)
        rough = np.full(q.shape, .32, F)
    elif kind == 'bowl':
        inside = (q < 7.3 - .0 * y) & (n[..., 0] * p[..., 0] + n[..., 2] * p[..., 2] < 0)
        char = np.array([.2, .195, .19], F) * (1 + .12 * vnoise(p, 1.5)[..., None])
        cream = np.array([.9, .875, .83], F) - .3 * sp_fine[..., None] * .4
        alb = np.where(inside[..., None], cream, char)
        lip = np.clip((y - 6.35) / .3, 0, 1)
        alb = alb * (1 - lip[..., None]) + np.array([.62, .5, .38], F) * lip[..., None] * .9
        clay = (y < .62).astype(F) * (q > 3.0)
        rough = np.where(inside, .45, .8).astype(F)
    elif kind == 'rice':
        inside = (n[..., 0] * p[..., 0] + n[..., 2] * p[..., 2] < 0)
        alb = np.array([.9, .915, .905], F) * (1 - .04 * vnoise(p, 1.2)[..., None]) - .2 * sp_fine[..., None] * .3
        pool = np.clip((1.6 - y) / 1.0, 0, 1) * inside                 # glaze pools a pale celadon in the well
        alb = alb * (1 - .25 * pool[..., None]) + np.array([.7, .78, .76], F) * .25 * pool[..., None]
        clay = (y < .74).astype(F) * (q > 2.3)
        rough = np.full(q.shape, .38, F)
    elif kind == 'oval':
        base = np.array([.66, .7, .63], F)
        alb = base * (.93 + .12 * vnoise(p, .8)[..., None]) - .4 * speckle(p, .06, .08)[..., None] * np.array([.5, .55, .6], F)
        brk = np.clip((q - 8.6) / .9, 0, 1) * (up > .2)
        alb = alb * (1 - .4 * brk[..., None]) + np.array([.82, .78, .68], F) * .4 * brk[..., None]
        clay = (y < .22).astype(F)
        rough = np.full(q.shape, .35, F)
    else:
        dip = 2.6 + .35 * np.sin(np.arctan2(p[..., 2], p[..., 0]) * 3 + 1) + .2 * vnoise(p, .8)
        glazed = (y > dip).astype(F)
        cream = np.array([.9, .87, .8], F) * (1 - .04 * vnoise(p, 1.2)[..., None]) - .3 * sp_fine[..., None] * .5
        clayc = np.array([.72, .56, .42], F) * (.9 + .2 * vnoise(p, 3.0)[..., None])
        edge = np.exp(-((y - dip) / .12) ** 2)[..., None]                # glaze pools darker at the dip line
        alb = cream * glazed[..., None] + clayc * (1 - glazed[..., None])
        alb = alb * (1 - .25 * edge * glazed[..., None])
        clay = 1 - glazed
        rough = np.where(glazed > .5, .3, .9).astype(F)
    clay_col = np.array([.66, .5, .36], F) * (.92 + .16 * vnoise(p, 4)[..., None])
    alb = alb * (1 - clay[..., None]) + clay_col * clay[..., None]
    rough = np.maximum(rough, clay * .9)
    return np.clip(alb, 0, 1), rough


# ---------------------------------------------------------------- renderer

def render(kind, w=700, h=600, ss=1):
    sdf_obj, prof, th = piece(kind)
    ground = lambda p: p[..., 1] + .001
    def scene(p):
        return np.minimum(sdf_obj(p), ground(p))

    span = {'dinner': 13.5, 'dessert': 10.0, 'bowl': 7.6, 'mug': 6.5, 'rice': 5.9, 'oval': 14.0}[kind]
    elev = {'dinner': 34, 'dessert': 34, 'bowl': 24, 'mug': 16, 'rice': 24, 'oval': 32}[kind]
    look_y = {'dinner': .6, 'dessert': .7, 'bowl': 3.0, 'mug': 4.6, 'rice': 2.8, 'oval': .6}[kind]
    zoom = {'dinner': .5, 'dessert': .52, 'bowl': .6, 'mug': .7, 'rice': .62, 'oval': .44}[kind]
    look_x = .9 if kind == 'mug' else 0
    fov = np.radians(26)
    dist = span * 2.25 / np.tan(fov / 2) * zoom
    el = np.radians(elev)
    az = np.radians(-28)
    cam = np.array([np.sin(az) * np.cos(el) * dist, np.sin(el) * dist + look_y, np.cos(az) * np.cos(el) * dist], F)
    tgt = np.array([look_x, look_y, 0], F)
    fwd = norm(tgt - cam)
    right = norm(np.cross(fwd, np.array([0, 1, 0], F)))
    upv = np.cross(right, fwd)
    W, H = w * ss, h * ss
    ys, xs = np.mgrid[0:H, 0:W].astype(F)
    u = (xs - W / 2) / (H / 2) * np.tan(fov / 2)
    v = -(ys - H / 2) / (H / 2) * np.tan(fov / 2)
    d = norm(fwd[None, None] + u[..., None] * right + v[..., None] * upv).reshape(-1, 3)
    o = np.broadcast_to(cam, d.shape).copy()
    t = np.zeros(len(d), F)
    hit = np.zeros(len(d), bool)
    alive = np.arange(len(d))
    for _ in range(220):
        if len(alive) == 0:
            break
        p = o[alive] + d[alive] * t[alive, None]
        dist_ = scene(p)
        t[alive] += dist_ * .8
        done = dist_ < .004
        hit[alive[done]] = True
        far = t[alive] > dist * 3
        alive = alive[~done & ~far]
    P = o + d * t[:, None]
    eps = .004
    ex = np.array([eps, 0, 0], F); ey = np.array([0, eps, 0], F); ez = np.array([0, 0, eps], F)
    N = norm(np.stack([scene(P + ex) - scene(P - ex), scene(P + ey) - scene(P - ey), scene(P + ez) - scene(P - ez)], -1))
    on_obj = hit & (sdf_obj(P) <= ground(P) + 1e-3)
    on_gnd = hit & ~on_obj

    L = norm(np.array([-.55, .78, .32], F))
    # soft shadow toward the key light
    sh = np.ones(len(P), F)
    tt = np.full(len(P), .03, F)
    Ps = P + N * .01
    for _ in range(60):
        dd = scene(Ps + L * tt[:, None])
        sh = np.minimum(sh, np.clip(9 * dd / tt, 0, 1))
        tt += np.clip(dd, .02, .6)
    sh = np.where(hit, sh, 1)
    # ambient occlusion
    ao = np.ones(len(P), F)
    for k in range(1, 6):
        hk = .12 * k
        ao -= (hk - scene(P + N * hk)) * (.5 ** k) * 1.6
    ao = np.clip(ao, 0, 1)

    alb = np.zeros((len(P), 3), F)
    rough = np.ones(len(P), F)
    a_o, r_o = material(kind, P[on_obj], N[on_obj])
    alb[on_obj], rough[on_obj] = a_o, r_o
    paper = np.array([.86, .83, .78], F)
    alb[on_gnd] = paper * (1 - .015 * vnoise(P[on_gnd], 2)[:, None])
    rough[on_gnd] = 1

    ndl = np.clip((N * L).sum(-1), 0, 1)
    sky = .5 + .5 * N[:, 1]
    Hh = norm(L - d)
    ndh = np.clip((N * Hh).sum(-1), 0, 1)
    shin = 2 / np.maximum(rough, .05) ** 4 - 2
    spec = (ndh ** shin) * (shin + 8) / 8 / 30 * (1 - rough) ** 1.5
    fres = .04 + .96 * (1 - np.clip((N * -d).sum(-1), 0, 1)) ** 5
    col = alb * (1.0 * ndl * sh)[:, None] * np.array([1.0, .97, .92], F) + alb * (.42 * sky * ao)[:, None] * np.array([.93, .95, 1.0], F)
    col += (spec * sh)[:, None] * 1.1 + (fres * (1 - rough) * .12 * ao)[:, None]
    # backdrop where rays escape: warm paper sweep
    lit_paper = paper * (L[1] + .42)
    bg = lit_paper[None, :] * (.97 + .03 * (ys.reshape(-1) / H))[:, None]
    fog = np.clip((t - dist * 1.05) / (dist * .9), 0, 1)[:, None] * on_gnd[:, None]
    col = col * (1 - fog) + bg * fog
    col = np.where(hit[:, None], col, bg)
    col = col.reshape(H, W, 3) * 1.08
    col = col / (1 + col * .15)                                  # gentle highlight roll-off
    img = Image.fromarray((np.clip(col, 0, 1) ** (1 / 1.15) * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    return img


def finish(im, seed):
    a = np.asarray(im).astype(F) / 255
    h, w, _ = a.shape
    soft = np.asarray(im.filter(ImageFilter.GaussianBlur(.8))).astype(F) / 255
    a = a * .75 + soft * .25
    a += np.random.default_rng(seed).normal(0, .011, (h, w, 1)).astype(F)
    yy, xx = np.mgrid[0:h, 0:w].astype(F)
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.414
    a *= (1 - .12 * r ** 2.2)[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))


def main():
    for i, kind in enumerate(('dinner', 'dessert', 'bowl', 'mug', 'rice', 'oval')):
        finish(render(kind), i + 3).save(os.path.join(OUT, 'm08_set_%s.jpg' % kind), quality=92)
        print('rendered', kind)


if __name__ == '__main__':
    main()
