"""Renders every ad-film shot from the real photos in assets/ (no Flow): smooth sub-pixel camera moves plus light,
rain, steam, mist, confetti, bubbles, candle flicker and "lights on" effects, and a drawn vinyl record for the
NOCTURNE turntable shots. A Flow clip at exports/video/clips/<ID>.mp4 replaces the rendered shot in assemble.py.

    python3 generators/video/render.py            # all shots, 16:9 and the 9:16 shots of the 15 s cuts
    python3 generators/video/render.py N05 M04    # only these
Output: exports/video/shots/<ID>_16x9.mp4, <ID>_9x16.mp4 (24 fps, no audio)."""
import json, math, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'exports', 'video', 'shots')
FPS = 24

# cam = (cx0, cy0, z0, cx1, cy1, z1): normalized centre and zoom (1 = cover fit) at start and end
SPEC = {
 'N01': dict(src='nocturne/n11_main_square', cam=(.5, .5, 1.3, .5, .52, 1.4), fx=[('blur', 22), ('gain', .42), ('bokeh',), ('rain', 1.0)]),
 'N02': dict(src='nocturne/n10_splash', cam=(.5, .5, 1.1, .5, .5, 1.25), fx=[('reveal', 2.2), ('haze', .25)]),
 'N03': dict(kind='vinyl', mode='top', rpm=33, light='warm'),
 'N04': dict(kind='vinyl', mode='macro', rpm=33, light='warm'),
 'N05': dict(src='nocturne/n02_gin', cam=(.6, .5, 1.0, .64, .5, 1.2), ease='out', fx=[('flash', .12, .35), ('sweep', (255, 60, 80), .5)]),
 'N06': dict(src='nocturne/n03_fizz', cam=(.58, .46, 1.0, .6, .45, 1.32), ease='snap', fx=[('bubbles', (.33, .62, .12, .3)), ('flicker_all', .06)]),
 'N07': dict(src='nocturne/n04_feliz', cam=(.55, .5, 1.04, .55, .5, 1.12), fx=[('confetti', 160), ('sweep', (255, 70, 170), .6)]),
 'N08': dict(kind='vinyl', mode='top', rpm=33, light='warm2cool', slow=True),
 'N09': dict(src='nocturne/n05_snow', cam=(.5, .5, 1.0, .5, .5, 1.08), fx=[('bloom', .18)]),
 'N10': dict(src='nocturne/n06_glow', cam=(.55, .52, 1.02, .52, .52, 1.14), fx=[('steam', (.36, .55, .16)), ('twinkle', 40)]),
 'N11': dict(src='nocturne/n07_stac', cam=(.5, .5, 1.0, .5, .5, 1.1), fx=[('mist', .35), ('flash', .45, .25)]),
 'N12': dict(src='nocturne/n01_lineup', cam=(.5, .5, 1.02, .5, .5, 1.07), fx=[('sweep', (255, 200, 140), .9)]),
 'N13': dict(kind='vinyl', mode='macro', rpm=33, light='cool', slow=True, dim=True),
 'M01': dict(src='muon/m07_grid_a', cam=(.5, .5, 1.0, .5, .5, 1.04), fx=[('sunpatch', (.25, .3), (.55, .25)), ('dust', 60)]),
 'M02': dict(src='muon/m01_hero_still_life', cam=(.5, .55, 1.02, .5, .55, 1.06), fx=[('sunpatch', (.35, .25), (.7, .2)), ('dust', 50), ('flicker_auto', .08)]),
 'M03': dict(src='muon/m07_grid_b', cam=(.5, .45, 1.0, .5, .45, 1.05), fx=[('dusk', .55)]),
 'M04': dict(src='muon/m05_afterglow_lamp', cam=(.6, .5, 1.0, .6, .5, 1.06), fx=[('lamp_on', 1.4)]),
 'M05': dict(src='muon/m07_grid_c', cam=(.4, .5, 1.2, .6, .5, 1.2), fx=[('spec', .7)]),
 'M06': dict(src='muon/m03_supper_top', cam=(.5, .5, 1.0, .5, .5, 1.07), fx=[('flicker_auto', .1)]),
 'M07': dict(src='muon/m04_plate_macro', cam=(.42, .5, 1.25, .58, .5, 1.25), fx=[('spec', .8)]),
 'M08': dict(src='muon/m02_still_candle', cam=(.5, .55, 1.0, .5, .5, 1.1), fx=[('ignite', .8), ('flicker_auto', .14)]),
 'M09': dict(src='muon/m08_set_group', cam=(.5, .5, 1.0, .5, .5, 1.07), fx=[('flicker_auto', .1)]),
 'M10': dict(src='muon/m00_main_still_life', cam=(.5, .5, 1.16, .5, .5, 1.0), fx=[('flicker_auto', .1), ('dusk', .2)]),
 'R01': dict(src='ranok/r14_exterior_aerial', cam=(.5, .4, 1.0, .5, .55, 1.28), fx=[('tint', (1.06, .98, .96))]),
 'R02': dict(src='ranok/r15_entrance_stonewall', cam=(.5, .5, 1.0, .5, .5, 1.16)),
 'R03': dict(src='ranok/r16_living_poolview', cam=(.5, .5, 1.0, .5, .5, 1.18)),
 'R04': dict(src='ranok/r01_0600_sunrise', cam=(.5, .5, 1.0, .5, .5, 1.06), fx=[('brighten', .75, 1.08), ('sunglow', .3)]),
 'R05': dict(src='ranok/r13_bedroom', cam=(.5, .5, 1.06, .5, .5, 1.0), fx=[('sweep', (255, 230, 200), .35)]),
 'R06': dict(src='ranok/r02_1000_terrace', cam=(.44, .5, 1.12, .56, .5, 1.12)),
 'R07': dict(src='ranok/r10_private_pool', cam=(.5, .58, 1.05, .5, .6, 1.12), fx=[('shimmer', .58), ('steam', (.5, .7, .4))]),
 'R08': dict(src='ranok/r19_rooftop_sunset', cam=(.5, .5, 1.0, .5, .5, 1.06), fx=[('sunglow', .35)]),
 'R09': dict(src='ranok/r03_1700_bluehour', cam=(.5, .5, 1.0, .5, .5, 1.05), fx=[('lights_on', .3)]),
 'R10': dict(src='ranok/r11_jacuzzi', cam=(.5, .5, 1.05, .5, .5, 1.1), fx=[('steam', (.5, .55, .35))]),
 'R11': dict(src='ranok/r21_night_exterior', cam=(.5, .5, 1.0, .5, .5, 1.04), fx=[('twinkle', 25)]),
 'R12': dict(src='ranok/r09_night_waves', cam=(.5, .5, 1.0, .5, .5, 1.05), fx=[('shimmer', .5)]),
}


# Issue #45: the 17 placeholder Flow shots use the AI-made 16:9 start frame at exports/video/frames/<ID>.jpg when it exists
# (instead of the assets/ photo or the drawn vinyl). Gentle push-in only; fx kept light because the frames already carry rain, steam, etc.
FRAMES = os.path.join(ROOT, 'exports', 'video', 'frames')
FRAME_SHOTS = {
 'N01': dict(cam=(.5, .5, 1.0, .5, .5, 1.08), fx=[('rain', .5)]),
 'N02': dict(cam=(.5, .5, 1.0, .5, .5, 1.1), fx=[('haze', .15)]),
 'N03': dict(cam=(.5, .5, 1.0, .5, .5, 1.08)),
 'N04': dict(cam=(.5, .5, 1.04, .5, .5, 1.14)),
 'N08': dict(cam=(.5, .5, 1.0, .52, .5, 1.08), fx=[('dusk', .25)]),
 'N13': dict(cam=(.5, .5, 1.04, .5, .5, 1.12), fx=[('dusk', .4)]),
 'M01': dict(cam=(.5, .5, 1.0, .5, .5, 1.04), fx=[('dust', 40)]),
 'M03': dict(cam=(.5, .5, 1.0, .5, .5, 1.05), fx=[('dusk', .35)]),
 'M05': dict(cam=(.5, .5, 1.0, .5, .5, 1.06)),
 'M06': dict(cam=(.5, .5, 1.0, .5, .5, 1.06), fx=[('flicker_auto', .08)]),
 'M08': dict(cam=(.5, .5, 1.0, .5, .5, 1.06)),
 'M09': dict(cam=(.5, .5, 1.0, .5, .5, 1.06), fx=[('flicker_auto', .06)]),
 'R02': dict(cam=(.5, .5, 1.0, .5, .5, 1.12)),
 'R05': dict(cam=(.5, .5, 1.04, .5, .5, 1.0), fx=[('sweep', (255, 230, 200), .3)]),
 'R06': dict(cam=(.46, .5, 1.08, .54, .5, 1.08)),
 'R07': dict(cam=(.5, .5, 1.0, .5, .5, 1.08)),
 'R08': dict(cam=(.5, .5, 1.0, .5, .5, 1.06), fx=[('sunglow', .25)]),
}


def spec_for(sid):
    p = os.path.join(FRAMES, sid + '.jpg')
    if sid in FRAME_SHOTS and os.path.exists(p):
        return dict(FRAME_SHOTS[sid], src=p)
    return SPEC[sid]


def ease(t, kind):
    if kind == 'out':
        return 1 - (1 - t) ** 3
    if kind == 'snap':
        return .8 * (1 - (1 - min(t / .12, 1)) ** 3) + .2 * t
    return t * t * (3 - 2 * t)  # smoothstep


_cache = {}


def load(src, W, H):
    key = (src, W, H)
    if key not in _cache:
        im = Image.open(src if os.path.isabs(src) else os.path.join(ROOT, 'assets', src + '.jpg')).convert('RGB')
        s = max(2 * W / im.width, 2 * H / im.height, 1)
        if s > 1:
            im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        _cache[key] = im
    return _cache[key]


def frame_at(im, W, H, cx, cy, z):
    ar = W / H
    if im.width / im.height > ar:
        bh = im.height / z; bw = bh * ar
    else:
        bw = im.width / z; bh = bw / ar
    x0 = min(max(cx * im.width - bw / 2, 0), im.width - bw)
    y0 = min(max(cy * im.height - bh / 2, 0), im.height - bh)
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + bw, y0 + bh), Image.BILINEAR)


def noise_tex(w, h, seed, blur):
    rng = np.random.default_rng(seed)
    a = Image.fromarray((rng.random((h // 4, w // 4)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    a = np.asarray(a.filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32) / 255
    return (a - a.min()) / (a.max() - a.min() + 1e-6)


def radial(W, H, cx, cy, r):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - cx * W) / W) ** 2 + ((y - cy * H) / W) ** 2)
    return np.clip(1 - d / r, 0, 1) ** 2


def brightest(im):
    a = np.asarray(im.resize((160, round(160 * im.height / im.width))).convert('L'), dtype=np.float32)
    y, x = np.unravel_index(np.argmax(a), a.shape)
    return x / a.shape[1], y / a.shape[0]


class FX:
    def __init__(self, spec, W, H, n, seed, src_img):
        self.W, self.H, self.n = W, H, n
        self.rng = np.random.default_rng(seed)
        self.spec = spec
        self.src = src_img
        self.prep = {}
        for f in spec.get('fx', []):
            k = f[0]
            if k == 'rain':
                m = int(900 * f[1]); self.prep['rain'] = (self.rng.random((m, 2)), self.rng.uniform(.6, 1.4, m))
            elif k == 'bokeh':
                m = 40; self.prep['bokeh'] = (self.rng.random((m, 2)), self.rng.uniform(.008, .03, m), self.rng.integers(0, 2, m), self.rng.random(m) * 6.28)
            elif k in ('steam', 'mist', 'haze'):
                self.prep[k] = noise_tex(W, H * 2, int(self.rng.integers(1e6)), 28)
            elif k == 'confetti':
                m = f[1]; self.prep['confetti'] = (self.rng.random((m, 2)), self.rng.uniform(.6, 1.4, m), self.rng.random(m) * 6.28, self.rng.integers(0, 4, m))
            elif k == 'bubbles':
                m = 70; self.prep['bubbles'] = (self.rng.random((m, 2)), self.rng.uniform(.5, 1.5, m), self.rng.uniform(2, 6, m))
            elif k == 'dust':
                m = f[1]; self.prep['dust'] = (self.rng.random((m, 2)), self.rng.random(m) * 6.28, self.rng.uniform(1, 2.6, m))
            elif k == 'twinkle':
                a = np.asarray(src_img.resize((W, H)).convert('L'), dtype=np.float32)
                ys, xs = np.where(a > np.percentile(a, 99.3))
                idx = self.rng.choice(len(xs), min(f[1], len(xs)), replace=False) if len(xs) else []
                self.prep['twinkle'] = [(xs[i], ys[i], self.rng.random() * 6.28) for i in idx]
            elif k == 'flicker_auto':
                self.prep['flame'] = brightest(src_img)
            elif k == 'lights_on':
                a = np.asarray(src_img.resize((W, H)), dtype=np.float32) / 255
                warm = np.clip((a[..., 0] - a[..., 2]) * 3, 0, 1) * np.clip((a.mean(2) - .35) * 3, 0, 1)
                self.prep['lights'] = np.asarray(Image.fromarray((warm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), dtype=np.float32) / 255

    def apply(self, img, i, cam_xy):
        W, H, n = self.W, self.H, self.n
        t = i / max(n - 1, 1); ts = i / FPS
        a = np.asarray(img, dtype=np.float32) / 255
        for f in self.spec.get('fx', []):
            k = f[0]
            if k == 'blur':
                a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(f[1])), dtype=np.float32) / 255
            elif k == 'gain':
                a = a * f[1]
            elif k == 'tint':
                a = a * np.array(f[1], dtype=np.float32)
            elif k == 'brighten':
                a = a * (f[1] + (f[2] - f[1]) * t)
            elif k == 'dusk':
                g = 1 - f[1] * t; a = a * np.array([g, g * .97, g * 1.02], dtype=np.float32)
            elif k == 'bloom':
                b = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24)), dtype=np.float32) / 255
                a = 1 - (1 - a) * (1 - b * f[1] * (.8 + .2 * math.sin(ts * 1.5)))
            elif k == 'flash':
                a = a * (1 + f[2] * math.exp(-((t - f[1]) / .03) ** 2))
            elif k == 'flicker_all':
                a = a * (1 + f[1] * (self.rng.random() - .5))
            elif k == 'sweep':
                col = np.array(f[1], dtype=np.float32) / 255
                x = np.linspace(0, 1, W, dtype=np.float32)
                pos = -.3 + 1.6 * t
                band = np.exp(-((x - pos) / .12) ** 2)[None, :, None]
                a = a + band * col * f[2] * .35
            elif k == 'reveal':
                w = min(ts / f[1], 1) ** 1.6
                x = np.abs(np.linspace(-1, 1, W, dtype=np.float32))
                m = np.clip((w * 1.15 - x) / .08, 0, 1)[None, :, None]
                a = a * (0.04 + .96 * m)
            elif k in ('haze', 'mist'):
                tex = self.prep[k]
                off = int((ts * (40 if k == 'mist' else 15)) % H)
                layer = tex[off:off + H, :][..., None]
                if k == 'mist':
                    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
                    layer = layer * np.clip((yy - .25) * 1.6, 0, 1)
                a = 1 - (1 - a) * (1 - layer * f[1] * .6)
            elif k == 'steam':
                cx, cy, r = f[1]
                tex = self.prep['steam']
                off = int((H - (ts * 60) % H))
                layer = tex[off:off + H, :]
                y, x = np.mgrid[0:H, 0:W].astype(np.float32)
                mask = np.clip(1 - np.abs(x / W - cx) / r, 0, 1) * np.clip((cy * H - y) / (H * .45), 0, 1) * np.clip(1 - (cy * H - y) / (H * .55), 0, 1)
                a = 1 - (1 - a) * (1 - (layer ** 1.5 * mask * .55)[..., None])
            elif k == 'shimmer':
                y0 = f[1]
                y, x = np.mgrid[0:H, 0:W].astype(np.float32)
                below = np.clip((y / H - y0) * 4, 0, 1)
                wave = .5 + .5 * np.sin(x / W * 60 + y / H * 140 - ts * 3.2) * np.sin(x / W * 23 - ts * 1.7)
                a = a * (1 + (wave * below * .12)[..., None])
            elif k == 'sunpatch':
                (x0, y0), (x1, y1) = f[1], f[2]
                g = radial(W, H, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, .32)
                a = a + (g * .28)[..., None] * np.array([1, .82, .6], dtype=np.float32)
            elif k == 'sunglow':
                sx, sy = brightest(self.src)
                g = radial(W, H, sx, sy, .4) * (f[1] * (.85 + .15 * math.sin(ts * 1.2)))
                a = a + g[..., None] * np.array([1, .75, .45], dtype=np.float32)
            elif k == 'lamp_on':
                on = np.clip((ts - f[1]) / .5, 0, 1)
                a = a * (.32 + .68 * on)
                if on > 0:
                    lx, ly = brightest(self.src)
                    a = a + (radial(W, H, lx, ly, .45) * .25 * on)[..., None] * np.array([1, .78, .5], dtype=np.float32)
            elif k == 'ignite':
                on = np.clip((ts - f[1]) / .6, 0, 1)
                lx, ly = self.prep.get('flame', brightest(self.src))
                g = radial(W, H, lx, ly, .5)
                a = a * (1 - (1 - (.55 + .45 * on)) * g[..., None] * 1.2).clip(.3, 1)
            elif k == 'flicker_auto':
                lx, ly = self.prep['flame']
                fl = f[1] * (math.sin(ts * 9.1) * .5 + math.sin(ts * 17.3) * .3 + (self.rng.random() - .5) * .6)
                a = a * (1 + (radial(W, H, lx, ly, .35) * fl)[..., None])
            elif k == 'lights_on':
                on = .35 + .65 * min(t * 1.4, 1)
                a = a * (1 - f[1] * t * .5) + (self.prep['lights'] * on * .5)[..., None] * np.array([1, .7, .35], dtype=np.float32)
            elif k == 'spec':
                x = np.linspace(0, 1, W, dtype=np.float32)[None, :]
                y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
                d = (x + y * .6) - (-.2 + 1.6 * t)
                a = a + (np.exp(-(d / .07) ** 2) * f[1] * .25)[..., None]
        ov = None
        if any(f[0] in ('rain', 'bokeh', 'confetti', 'bubbles', 'dust', 'twinkle') for f in self.spec.get('fx', [])):
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for f in self.spec['fx']:
                k = f[0]
                if k == 'bokeh':
                    pos, rad, col, ph = self.prep['bokeh']
                    for (px, py), r, c, p in zip(pos, rad, col, ph):
                        al = int(60 + 50 * math.sin(ts * 1.3 + p)); rr = r * W
                        cc = (230, 40, 70, al) if c == 0 else (40, 200, 210, al)
                        d.ellipse((px * W - rr, py * H - rr, px * W + rr, py * H + rr), fill=cc)
                elif k == 'rain':
                    pos, sp = self.prep['rain']
                    for (px, py), s in zip(pos, sp):
                        y = ((py + ts * 1.8 * s) % 1.1 - .05) * H; x = px * W + (y / H) * 30
                        d.line((x, y, x - 6, y + 46 * s), fill=(220, 228, 240, int(110 * s)), width=2)
                elif k == 'confetti':
                    pos, sp, ph, c = self.prep['confetti']
                    cols = [(255, 62, 138), (225, 6, 44), (255, 170, 200), (255, 220, 120)]
                    for (px, py), s, p, ci in zip(pos, sp, ph, c):
                        y = ((py - .2 + ts * .35 * s) % 1.2 - .1) * H; x = (px + .03 * math.sin(ts * 2 + p)) * W
                        w = 9 * s; h = 4 * s * abs(math.sin(ts * 5 * s + p)) + 1
                        d.rectangle((x - w, y - h, x + w, y + h), fill=cols[ci] + (220,))
                elif k == 'bubbles':
                    cx, cy, rw, rh = f[1]; pos, sp, sz = self.prep['bubbles']
                    for (px, py), s, r in zip(pos, sp, sz):
                        y = (cy + rh / 2 - ((py + ts * .45 * s) % 1) * rh) * H; x = (cx - rw / 2 + px * rw) * W
                        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255, 150), width=1)
                elif k == 'dust':
                    pos, ph, s = self.prep['dust']
                    for (px, py), p, r in zip(pos, ph, s):
                        x = (px + .02 * math.sin(ts * .4 + p)) * W; y = ((py - ts * .01) % 1) * H
                        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 245, 225, int(90 + 60 * math.sin(ts + p))))
                elif k == 'twinkle':
                    for x, y, p in self.prep['twinkle']:
                        al = int(max(0, math.sin(ts * 2.2 + p)) * 120)
                        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 235, 200, al))
            ov = np.asarray(ov.filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255
        if 'bokeh' in self.prep:
            bo = Image.new('RGB', (W // 4, H // 4), (0, 0, 0)); bd = ImageDraw.Draw(bo)
            pos, rad, col, ph = self.prep['bokeh']
            for (px, py), r, c, p in zip(pos, rad, col, ph):
                k2 = .35 + .25 * math.sin(ts * 1.3 + p); rr = r * W / 4 * .7
                cc = tuple(int(v * k2) for v in ((230, 40, 70) if c == 0 else (40, 190, 200)))
                bd.ellipse((px * W / 4 - rr, py * H / 4 - rr, px * W / 4 + rr, py * H / 4 + rr), fill=cc)
            bo = np.asarray(bo.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255
            a = 1 - (1 - a) * (1 - bo)
        if ov is not None:
            al = ov[..., 3:4]
            a = a * (1 - al) + ov[..., :3] * al
        return np.clip(a, 0, 1)


def vinyl_frame(spec, W, H, ts, dur):
    """Drawn turntable: a black record with grooves and a label, lit by a moving light."""
    S = 2
    w, h = W * S, H * S
    warm, cool = np.array([255, 176, 96]), np.array([120, 170, 255])
    lt = spec['light']
    mix = 0 if lt == 'warm' else 1 if lt == 'cool' else min(max((ts - .6) / 1.6, 0), 1)
    col = warm * (1 - mix) + cool * mix
    speed = 1.0
    if spec.get('slow'):
        speed = max(0, 1 - ts / (dur * .9))
    ang = (ts * speed if not spec.get('slow') else (dur * .9) * (1 - (1 - min(ts / (dur * .9), 1)) ** 2) / 2) * spec['rpm'] / 60 * 360
    if spec['mode'] == 'top':
        R = int(h * .46); cx, cy = w // 2, h // 2
    else:
        R = int(h * 1.5); cx, cy = int(w * .42), int(h * 1.85)
    disc = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(disc)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(16, 16, 17, 255))
    for k in range(int(R * .36), R, 3 * S):
        g = 20 + (k * 7919 % 11)
        d.ellipse((cx - k, cy - k, cx + k, cy + k), outline=(g, g, g + 1, 255), width=1)
    lr = int(R * .33)
    d.ellipse((cx - lr, cy - lr, cx + lr, cy + lr), fill=(140, 30, 40, 255))
    d.ellipse((cx - lr * .3, cy - lr * .3, cx + lr * .3, cy + lr * .3), outline=(200, 160, 110, 255), width=2 * S)
    d.ellipse((cx - lr * .1, cy - lr * .1, cx + lr * .1, cy + lr * .1), fill=(10, 10, 10, 255))
    disc = disc.rotate(-ang, center=(cx, cy), resample=Image.BILINEAR)
    im = Image.new('RGB', (w, h), (8, 8, 9)); im.paste(disc, (0, 0), disc)
    a = np.asarray(im, dtype=np.float32) / 255
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    th = np.arctan2(y - cy, x - cx)
    rr = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    on_disc = (rr < R) & (rr > lr)
    hl = ((np.cos(2 * (th - .6)) ** 10) * .45 + .04) * on_disc * (1 if spec['mode'] == 'top' else 1.6)
    a = a + hl[..., None] * (col / 255)[None, None, :]
    if spec.get('dim'):
        a = a * (1 - .5 * min(ts / dur, 1))
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    # tonearm (brass)
    if spec['mode'] == 'top':
        px, py = int(w * .82), int(h * .14)
        tip = (int(cx + R * .78), int(cy - R * .2))
        d.line((px, py, int(w * .8), int(h * .62), tip[0], tip[1]), fill=(176, 141, 87), width=9 * S, joint='curve')
        d.ellipse((px - 26 * S, py - 26 * S, px + 26 * S, py + 26 * S), fill=(120, 96, 60))
    else:
        drop = min(ts / .9, 1) if not spec.get('slow') else max(0, 1 - ts / (dur * .6))
        e = 1 - (1 - drop) ** 3
        ty = int(h * (.12 + .18 * e))
        d.polygon([(int(w * .55), 0), (int(w * .62), 0), (int(w * .5), ty), (int(w * .47), ty)], fill=(176, 141, 87))
        d.rectangle((int(w * .455), ty, int(w * .515), ty + 40 * S), fill=(60, 50, 40))
        d.line((int(w * .485), ty + 40 * S, int(w * .487), ty + 64 * S), fill=(220, 220, 220), width=3 * S)
    out = out.resize((W, H), Image.LANCZOS)
    return np.asarray(out, dtype=np.float32) / 255


def render(job):
    sid, dur, W, H, path = job
    spec = spec_for(sid)
    n = max(int(round(dur * FPS)), 1)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    if spec.get('kind') == 'vinyl':
        for i in range(n):
            a = vinyl_frame(spec, W, H, i / FPS, dur)
            p.stdin.write((a * 255).astype(np.uint8).tobytes())
    else:
        src = load(spec['src'], W, H)
        fx = FX(spec, W, H, n, hash(sid) & 0xffff, src)
        c = spec['cam']
        for i in range(n):
            t = ease(i / max(n - 1, 1), spec.get('ease'))
            cx, cy, z = (c[0] + (c[3] - c[0]) * t, c[1] + (c[4] - c[1]) * t, c[2] + (c[5] - c[2]) * t)
            img = frame_at(src, W, H, cx, cy, z)
            a = fx.apply(img, i, (cx, cy))
            p.stdin.write((a * 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    return sid, W, H


def jobs(only=None):
    films = json.load(open(os.path.join(ROOT, 'docs', 'video', 'storyboard.json'), encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True)
    js = []
    for f in films:
        shorts = dict((a, b) for a, b in f['short'])
        for s in f['shots']:
            if s['id'] not in SPEC or (only and s['id'] not in only):
                continue
            js.append((s['id'], s['end'] - s['start'] + .6, 1920, 1080, os.path.join(OUT, s['id'] + '_16x9.mp4')))
            if s['id'] in shorts:
                js.append((s['id'], shorts[s['id']] + .6, 1080, 1920, os.path.join(OUT, s['id'] + '_9x16.mp4')))
    return js


if __name__ == '__main__':
    only = set(sys.argv[1:]) or None
    js = jobs(only)
    with Pool(4) as pool:
        for sid, W, H in pool.imap_unordered(render, js):
            print('rendered', sid, '%dx%d' % (W, H), flush=True)
