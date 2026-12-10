#!/usr/bin/env python3
"""Camera-like grade for generated photos (owner 2026-12-10: "too AI, make them look like real photos").

AI tells this tones down: one warm sunset cast on every frame, high saturation (orange above all), clipped glowing
highlights, crushed blacks, plastic-smooth micro detail, no lens or sensor character.
What it does: partial white balance toward neutral, saturation down (oranges more), soft highlight shoulder and
lifted blacks, a touch of softening, film-like luminance grain, light vignette and edge colour fringing.

Originals are kept once in assets/_raw/<brand>/ and every run grades from there, so it is repeatable and reversible:
  python3 tools/photo_grade.py               # grade every GPT photo listed in PLAN
  python3 tools/photo_grade.py --restore     # put the untouched originals back
"""
import hashlib
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# per photo: cool = share of the warm cast removed (0..1), sat = saturation scale, strength = overall amount
SPACE = dict(cool=.28, sat=.84, strength=1.0)
DAY = dict(cool=.4, sat=.84, strength=1.0)        # interiors / daytime: push further from the sunset look
NIGHT = dict(cool=.2, sat=.82, strength=.8)
PRODUCT = dict(cool=.15, sat=.9, strength=.55)    # liquor: keep label colours true, only add camera character
PLAN = {
    'ranok': {
        'r10_private_pool': SPACE, 'r11_jacuzzi': SPACE, 'r12_bathtub': DAY, 'r13_bedroom': DAY,
        'r14_exterior_aerial': SPACE, 'r15_entrance_stonewall': DAY, 'r16_living_poolview': DAY, 'r17_kitchen_dining': DAY,
        'r18_bedroom_garden': DAY, 'r19_rooftop_sunset': SPACE, 'r20_garden_bbq': SPACE, 'r21_night_exterior': NIGHT,
        'r22_villa_horizon': DAY, 'r23_villa_tide': DAY, 'r24_villa_salt': SPACE,
    },
    'nocturne': {n: PRODUCT for n in (
        'n00_main_hero', 'n01_lineup', 'n02_gin', 'n03_fizz', 'n04_feliz', 'n05_snow', 'n06_glow', 'n07_stac',
        'n08_stac_charcoal', 'n09_stac_glass', 'n11_main_square', 'n12_card4_pour', 'n13_stac_tube',
        'n_pack_gin', 'n_pack_fizz', 'n_pack_feliz', 'n_pack_snow', 'n_pack_glow', 'n_pack_stac')},
}


def rgb_to_hsv(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    s = np.where(mx > 0, (mx - mn) / (mx + 1e-6), 0)
    return h, s, mx


def grade(im, cool, sat, strength, seed):
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255.0
    src = a.copy()
    h, w, _ = a.shape

    # 1) partial white balance toward grey-world (removes part of the blanket golden cast)
    mean = a.reshape(-1, 3).mean(0)
    gain = (mean.mean() / (mean + 1e-6)) ** cool
    a = a * gain

    # 2) saturation down, oranges/yellows (hue 15–60°) a bit more
    hue, s, v = rgb_to_hsv(np.clip(a, 0, 1))
    lum = (a * [0.299, 0.587, 0.114]).sum(-1, keepdims=True)
    orange = np.exp(-((hue - 0.09) / 0.06) ** 2)[..., None]
    cyan = np.exp(-((hue - 0.52) / 0.06) ** 2)[..., None]   # AI pools glow turquoise
    k = sat - 0.10 * orange - 0.16 * cyan
    a = lum + (a - lum) * k

    # 3) tone: lift blacks, soft shoulder on highlights, slightly lower midtone contrast
    a = np.clip(a, 0, None)
    a = 0.025 + a * 0.965
    a = np.where(a > 0.72, 0.72 + (1 - np.exp(-(a - 0.72) / 0.32)) * 0.26, a)
    a = 0.5 + (a - 0.5) * 0.95

    # 4) take the edge off the plastic micro detail, then film-like luminance grain
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    soft = np.asarray(out.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 255.0
    a = a * 0.72 + soft * 0.28
    rng = np.random.default_rng(seed)
    g = rng.normal(0, 1, (h // 2 + 1, w // 2 + 1)).astype(np.float32)
    g = np.asarray(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32)
    g = (g - 128) / 40.0
    shadow_w = 1.2 - np.clip((a * [0.299, 0.587, 0.114]).sum(-1), 0, 1) * 0.6
    a = a + (g * 0.022 * shadow_w)[..., None]

    # 5) lens: light vignette and 1px red/blue fringing toward the corners
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 1.414
    a = a * (1 - 0.16 * r ** 2.2)[..., None]
    shift = max(1, w // 1600)
    edge = (r > 0.55)[..., None]
    red = np.roll(a[..., 0], shift, axis=1)
    blue = np.roll(a[..., 2], -shift, axis=1)
    fr = np.stack([red, a[..., 1], blue], -1)
    a = np.where(edge, a * 0.5 + fr * 0.5, a)

    a = src + (a - src) * strength
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


def main():
    restore = '--restore' in sys.argv
    n = 0
    log_path = os.path.join(ROOT, 'assets', '_raw', 'graded.json')
    log = json.load(open(log_path)) if os.path.exists(log_path) else {}
    md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()
    for brand, items in PLAN.items():
        raw_dir = os.path.join(ROOT, 'assets', '_raw', brand)
        os.makedirs(raw_dir, exist_ok=True)
        for i, (name, p) in enumerate(sorted(items.items())):
            dst = os.path.join(ROOT, 'assets', brand, name + '.jpg')
            raw = os.path.join(raw_dir, name + '.jpg')
            key = '%s/%s' % (brand, name)
            if not os.path.exists(dst) and not os.path.exists(raw):
                continue
            # a file that is neither our graded output nor the kept original is a new delivery: keep it as the original
            if os.path.exists(dst) and (not os.path.exists(raw) or md5(dst) not in (log.get(key), md5(raw))):
                shutil.copy2(dst, raw)
            if restore:
                shutil.copy2(raw, dst)
                log.pop(key, None)
            else:
                edit = os.path.join(ROOT, 'assets', '_edit', brand, name + '.jpg')   # owner-review retouch (tools/nocturne_fix.py)
                grade(Image.open(edit if os.path.exists(edit) else raw), seed=i + 7, **p).save(dst, quality=88, optimize=True)
                log[key] = md5(dst)
            n += 1
    json.dump(log, open(log_path, 'w'), indent=1, sort_keys=True)
    print('%s %d photos' % ('restored' if restore else 'graded', n))


if __name__ == '__main__':
    main()
