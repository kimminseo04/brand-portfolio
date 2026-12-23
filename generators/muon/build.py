import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from objects import (Scene, uid, _r as r, plate_top, quatrefoil, vase_tall, bottle, bowl_side, tumbler,
                     candle, stones, lamp, icon, CHALK, COPPER, GREIGE, CHAR, SHADOW)
from photo import grain_css, with_photo, find_photo, desktop1920, DESKTOP_W  # noqa: E402
from facts import MUON as MUON_F  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'canvases', 'muon')

INK = '#2A2825'
MUTE = '#5F5A51'
HAIR = '#BDB6A9'
STONE = '#E7E3DB'
COPPER_T = '#8C4F2C'
NIGHT = '#1E1B18'
SERIF = "font-family: 'Cormorant Garamond', serif"
KSERIF = "font-family: 'Noto Serif KR', serif"
SANS = "font-family: 'Noto Sans KR', sans-serif"

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400'
         '&amp;family=Noto+Serif+KR:wght@300;400;500;600&amp;family=Noto+Sans+KR:wght@300;400;500&amp;display=swap" rel="stylesheet">')


def page(title, lang, w, h, root, css=''):
    body_css = ('body{margin:0;background:#E7E3DB;word-break:keep-all}' if w in (860, 1440, 1920)
                else 'body{margin:0;word-break:keep-all}')
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
            '<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>\n%s\n%s</style>\n</helmet>\n'
            '%s\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\n'
            'class Component extends DCLogic { renderVals() { return {}; } }\n</script>\n</body>\n</html>\n'
            % (lang, title, FONTS, body_css + grain_css(.08), css, root, w, h))


def write(name, text):
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(text)


def backdrop(sc, wall=('#E8E4DB', '#D5D0C5'), cloth=('#D6D1C6', '#C3BDB0'), ground=None, folds=True):
    i = uid()
    w, h = sc.w, sc.h
    g = ground if ground is not None else h * .78
    defs = (
        '<linearGradient id="%sw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
        '<linearGradient id="%sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
        '<linearGradient id="%sf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="%sd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s" stop-opacity=".07"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>'
        % (i, wall[0], wall[1], i, cloth[0], cloth[1], i, i, SHADOW, SHADOW))
    body = '<rect width="%d" height="%d" fill="url(#%sw)"/>' % (w, h, i)
    if folds:
        body += ('<path d="M%s -20 C%s %s %s %s %s %s C%s %s %s %s %s %s L%s -20 Z" fill="url(#%sf)"/>' % (
            r(.52 * w), r(.60 * w), r(.18 * h), r(.56 * w), r(.36 * h), r(.66 * w), r(.56 * h),
            r(.72 * w), r(.68 * h), r(.82 * w), r(.76 * h), r(1.02 * w), r(.80 * h), r(1.02 * w), i))
        body += ('<path d="M%s -20 C%s %s %s %s %s %s C%s %s %s %s %s %s L%s -20 Z" fill="url(#%sd)"/>' % (
            r(.70 * w), r(.74 * w), r(.14 * h), r(.71 * w), r(.28 * h), r(.80 * w), r(.44 * h),
            r(.86 * w), r(.54 * h), r(.94 * w), r(.60 * h), r(1.02 * w), r(.64 * h), r(1.02 * w), i))
    body += ('<path d="M0 %s C%s %s %s %s %s %s C%s %s %s %s %s %s L%d %d L0 %d Z" fill="url(#%sc)"/>' % (
        r(g), r(.17 * w), r(g - .03 * h), r(.38 * w), r(g + .03 * h), r(.58 * w), r(g),
        r(.76 * w), r(g - .03 * h), r(.9 * w), r(g), w, r(g - .015 * h), w, h, h, i))
    body += ('<path d="M0 %s C%s %s %s %s %s %s S%s %s %s %s" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2"/>' % (
        r(g + .09 * h), r(.2 * w), r(g + .06 * h), r(.42 * w), r(g + .12 * h), r(.66 * w), r(g + .09 * h),
        r(.92 * w), r(g + .1 * h), w, r(g + .08 * h)))
    sc.raw(defs, body)


def flat(sc, c0='#DAD5CA', c1='#CEC8BB', angle=(0, 0, 1, 1)):
    i = uid()
    sc.raw('<linearGradient id="%sw" x1="%s" y1="%s" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
           % (i, angle[0], angle[1], angle[2], angle[3], c0, c1),
           '<rect width="%d" height="%d" fill="url(#%sw)"/>' % (sc.w, sc.h, i))


FILL = 'position:absolute;left:0;top:0;width:%dpx;height:%dpx'


# =====================================================================
# 1080 x 1080 banners
# =====================================================================

def banner_main():
    sc = Scene(1080, 1080)
    with_photo(sc, 'muon', 'm01_hero_still_life', '50% 50%')
    backdrop(sc, ground=836)
    sc.side(vase_tall(), 172, 944, 1.3)
    sc.side(bottle(), 340, 964, 1.55)
    sc.side(candle(COPPER, True, 'MUON'), 566, 988, 1.75)
    sc.side(stones(), 770, 970, 1.25)
    sc.side(bowl_side(GREIGE), 934, 1014, 1.05)
    icons = ''.join(icon(n, 28, INK) for n in ('bowl', 'plate', 'cup', 'candle', 'lamp'))
    root = '''<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; background: #E3DFD6; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  <div style="position: absolute; left: 96px; top: 84px; writing-mode: vertical-rl; %(kserif)s; font-weight: 300; font-size: 128px; line-height: 1; letter-spacing: 0.04em">無溫</div>
  <div style="position: absolute; left: 252px; top: 100px; writing-mode: vertical-rl; font-size: 14px; letter-spacing: 0.34em; color: %(mute)s">MUON · 무온 — HOME LIVING</div>
  <div style="position: absolute; right: 96px; top: 96px; display: flex; gap: 20px">%(icons)s</div>
  <div style="position: absolute; left: 560px; top: 196px; width: 424px; display: flex; flex-direction: column">
    <h1 style="margin: 0; %(serif)s; font-weight: 300; font-size: 84px; line-height: 0.98; letter-spacing: -0.01em">Make room<br>for <span style="font-style: italic; color: %(cu)s">warmth.</span></h1>
    <div style="width: 56px; height: 1px; background: %(ink)s; margin: 36px 0 22px"></div>
    <p style="margin: 0; font-size: 18px; font-weight: 300; line-height: 1.8; color: #3B3833">온기가 머물 자리를 만들어요.<br>아무것도 없지만, 따뜻한.</p>
    <div style="display: flex; flex-direction: column; margin-top: 34px; font-size: 13px; letter-spacing: 0.22em; color: %(mute)s">
      <div style="display: flex; justify-content: space-between; padding: 11px 0; border-top: 1px solid %(hair)s"><span>01 STILL</span><span>CANDLE</span></div>
      <div style="display: flex; justify-content: space-between; padding: 11px 0; border-top: 1px solid %(hair)s"><span>02 SLOW SUPPER</span><span>TABLEWARE</span></div>
      <div style="display: flex; justify-content: space-between; padding: 11px 0; border-top: 1px solid %(hair)s; border-bottom: 1px solid %(hair)s"><span>03 AFTERGLOW</span><span>LIGHT</span></div>
    </div>
  </div>
</div>''' % dict(ink=INK, mute=MUTE, hair=HAIR, cu=COPPER_T, serif=SERIF, kserif=KSERIF,
                svg=sc.svg(FILL % (1080, 1080)), icons=icons)
    write('Main.dc.html', page('MUON 브랜드 배너', 'ko', 1080, 1080, root))


def banner_still():
    sc = Scene(1080, 1080)
    with_photo(sc, 'muon', 'm02_still_candle', scrim=('bottom', 'rgba(231,227,219,.92)', 300))
    flat(sc, '#EAE6DE', '#DDD8CD', (0, 0, 0, 1))
    i = uid()
    sc.raw('<radialGradient id="%sg" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".22"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>' % i,
           '<circle cx="540" cy="640" r="430" fill="url(#%sg)"/>' % i)
    j = uid()
    sc.raw('<linearGradient id="%ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D4CFC3"/><stop offset="1" stop-color="#C3BDB0"/></linearGradient>' % j,
           '<rect y="900" width="1080" height="180" fill="url(#%ss)"/><rect y="900" width="1080" height="2" fill="#fff" opacity=".5"/>' % j)
    sc.side(bowl_side(GREIGE), 250, 930, .9)
    sc.side(stones(), 840, 922, 1.5)
    sc.side(candle(COPPER, True, 'STILL'), 540, 918, 2.3)
    root = '''<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  <div style="position: absolute; left: 96px; right: 96px; top: 80px; display: flex; justify-content: space-between; padding-bottom: 20px; border-bottom: 1px solid %(hair)s; font-size: 13px; letter-spacing: 0.3em; color: %(mute)s"><span>MUON — CANDLE</span><span>N°01</span></div>
  <h1 style="position: absolute; left: 0; right: 0; top: 150px; margin: 0; text-align: center; %(serif)s; font-weight: 300; font-size: 290px; line-height: 0.85; letter-spacing: 0.06em; padding-left: 0.06em">STILL</h1>
  <div style="position: absolute; left: 96px; right: 96px; top: 950px; display: flex; justify-content: space-between; align-items: baseline">
    <span style="%(serif)s; font-style: italic; font-weight: 300; font-size: 54px; line-height: 1">Stillness, scented.</span>
    <span style="font-size: 18px; font-weight: 300">향이 있는 고요함.</span>
  </div>
</div>''' % dict(ink=INK, mute=MUTE, hair=HAIR, serif=SERIF, svg=sc.svg(FILL % (1080, 1080)))
    write('Banner_Still.dc.html', page('MUON STILL 배너', 'ko', 1080, 1080, root))


def banner_supper():
    sc = Scene(1080, 1080)
    with_photo(sc, 'muon', 'm03_supper_banner', scrim=('bottom', 'rgba(231,227,219,.8)', 300))
    flat(sc, '#E6E3D9', '#DDDACF')
    sc.top(quatrefoil('cream', 11, 110), 190, 240, 600, -8)
    sc.top(quatrefoil('cream', 12, 90, True), 150, 790, 460, 12)
    sc.top(plate_top('cream', 13, .62, 110, True), 800, 570, 560)
    sc.top(plate_top('cream', 14, .64, 60, True), 540, 995, 230)
    icons = ''.join(icon(n, 28, INK) for n in ('plate', 'bowl', 'cup'))
    root = '''<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  <div style="position: absolute; left: 120px; top: 110px; writing-mode: vertical-rl; %(kserif)s; font-weight: 400; font-size: 60px; line-height: 1; letter-spacing: 0.06em">모든 식사는 따뜻한 환대</div>
  <div style="position: absolute; left: 204px; top: 150px; writing-mode: vertical-rl; %(kserif)s; font-weight: 400; font-size: 22px; line-height: 1; letter-spacing: 0.14em">그 이상은 필요 없어요.</div>
  <div style="position: absolute; right: 96px; top: 96px; display: flex; gap: 20px">%(icons)s</div>
  <div style="position: absolute; left: 640px; top: 150px; width: 344px; display: flex; flex-direction: column">
    <span style="%(serif)s; font-weight: 300; font-size: 64px; line-height: 1">N°02</span>
    <span style="margin-top: 14px; font-size: 15px; letter-spacing: 0.34em">SLOW SUPPER</span>
    <div style="width: 100%%; height: 1px; background: %(hair)s; margin: 14px 0 12px"></div>
    <span style="font-size: 13px; letter-spacing: 0.12em; color: %(mute)s">TABLEWARE · 테이블웨어</span>
  </div>
  <p style="position: absolute; %(cpos)s; width: 330px; margin: 0; %(serif)s; font-style: italic; font-weight: 500; font-size: 34px; line-height: 1.25">Every meal is a warm welcome. Nothing more.</p>
</div>''' % dict(cpos=('left: 120px; top: 930px' if find_photo('muon', 'm03_supper_banner') else 'left: 660px; top: 884px'), ink=INK, mute=MUTE, hair=HAIR, serif=SERIF, kserif=KSERIF, svg=sc.svg(FILL % (1080, 1080)), icons=icons)
    write('Banner_SlowSupper.dc.html', page('MUON SLOW SUPPER 배너', 'ko', 1080, 1080, root))


def banner_afterglow():
    sc = Scene(1080, 1080)
    with_photo(sc, 'muon', 'm05_afterglow_lamp')
    flat(sc, '#221F1B', '#161411', (0, 0, 0, 1))
    i = uid()
    sc.raw('<linearGradient id="%ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2D2925"/><stop offset="1" stop-color="#1B1815"/></linearGradient>'
           '<radialGradient id="%sr" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".30"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>' % (i, i),
           '<rect y="930" width="1080" height="150" fill="url(#%ss)"/><rect y="930" width="1080" height="1.5" fill="#fff" opacity=".12"/>'
           '<ellipse cx="790" cy="940" rx="300" ry="34" fill="url(#%sr)"/>' % (i, i))
    sc.side(lamp(GREIGE, True), 790, 934, 1.55)
    root = '''<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; color: #F1E8D8; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  <div style="position: absolute; left: 96px; right: 96px; top: 80px; display: flex; justify-content: space-between; align-items: center; font-size: 13px; letter-spacing: 0.3em; color: #A8A092"><span>MUON — LIGHT</span>%(lamp)s</div>
  <div style="position: absolute; left: 96px; top: 170px; writing-mode: vertical-rl; font-size: 14px; letter-spacing: 0.5em; color: #A8A092">AFTERGLOW</div>
  <div style="position: absolute; left: 96px; top: 540px; width: 480px; display: flex; flex-direction: column; gap: 26px">
    <h1 style="margin: 0; %(serif)s; font-weight: 300; font-size: 66px; line-height: 1.06">Just enough<br>light to change<br><span style="font-style: italic; color: #E3B27E">everything.</span></h1>
    <p style="margin: 0; font-size: 18px; font-weight: 300; color: #BDB19B">모든 걸 바꾸기에 딱 충분한 빛.</p>
  </div>
  <div style="position: absolute; left: 96px; right: 96px; top: 992px; display: flex; justify-content: space-between; font-size: 13px; letter-spacing: 0.3em; color: #A8A092"><span>AFTERGLOW · 조명</span><span>N°03</span></div>
</div>''' % dict(serif=SERIF, svg=sc.svg(FILL % (1080, 1080)), lamp=icon('lamp', 26, '#A8A092'))
    write('Banner_Afterglow.dc.html', page('MUON AFTERGLOW 배너', 'ko', 1080, 1080, root))


# =====================================================================
# 1080 x 1350 card news
# =====================================================================

def card_meta(n, label='MUON — 나를 위한 한 끼', color=MUTE, hair=HAIR):
    return ('<div style="position: absolute; left: 96px; right: 96px; top: 80px; display: flex; justify-content: space-between; padding-bottom: 20px; border-bottom: 1px solid %s; font-size: 13px; letter-spacing: 0.3em; color: %s"><span>%s</span><span>%s</span></div>'
            % (hair, color, label, n))


def card_1():
    sc = Scene(1080, 1350)
    flat(sc, '#E9E5DC', '#DFDACF', (0, 0, 0, 1))
    sc.top(plate_top('cream', 21, .62, 110, True), 810, 1010, 580)
    sc.top(quatrefoil('cream', 22, 90, True), 250, 1130, 430, 10)
    sc.top(plate_top('cream', 23, .64, 60, True), 560, 1275, 190)
    with_photo(sc, 'muon', 'm03_supper_top', '50% 60%', flip=True, box=(470, 500, 610, 850), bg='#E9E5DC', feather=('rect', 90))
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  %(meta)s
  <div style="position: absolute; left: 96px; top: 168px; display: flex; flex-direction: column; gap: 30px">
    <p style="margin: 0; font-size: 22px; font-weight: 300; color: %(mute)s">혼자 먹는 저녁도, 손님처럼</p>
    <h1 style="margin: 0; %(serif)s; font-weight: 300; font-size: 128px; line-height: 0.98; letter-spacing: -0.01em">Every meal<br>is a <span style="font-style: italic; color: %(cu)s">warm<br>welcome.</span></h1>
  </div>
  <p style="position: absolute; left: 96px; top: 712px; width: 420px; margin: 0; %(kserif)s; font-weight: 400; font-size: 28px; line-height: 1.55">나를 위한 한 끼를<br>5분 만에 근사하게<br>차리는 법</p>
</div>''' % dict(ink=INK, mute=MUTE, cu=COPPER_T, serif=SERIF, kserif=KSERIF, svg=sc.svg(FILL % (1080, 1350)),
                meta=card_meta('01 / 03 →'))
    write('Card_01.dc.html', page('MUON 카드뉴스 1 표지', 'ko', 1080, 1350, root))


def card_2():
    rows = [
        ('/01', '그릇은 하나만, 비워서', '접시 하나 위에 여백을 남기면 음식이 더 귀해 보여요.', 'plate'),
        ('/02', '천장 불은 끄고, 빛은 낮게', '식탁 근처의 작은 불빛 하나가 저녁의 분위기를 바꿉니다.', 'lamp'),
        ('/03', '식사 전에 불 하나 붙이기', '향이 있는 고요함이 식사를 하나의 의식으로 만들어요.', 'candle'),
    ]
    html = ''
    for k, (n, t, d, kind) in enumerate(rows):
        sc = Scene(190, 190)
        if kind == 'plate':
            sc.top(plate_top('cream', 31, .66, 60, True), 95, 95, 176)
            with_photo(sc, 'muon', 'm04_supper_detail')
        elif kind == 'lamp':
            sc.side(lamp(GREIGE, True, glow=False), 95, 184, .46)
            with_photo(sc, 'muon', 'm05_afterglow_lamp', '85% 50%')
        else:
            sc.side(candle(COPPER, True, None, glow=False), 95, 186, .85)
            with_photo(sc, 'muon', 'm02_still_candle', '50% 60%')
        last = ' border-bottom: 1px solid %s;' % HAIR if k == 2 else ''
        html += '''<div style="display: flex; align-items: center; justify-content: space-between; gap: 32px; padding: 44px 0; border-top: 1px solid %(hair)s;%(last)s">
        <div style="display: flex; flex-direction: column; gap: 12px; flex: 1">
          <span style="%(serif)s; font-size: 28px; color: %(cu)s">%(n)s</span>
          <span style="%(kserif)s; font-weight: 400; font-size: 34px; line-height: 1.3">%(t)s</span>
          <span style="font-size: 21px; font-weight: 300; line-height: 1.6; color: %(mute)s">%(d)s</span>
        </div>
        <div style="width: 190px; height: 190px; flex: none">%(svg)s</div>
      </div>
      ''' % dict(hair=HAIR, last=last, serif=SERIF, kserif=KSERIF, cu=COPPER_T, mute=MUTE, n=n, t=t, d=d,
                 svg=sc.svg('display:block;width:190px;height:190px'))
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: %(stone)s; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">
  %(meta)s
  <h2 style="position: absolute; left: 96px; top: 168px; margin: 0; %(kserif)s; font-weight: 400; font-size: 48px; line-height: 1.3">테이블 세팅, 세 가지면 충분해요</h2>
  <div style="position: absolute; left: 96px; right: 96px; top: 300px; display: flex; flex-direction: column">
      %(rows)s</div>
  <span style="position: absolute; left: 96px; bottom: 80px; font-size: 16px; letter-spacing: 0.1em; color: %(mute)s">다음 장 →</span>
</div>''' % dict(stone=STONE, ink=INK, mute=MUTE, kserif=KSERIF, meta=card_meta('02 / 03'), rows=html)
    write('Card_02.dc.html', page('MUON 카드뉴스 2 세 가지 방법', 'ko', 1080, 1350, root))


def card_3():
    sc = Scene(1080, 1350)
    flat(sc, '#221F1B', '#161411', (0, 0, 0, 1))
    i = uid()
    sc.raw('<linearGradient id="%ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2D2925"/><stop offset="1" stop-color="#1B1815"/></linearGradient>'
           '<radialGradient id="%sr" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".28"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>' % (i, i),
           '<rect y="1040" width="1080" height="310" fill="url(#%ss)"/><rect y="1040" width="1080" height="1.5" fill="#fff" opacity=".12"/>'
           '<ellipse cx="540" cy="1050" rx="320" ry="36" fill="url(#%sr)"/>' % (i, i))
    sc.side(candle(COPPER, True, 'MUON'), 540, 1046, 2.3)
    with_photo(sc, 'muon', 'm02_still_candle', '50% 62%', box=(96, 560, 888, 540), bg='#161411')
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; color: #F1E8D8; font-family: 'Noto Sans KR', sans-serif">
  %(svg)s
  %(meta)s
  <h2 style="position: absolute; left: 96px; top: 168px; margin: 0; %(serif)s; font-weight: 300; font-size: 120px; line-height: 0.98; letter-spacing: -0.01em">Make room<br>for <span style="font-style: italic; color: #E3B27E">warmth.</span></h2>
  <p style="position: absolute; left: 96px; top: 440px; margin: 0; font-size: 24px; font-weight: 300; line-height: 1.7; color: #D5CAB6">온기가 머물 자리를 만들어요.<br>아무것도 없지만, 따뜻한.</p>
  <div style="position: absolute; left: 96px; right: 96px; top: 1140px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; font-size: 14px; letter-spacing: 0.18em; color: #BDB19B">
    <span>01 STILL · 캔들</span><span>02 SLOW SUPPER · 테이블웨어</span><span>03 AFTERGLOW · 조명</span>
  </div>
</div>''' % dict(serif=SERIF, svg=sc.svg(FILL % (1080, 1350)),
                meta=card_meta('03 / 03', color='#A8A092', hair='#3A342E'))
    write('Card_03.dc.html', page('MUON 카드뉴스 3 마무리', 'ko', 1080, 1350, root))


# =====================================================================
# Detail page 860 wide
# =====================================================================

def label(num, text):
    return ('<div style="width: 150px; flex: none; font-size: 12px; letter-spacing: 0.3em; color: %s; padding-top: 10px">%s  %s</div>'
            % (COPPER_T, num, text))


def detail():
    # hero scene
    hs = Scene(740, 620)
    with_photo(hs, 'muon', 'm03_supper_top')
    flat(hs, '#D9D4C9', '#CBC5B8')
    hs.top(quatrefoil('cream', 41, 100), 200, 215, 330, -6)
    hs.top(plate_top('cream', 42, .62, 110, True), 528, 330, 400)
    hs.top(plate_top('cream', 43, .64, 60, True), 250, 505, 220)
    hs.top(plate_top('clay', 44, .6, 50, True), 626, 570, 120)
    # side-view still life
    ss = Scene(740, 520)
    with_photo(ss, 'muon', 'm04_supper_detail')
    backdrop(ss, ground=392, folds=True)
    ss.side(tumbler(GREIGE), 110, 468, 1.35)
    ss.side(bowl_side(GREIGE), 330, 480, 1.2)
    ss.side(bowl_side(CHAR, rim='#8A8070'), 568, 480, 1.05)
    ss.side(bowl_side(GREIGE), 568, 398, .78)
    ss.side(bottle(), 690, 470, .9)

    def tile(sc_fn, bg):
        sc = Scene(350, 300)
        flat(sc, bg[0], bg[1])
        sc_fn(sc)
        return sc.svg('display:block;width:100%;height:auto')

    items = [
        ('디너 플레이트', '지름 27cm · 20,900원', lambda s: s.top(plate_top('cream', 51, .7, 90), 175, 150, 250), ('#DAD5CA', '#CFC9BC')),
        ('디저트 플레이트', '지름 20cm · 15,900원', lambda s: s.top(quatrefoil('cream', 52, 70), 175, 150, 210, 8), ('#E1DDD3', '#D6D1C5')),
        ('딥 볼', '지름 15cm · 12,900원', lambda s: s.top(plate_top('cream', 53, .66, 60, True), 175, 150, 220), ('#E1DDD3', '#D6D1C5')),
        ('머그', '용량 350ml · 12,900원', lambda s: s.side(tumbler(GREIGE), 175, 232, 1.75), ('#DAD5CA', '#CFC9BC')),
    ]
    # real photo of each piece where it exists (tools/muon_set.py), else the drawn one
    SET_PHOTO = {'디너 플레이트': 'm08_set_dinner', '디저트 플레이트': 'm08_set_dessert', '딥 볼': 'm08_set_bowl', '머그': 'm08_set_mug',
                 '밥공기': 'm08_set_rice', '오벌 플래터': 'm08_set_oval'}

    def set_tile(name, fn, bg):
        # owner 2026-12-10: THE SET shows the pieces alone, no backdrop -> transparent cut-outs when present
        cut = find_photo('muon', SET_PHOTO[name].replace('m08_set_', 'm08_cut_'))
        if cut:
            return ('<div role="img" aria-label="%s" style="aspect-ratio: 7 / 6; background: url(%s) center/82%% no-repeat"></div>' % (name, cut))
        url = find_photo('muon', SET_PHOTO[name])
        if url:
            return '<div role="img" aria-label="%s" style="aspect-ratio: 7 / 6; background: #DAD5CA url(%s) center/cover"></div>' % (name, url)
        return tile(fn, bg)

    # add-on pieces sold separately (only when their photo exists)
    for nm, size, price in MUON_F['supper'].get('addons', []):
        if find_photo('muon', SET_PHOTO[nm]):
            items.append((nm, '%s · %s · 단품' % (size, price), None, None))
    grid = ''
    for name, spec, fn, bg in items:
        grid += '''<div style="display: flex; flex-direction: column; gap: 14px">
          %(svg)s
          <div style="display: flex; flex-direction: column; gap: 6px"><span style="%(kserif)s; font-weight: 400; font-size: 22px">%(n)s</span><span style="font-size: 13px; color: %(mute)s">%(s)s</span></div>
          <div style="display: flex; justify-content: flex-end; border-top: 1px solid %(hair)s; padding-top: 10px; font-size: 12px; letter-spacing: 0.14em; color: %(mute)s">more →</div>
        </div>
        ''' % dict(svg=set_tile(name, fn, bg), kserif=KSERIF, n=name, s=spec, mute=MUTE, hair=HAIR)

    cols = ''
    # glaze swatches cropped from the real set photos (owner-referenced v2 set, 2026-12-10)
    for nm, g, ko in (('Speckled White', 'ivory', '점박이 백토 · 무광'), ('Raw Texture', 'celadon', '거친 흙 질감')):  # owner 12-23: all white, matte rough stoneware
        cs = Scene(230, 230)
        cs.top(plate_top(g if g in ('cream', 'sage', 'clay') else 'cream', 60 + len(nm), .66, 70, True), 115, 115, 206)
        gurl = find_photo('muon', 'm09_glaze_%s' % g)
        swatch = ('<div role="img" aria-label="%s 표면" style="aspect-ratio: 1; background: url(%s) center/cover"></div>' % (nm, gurl)) if gurl else cs.svg('display:block;width:100%;height:auto')
        cols += '''<div style="display: flex; flex-direction: column; gap: 12px">%s<div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid %s; padding-top: 10px"><span style="font-size: 18px; font-weight: 500">%s</span><span style="font-size: 13px; color: %s">%s</span></div></div>
        ''' % (swatch, HAIR, nm, MUTE, ko)

    def row(a, b, last=False):
        bb = ' border-bottom: 1px solid %s;' % HAIR if last else ''
        return '<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-top: 1px solid %s;%s"><span style="color: %s">%s</span><span>%s</span></div>' % (HAIR, bb, MUTE, a, b)

    def faq(q, last=False):
        bb = ' border-bottom: 1px solid %s;' % HAIR if last else ''
        return '<div style="display: flex; justify-content: space-between; align-items: center; padding: 22px 0; border-top: 1px solid %s;%s %s; font-size: 18px"><span>%s</span><span style="color: %s">→</span></div>' % (HAIR, bb, KSERIF, q, MUTE)

    root = '''<div style="width: 860px; box-sizing: border-box; background: %(stone)s; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">

  <div style="display: flex; justify-content: space-between; align-items: center; padding: 34px 60px; border-bottom: 1px solid %(hair)s">
    <span style="%(serif)s; font-size: 22px; letter-spacing: 0.24em">MUON</span>
    <span style="font-size: 12px; letter-spacing: 0.3em; color: %(mute)s">SLOW SUPPER · N°02</span>
  </div>

  <div style="padding: 72px 60px 0">
    <h1 style="margin: 0; %(serif)s; font-weight: 300; font-size: 104px; line-height: 0.95; letter-spacing: -0.005em">SLOW SUPPER</h1>
    <div style="display: flex; justify-content: space-between; align-items: center; gap: 24px; margin-top: 36px">
      <p style="margin: 0; max-width: 400px; font-size: 14px; line-height: 1.8; font-weight: 300; color: %(mute)s">Every meal is a warm welcome. Nothing more.<br>모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.</p>
      <a href="#set" style="display: inline-flex; align-items: center; gap: 12px; height: 44px; padding: 0 26px; box-sizing: border-box; border: 1px solid %(ink)s; border-radius: 999px; font-size: 14px; letter-spacing: 0.08em; white-space: nowrap">catalog →</a>
    </div>
  </div>
  <div style="padding: 44px 60px 0">%(hero)s</div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l1)s
    <div style="flex: 1; display: flex; flex-direction: column; gap: 26px">
      <h2 style="margin: 0; %(kserif)s; font-weight: 400; font-size: 38px; line-height: 1.3">나를 위한 한 끼도,<br>대접입니다.</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.9; font-weight: 300; color: #3B3833">손님이 올 때만 꺼내는 그릇이 아니라, 혼자 먹는 평범한 저녁에도 꺼내고 싶은 그릇. SLOW SUPPER는 장식을 덜어내고 흙의 질감과 여백만 남겼습니다.</p>
    </div>
  </div>
  <div style="padding: 70px 60px 0">%(still)s</div>

  <div id="set" style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l2)s
    <div style="flex: 1; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 44px 24px">
      %(grid)s
    </div>
  </div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l4)s
    <div style="flex: 1; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px">
      %(cols)s
    </div>
  </div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l5)s
    <div style="flex: 1; display: flex; flex-direction: column; gap: 40px">
      <div style="display: flex; flex-direction: column; font-size: 17px">
        %(r1)s%(r2)s%(r3)s
      </div>
      <div style="display: flex; flex-direction: column">
        %(f1)s%(f2)s%(f3)s
      </div>
      <p style="margin: 0; font-size: 13px; font-weight: 300; color: %(mute)s; line-height: 1.7">※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.</p>
    </div>
  </div>

  <div style="padding: 130px 60px 80px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
    <h2 style="margin: 0; %(serif)s; font-weight: 300; font-size: 64px; line-height: 1.05">Make room <span style="font-style: italic; color: %(cu)s">for warmth.</span></h2>
    <span style="%(kserif)s; font-size: 18px; color: %(mute)s">온기가 머물 자리를 만들어요.</span>
    <span style="font-size: 13px; letter-spacing: 0.4em; color: %(mute)s">MUON · 無溫</span>
  </div>
</div>''' % dict(stone=STONE, ink=INK, hair=HAIR, mute=MUTE, cu=COPPER_T, serif=SERIF, kserif=KSERIF,
                hero=hs.svg('display:block;width:100%;height:auto', label='SLOW SUPPER 식기를 위에서 본 모습'),
                still=(('<div role="img" aria-label="SLOW SUPPER 식기 세트" style="aspect-ratio: 16 / 9; background: url(%s) center/cover"></div>' % find_photo('muon', 'm08_set_group'))
                       if find_photo('muon', 'm08_set_group') else ss.svg('display:block;width:100%;height:auto', label='SLOW SUPPER 식기를 옆에서 본 모습')),
                l1=label('/01', 'CONCEPT'), l2=label('/02', 'THE SET'),
                l4=label('/03', 'COLOR'), l5=label('/04', 'SPEC &amp; CARE'),
                grid=grid, cols=cols,
                r1=row('소재', '스톤웨어 (점박이 백토 · 무광 마감)'), r2=row('식기세척기', '사용 가능'), r3=row('전자레인지 · 오븐', '전자레인지 가능 · 오븐 불가', True),
                f1=faq('배송은 얼마나 걸리나요?'), f2=faq('선물 포장이 가능한가요?'), f3=faq('사용 전에 길들여야 하나요?', True))
    write('Detail_SlowSupper.dc.html', page('MUON SLOW SUPPER 상세페이지', 'ko', 860, 4300, root,
                                            'a{color:%s;text-decoration:none}a:hover{color:%s}\n' % (INK, COPPER_T)))


PH = '[00]'  # unused since owner picked the copy 2026-12-23 (candidates in .ai-team/issue-36/plan.md)


def detail_still():
    """STILL candle detail page, 860 wide (issue #36, owner 12-21: the first-purchase product).
    Order: first piece -> one room before/after -> spec -> goes well with AFTERGLOW / SLOW SUPPER (no discount wording)."""
    f = MUON_F['still']
    wax, burn, wick = [s.strip() for s in f['spec'].split('·')]
    burn = burn.replace('연소 ', '')  # row label already says 연소 시간 -> '약 45시간'

    # hero: the real candle photo, drawn candle as fallback
    hs = Scene(740, 740)
    with_photo(hs, 'muon', 'm02_still_candle', '50% 60%')
    flat(hs, '#EAE6DE', '#DDD8CD', (0, 0, 0, 1))
    hs.side(stones(), 560, 640, 1.2)
    hs.side(candle(COPPER, True, 'STILL'), 370, 640, 2.0)

    # one room, before / after (photos m24_still_before / m24_still_after from GPT; drawn room until they arrive)
    def room(lit):
        sc = Scene(350, 440)
        with_photo(sc, 'muon', 'm24_still_after' if lit else 'm24_still_before')
        if lit:
            flat(sc, '#3A322A', '#221E1A', (0, 0, 0, 1))
            i = uid()
            sc.raw('<radialGradient id="%sg" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".42"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>' % i,
                   '<circle cx="175" cy="300" r="210" fill="url(#%sg)"/>' % i)
        else:
            flat(sc, '#C9CCCD', '#AEB2B4', (0, 0, 0, 1))
        j = uid()
        sc.raw('<linearGradient id="%st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
               % ((j,) + (('#4A3F35', '#2C2520') if lit else ('#B8B5AE', '#A29F98'))),
               '<rect y="350" width="350" height="90" fill="url(#%st)"/>' % j)
        if lit:
            sc.side(candle(COPPER, True, None), 175, 356, .9)
        return sc.svg('display:block;width:100%;height:auto', label='캔들을 켜기 %s의 원룸' % ('후' if lit else '전'))

    def row(a, b, last=False):
        bb = ' border-bottom: 1px solid %s;' % HAIR if last else ''
        return ('<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-top: 1px solid %s;%s">'
                '<span style="color: %s">%s</span><span>%s</span></div>' % (HAIR, bb, MUTE, a, b))

    # goes well with: the other two lines, confirmed copy only, regular prices from facts.py
    def pair(photo, fallback, kind, name, en, ko, price):
        sc = Scene(350, 350)
        with_photo(sc, 'muon', photo)
        fallback(sc)
        return '''<div style="display: flex; flex-direction: column; gap: 14px">
          %(svg)s
          <div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid %(hair)s; padding-top: 12px"><span style="%(serif)s; font-size: 32px; font-weight: 300; line-height: 1">%(n)s</span><span style="font-size: 12px; letter-spacing: 0.08em; color: %(mute)s">%(k)s</span></div>
          <span style="font-size: 14px; font-weight: 300; line-height: 1.7; color: %(mute)s">%(en)s<br>%(ko)s</span>
          <span style="font-size: 14px">%(p)s</span>
        </div>''' % dict(svg=sc.svg('display:block;width:100%;height:auto', label=name), hair=HAIR, serif=SERIF, mute=MUTE,
                         n=name, k=kind, en=en, ko=ko, p=price)

    def lamp_fb(s):
        flat(s, '#221F1B', '#161411', (0, 0, 0, 1))
        s.side(lamp(GREIGE, True), 175, 320, .8)

    def supper_fb(s):
        flat(s, '#E1DDD3', '#D6D1C5')
        s.top(plate_top('cream', 81, .62, 100, True), 175, 175, 280)

    pairs = (pair('m05_afterglow_lamp', lamp_fb, 'LIGHT · 조명', 'Afterglow',
                  'Just enough light to change everything.', '모든 걸 바꾸기에 딱 충분한 빛.', MUON_F['glowlamp']['price']) +
             pair('m11_supper_bright' if find_photo('muon', 'm11_supper_bright') else 'm03_supper_top', supper_fb,
                  'TABLEWARE · 테이블웨어', 'Slow Supper', 'Every meal is a warm welcome. Nothing more.',
                  '모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.', MUON_F['supper']['set_price']))

    root = '''<div style="width: 860px; box-sizing: border-box; background: %(stone)s; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">

  <div style="display: flex; justify-content: space-between; align-items: center; padding: 34px 60px; border-bottom: 1px solid %(hair)s">
    <span style="%(serif)s; font-size: 22px; letter-spacing: 0.24em">MUON</span>
    <span style="font-size: 12px; letter-spacing: 0.3em; color: %(mute)s">STILL · N°01</span>
  </div>

  <div style="padding: 72px 60px 0">
    <span style="font-size: 12px; letter-spacing: 0.3em; color: %(cu)s">CANDLE · 캔들</span>
    <h1 style="margin: 18px 0 0; %(serif)s; font-weight: 300; font-size: 150px; line-height: 0.9; letter-spacing: 0.06em">STILL</h1>
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; margin-top: 30px">
      <p style="margin: 0; %(serif)s; font-style: italic; font-weight: 300; font-size: 40px; line-height: 1.1">Stillness, scented.<br><span style="font-family: 'Noto Sans KR', sans-serif; font-style: normal; font-size: 16px; color: %(mute)s">향이 있는 고요함.</span></p>
      <div style="display: flex; flex-direction: column; align-items: flex-end; gap: 6px; white-space: nowrap"><span style="font-size: 26px; font-weight: 400">%(price)s</span><span style="font-size: 13px; color: %(mute)s">%(spec)s</span></div>
    </div>
  </div>
  <div style="padding: 44px 60px 0">%(hero)s</div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l1)s
    <div style="flex: 1; display: flex; flex-direction: column; gap: 26px">
      <h2 style="margin: 0; %(kserif)s; font-weight: 400; font-size: 38px; line-height: 1.3">처음 들이는 온기 하나</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.9; font-weight: 300; color: #3B3833">큰 가구를 바꾸지 않아도 돼요. 저녁에 불 하나를 켜는 것만으로 방의 온도가 달라져요.</p>
    </div>
  </div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l2)s
    <div style="flex: 1; display: flex; flex-direction: column; gap: 22px">
      <h2 style="margin: 0; %(kserif)s; font-weight: 400; font-size: 32px; line-height: 1.3">같은 방, 불 하나 차이</h2>
      <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px">
        <div style="display: flex; flex-direction: column; gap: 12px">%(before)s<div style="display: flex; justify-content: space-between; border-top: 1px solid %(hair)s; padding-top: 10px; font-size: 13px; letter-spacing: 0.14em; color: %(mute)s"><span>BEFORE</span><span>켜기 전</span></div></div>
        <div style="display: flex; flex-direction: column; gap: 12px">%(after)s<div style="display: flex; justify-content: space-between; border-top: 1px solid %(hair)s; padding-top: 10px; font-size: 13px; letter-spacing: 0.14em; color: %(cu)s"><span>AFTER</span><span>켠 뒤</span></div></div>
      </div>
    </div>
  </div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l3)s
    <div style="flex: 1; display: flex; flex-direction: column; gap: 40px">
      <div style="display: flex; flex-direction: column; font-size: 17px">
        %(r1)s%(r2)s%(r3)s%(r4)s%(r5)s%(r6)s
      </div>
      <p style="margin: 0; font-size: 13px; font-weight: 300; color: %(mute)s; line-height: 1.7">※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.</p>
    </div>
  </div>

  <div style="display: flex; gap: 40px; padding: 100px 60px 0">
    %(l4)s
    <div style="flex: 1; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
      %(pairs)s
    </div>
  </div>

  <div style="padding: 130px 60px 80px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
    <h2 style="margin: 0; %(serif)s; font-weight: 300; font-size: 64px; line-height: 1.05">Make room <span style="font-style: italic; color: %(cu)s">for warmth.</span></h2>
    <span style="%(kserif)s; font-size: 18px; color: %(mute)s">온기가 머물 자리를 만들어요.</span>
    <span style="font-size: 13px; letter-spacing: 0.4em; color: %(mute)s">MUON · 無溫</span>
  </div>
</div>''' % dict(stone=STONE, ink=INK, hair=HAIR, mute=MUTE, cu=COPPER_T, serif=SERIF, kserif=KSERIF, ph=PH,
                price=f['price'], spec=f['spec'],
                hero=hs.svg('display:block;width:100%;height:auto', label='돌 받침 위에 켜 둔 STILL 구리 캔들'),
                before=room(False), after=room(True), pairs=pairs,
                l1=label('/01', 'FIRST PIECE'), l2=label('/02', 'ONE ROOM'),
                l3=label('/03', 'SPEC'), l4=label('/04', 'WITH'),
                r1=row('가격', f['price']), r2=row('왁스 · 용량', wax), r3=row('연소 시간', burn), r4=row('심지', wick),
                r5=row('향', f['scent']), r6=row('용기', f['vessel'], True))
    write('Detail_Still.dc.html', page('MUON STILL 상세페이지', 'ko', 860, 3547, root,
                                       'a{color:%s;text-decoration:none}a:hover{color:%s}\n' % (INK, COPPER_T)))


# =====================================================================
# Landing page, fluid at 1440
# =====================================================================

def landing():
    hs = Scene(1312, 620)
    with_photo(hs, 'muon', 'm01_hero_still_life', '0% 100%')
    backdrop(hs, ground=500)
    hs.side(vase_tall(), 230, 600, 1.35)
    hs.side(bottle(), 410, 612, 1.5)
    hs.side(candle(COPPER, True, 'MUON'), 660, 626, 2.0)
    hs.side(stones(), 930, 616, 1.5)
    hs.side(bowl_side(GREIGE), 1130, 640, 1.05)

    def sq(fn, bg=('#DAD5CA', '#CFC9BC'), size=600, dark=False):
        sc = Scene(size, size)
        flat(sc, bg[0], bg[1])
        fn(sc)
        return sc

    about = sq(lambda s: (s.top(quatrefoil('cream', 71, 90), 220, 230, 360, -8),
                          s.top(plate_top('cream', 72, .64, 60, True), 400, 420, 300)), size=560)
    with_photo(about, 'muon', 'm06_vase')
    t1 = Scene(600, 600)
    flat(t1, '#E9E5DC', '#DDD8CD', (0, 0, 0, 1))
    i = uid()
    t1.raw('<linearGradient id="%ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D4CFC3"/><stop offset="1" stop-color="#C3BDB0"/></linearGradient>' % i,
           '<rect y="470" width="600" height="130" fill="url(#%ss)"/><rect y="470" width="600" height="2" fill="#fff" opacity=".5"/>' % i)
    t1.side(candle(COPPER, True, 'STILL'), 270, 490, 1.9)
    t1.side(stones(), 470, 494, .9)
    with_photo(t1, 'muon', 'm02_still_candle')
    t2 = Scene(600, 600)
    flat(t2, '#E1DDD3', '#D6D1C5')
    t2.top(quatrefoil('cream', 73, 90, True), 190, 210, 330, -8)
    t2.top(plate_top('cream', 74, .62, 100, True), 400, 390, 380)
    t2.top(plate_top('cream', 75, .64, 50, True), 170, 470, 190)
    # bright ivory-linen tableware shot for the collection tile (owner 2026-12-10); supper top-down until it arrives
    with_photo(t2, 'muon', 'm11_supper_bright' if find_photo('muon', 'm11_supper_bright') else 'm03_supper_top')
    t3 = Scene(600, 600)
    flat(t3, '#221F1B', '#161411', (0, 0, 0, 1))
    j = uid()
    t3.raw('<linearGradient id="%ss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2D2925"/><stop offset="1" stop-color="#1B1815"/></linearGradient>' % j,
           '<rect y="500" width="600" height="100" fill="url(#%ss)"/><rect y="500" width="600" height="1.5" fill="#fff" opacity=".12"/>' % j)
    t3.side(lamp(GREIGE, True), 300, 500, 1.05)
    with_photo(t3, 'muon', 'm05_afterglow_lamp')

    def tile(sc, kind, name, sub, dark=False):
        c = '#F1E8D8' if dark else INK
        m = '#A8A092' if dark else MUTE
        return '''<a href="#" style="flex: 1 1 340px; display: flex; flex-direction: column; gap: 16px; color: inherit">
        %(svg)s
        <div style="display: flex; gap: 12px; justify-content: space-between; align-items: baseline; border-top: 1px solid %(hair)s; padding-top: 14px"><span style="%(serif)s; font-size: 40px; font-weight: 300; line-height: 1; white-space: nowrap">%(n)s</span><span style="font-size: 12px; letter-spacing: 0.08em; color: %(m)s; white-space: nowrap">%(k)s →</span></div>
        <span style="font-size: 15px; font-weight: 300; color: %(m)s">%(s)s</span>
      </a>''' % dict(svg=sc.svg('display:block;width:100%;height:auto'), hair=HAIR, serif=SERIF, n=name, m=MUTE, k=kind, s=sub)

    tiles = (tile(t1, 'CANDLE · 캔들', 'STILL', 'Stillness, scented. — 향이 있는 고요함.') +
             tile(t2, 'TABLEWARE · 테이블웨어', 'Slow Supper', 'Every meal is a warm welcome. Nothing more. — 모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.') +
             tile(t3, 'LIGHT · 조명', 'Afterglow', 'Just enough light to change everything. — 모든 걸 바꾸기에 딱 충분한 빛.'))

    root = '''<div style="width: 100%%; box-sizing: border-box; background: %(stone)s; color: %(ink)s; font-family: 'Noto Sans KR', sans-serif">

  <div style="display: flex; flex-wrap: wrap; gap: 16px; justify-content: space-between; align-items: center; padding: 26px 64px">
    <span style="%(serif)s; font-size: 24px; letter-spacing: 0.24em">MUON</span>
    <div style="display: flex; flex-wrap: wrap; gap: 36px; font-size: 13px; letter-spacing: 0.2em"><a href="#about">ABOUT</a><a href="#collection">COLLECTION</a><a href="#story">STORY</a></div>
  </div>

  <div style="padding: 48px 64px 0; display: flex; flex-direction: column; align-items: center">
    <h1 style="margin: 0; %(serif)s; font-weight: 300; font-size: clamp(120px, 27vw, 400px); line-height: 0.86; letter-spacing: 0.04em; padding-left: 0.04em">MUON</h1>
    <div style="width: 100%%; max-width: 1312px; display: flex; flex-wrap: wrap; gap: 12px; justify-content: space-between; margin-top: 40px; padding: 18px 0; border-top: 1px solid %(hair)s; border-bottom: 1px solid %(hair)s; font-size: 13px; letter-spacing: 0.2em; color: %(mute)s">
      <span>無溫 · HOME LIVING</span><span style="%(serif)s; font-size: 22px; font-style: italic; letter-spacing: 0.02em; color: %(ink)s">Make room for warmth.</span><span>온기가 머물 자리를 만들어요.</span>
    </div>
  </div>
  <div style="padding: 40px 64px 0; max-width: 1440px; margin: 0 auto; box-sizing: border-box">%(hero)s</div>

  <div id="about" style="display: flex; flex-wrap: wrap; gap: 48px; align-items: center; justify-content: center; padding: 150px 64px 0; max-width: 1312px; margin: 0 auto; box-sizing: border-box">
    <div style="flex: 1 1 340px; max-width: 520px">%(about)s</div>
    <div style="flex: 1 1 340px; max-width: 520px; display: flex; flex-direction: column; gap: 26px">
      <span style="font-size: 12px; letter-spacing: 0.3em; color: %(cu)s">/01  ABOUT</span>
      <h2 style="margin: 0; %(kserif)s; font-weight: 400; font-size: 40px; line-height: 1.35">더하는 대신 덜어내서<br>남는 것.</h2>
      <p style="margin: 0; font-size: 17px; font-weight: 300; line-height: 1.9; color: #3B3833">불빛 하나, 그릇 하나, 향 하나만으로 충분한 집을 위해 MUON을 만들었습니다. 아무것도 없지만, 따뜻한 자리.</p>
    </div>
  </div>

  <div id="collection" style="padding: 150px 64px 0; max-width: 1312px; margin: 0 auto; box-sizing: border-box; display: flex; flex-direction: column; gap: 56px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center">
      <span style="font-size: 12px; letter-spacing: 0.3em; color: %(cu)s">/02  COLLECTION</span>
      <h2 style="margin: 0; %(serif)s; font-weight: 300; font-size: clamp(36px, 9vw, 64px); letter-spacing: 0.12em; line-height: 1">COLLECTION</h2>
    </div>
    <div style="display: flex; flex-wrap: wrap; gap: 32px">%(tiles)s</div>
  </div>

  <div id="story" style="padding: 170px 64px 150px; display: flex; flex-direction: column; gap: 30px; align-items: center; text-align: center">
    <span style="font-size: 12px; letter-spacing: 0.3em; color: %(cu)s">/03  STORY</span>
    <p style="margin: 0; %(kserif)s; font-weight: 300; font-size: 50px; line-height: 1.4; max-width: 900px"><span style="font-weight: 600; color: %(cu)s">無</span> 비어 있음, <span style="font-weight: 600; color: %(cu)s">溫</span> 따뜻함.</p>
    <p style="margin: 0; font-size: 17px; font-weight: 300; color: %(mute)s; line-height: 1.9; max-width: 560px">비워서 남는 것이 따뜻함이 된다는 믿음으로, 무온은 집 안의 작은 자리를 만듭니다.</p>
  </div>

  <div style="padding: 48px 64px; border-top: 1px solid %(hair)s; display: flex; flex-wrap: wrap; gap: 16px; justify-content: space-between; align-items: center; font-size: 13px; color: %(mute)s">
    <span style="%(serif)s; font-size: 22px; letter-spacing: 0.24em; color: %(ink)s">MUON</span>
    <span>포트폴리오용 가상 브랜드입니다.</span>
  </div>
</div>''' % dict(stone=STONE, ink=INK, hair=HAIR, mute=MUTE, cu=COPPER_T, serif=SERIF, kserif=KSERIF,
                hero=hs.svg('display:block;width:100%;height:auto', label='MUON 컬렉션 정물'),
                about=about.svg('display:block;width:100%;height:auto'), tiles=tiles)
    css = 'a{color:%s;text-decoration:none}a:hover{color:%s}\n' % (INK, COPPER_T)
    root, css = desktop1920(root, css)
    write('Landing.dc.html', page('MUON 랜딩페이지', 'ko', DESKTOP_W, 3500, root, css))


if __name__ == '__main__':
    # main banner, line banners and card news are now promo-style (generators/promo/build.py, cards.py)
    detail()
    detail_still()
    landing()
    print('ok')
