"""Promo card news (NOCTURNE 4 · MUON 3 · RANOK 3, 1080×1350) and the two brand main banners (1080×1080),
restyled to match the promo banners (generators/promo/build.py): campaign label, discount coupons, price and
period placeholders, bold type. Existing confirmed copy is kept; new campaign labels are proposals
(UMBRELLA + PROMO_COPY_CANDIDATES in build.py).

Run after the brand generators:  python3 generators/promo/cards.py
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('promo_build', os.path.join(HERE, 'build.py'))
pb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pb)
from build import B, SIDE_A, SIDE_B  # noqa: E402  (NOCTURNE product data; generators/nocturne is on sys.path via promo_build)

ROOT, KS, KSER, PERIOD = pb.ROOT, pb.KS, pb.KSER, pb.PERIOD
P, photo, sticker, notice = pb.P, pb.photo, pb.sticker, pb.notice
NOTICE_LIQUOR, NOTICE_OTHER = pb.NOTICE_LIQUOR, pb.NOTICE_OTHER
LIQ, MUF, RAF, pick = pb.LIQUOR, pb.MUON_F, pb.RANOK_F, pb.pick
MUON_PRICE = {'still': MUF['still']['price'], 'supper': MUF['supper']['set_price'], 'glowlamp': MUF['glowlamp']['price']}

# umbrella campaign per brand (proposal, EN — KO); alternatives in the report
UMBRELLA = {'nocturne': ('SIX MOODS', '여섯 가지 기분'), 'muon': ('WARM WEEK', '웜 위크'), 'ranok': ('PRIVATE POOL VILLA', '프라이빗 풀빌라')}

# where the product sits in each photo (fraction of width, height) and which labels are still drawn in code
FOCUS = {'n02_gin': (.5, .45), 'n03_fizz': (.72, .5), 'n04_feliz': (.52, .45), 'n05_snow': (.7, .5), 'n06_glow': (.55, .5),
         'n07_stac': (.5, .5), 'n01_lineup': (.5, .55), 'n09_stac_glass': (.5, .5),
         'm00_main_still_life': (.4, .6), 'm02_still_candle': (.65, .62), 'm03_supper_top': (.5, .5), 'm04_supper_detail': (.5, .5),
         'm05_afterglow_lamp': (.68, .45), 'r01_0600_sunrise': (.35, .55), 'r05_horizon_room': (.5, .5), 'r06_tide_suite': (.5, .5),
         'r07_salt_house': (.5, .5), 'r03_1700_bluehour': (.35, .55)}
LABEL_KEY = {'n03_fizz': 'fizz', 'n05_snow': 'snow'}
SIZES = {}


def _size(brand, name):
    if name not in SIZES:
        from PIL import Image
        url = pb.find_photo(brand, name)
        SIZES[name] = Image.open(os.path.join(ROOT, 'canvases', brand, url)).size
    return SIZES[name]


def fit(brand, name, x, y, w, h, zoom=1.0, extra=''):
    """Photo covering a w×h box, centred on the product (FOCUS). photo() needs a square-ish source; non-square
    photos are drawn at their own ratio here."""
    pw, ph = _size(brand, name)
    sc = max(w / pw, h / ph) * zoom
    dw, dh = pw * sc, ph * sc
    fx, fy = FOCUS.get(name, (.5, .5))
    ox = min(0, max(w - dw, w / 2 - fx * dw))
    oy = min(0, max(h - dh, h / 2 - fy * dh))
    url = pb.find_photo(brand, name)
    lab = ''
    if name in LABEL_KEY and pw == ph:
        lab = pb.cinematic.label_overlay(LABEL_KEY[name], dw / 1254.0, ox, oy)
    return ('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;overflow:hidden;%s">'
            '<div style="position:absolute;left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx;background:url(%s) 0 0/100%% 100%% no-repeat"></div>'
            '<div style="position:absolute;inset:0">%s</div></div>' % (x, y, w, h, extra, ox, oy, dw, dh, url, lab))


def page(title, w, h, root, bg):
    return pb.page(title, root, bg).replace('"width":1080,"height":1080', '"width":%d,"height":%d' % (w, h))


def card(inner, bg, fg, h=1350):
    return ('<div style="position:relative;width:1080px;height:%dpx;overflow:hidden;background:%s;color:%s;%s">%s</div>'
            % (h, bg, fg, KS, inner))


def write(brand, fn, title, html, bg, w=1080, h=1350):
    with open(os.path.join(ROOT, 'canvases', brand, fn), 'w', encoding='utf-8') as fh:
        fh.write(page(title, w, h, html, bg))


def chip(text, bg, fg, size=18, font="'Archivo Black',sans-serif", extra=''):
    return ('<span style="display:inline-block;background:%s;color:%s;font-family:%s;font-size:%spx;letter-spacing:.06em;'
            'padding:7px 14px;line-height:1.1;%s">%s</span>' % (bg, fg, font, size, extra, text))


def coupon(x, y, w, h, bg, fg, big, small, ko, notch_bg):
    return ('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;background:%s;color:%s;display:flex;flex-direction:column;'
            'align-items:center;justify-content:center;text-align:center;border-left:3px dashed %s;'
            '-webkit-mask:radial-gradient(circle 12px at 0 0,#0000 98%%,#000) top left/100%% 51%% no-repeat,radial-gradient(circle 12px at 0 100%%,#0000 98%%,#000) bottom left/100%% 51%% no-repeat;'
            'mask:radial-gradient(circle 12px at 0 0,#0000 98%%,#000) top left/100%% 51%% no-repeat,radial-gradient(circle 12px at 0 100%%,#0000 98%%,#000) bottom left/100%% 51%% no-repeat">'
            '<div style="font-family:Anton,sans-serif;font-size:%spx;line-height:1">%s</div>'
            '<div style="font-family:\'Archivo Black\',sans-serif;font-size:16px;margin-top:2px">%s</div>'
            '<div style="%s;font-size:12px;font-weight:700;margin-top:6px">%s</div></div>'
            % (x, y, w, h, bg, fg, notch_bg, min(int(h * .36), int(w * .3)), big, small, KS, ko))


def topbar(left, mid, right, color, top=56):
    return ('<div style="position:absolute;left:64px;right:64px;top:%dpx;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.3em;color:%s">'
            '<span>%s</span><span>%s</span><span>%s</span></div>' % (top, color, left, mid, right))


def period_bar(color, line, left='', right='', bottom=58):
    return ('<div style="position:absolute;left:64px;right:64px;bottom:%dpx;display:flex;justify-content:space-between;align-items:center;'
            'border-top:1px solid %s;padding-top:14px;font-size:15px;letter-spacing:.12em;color:%s"><span>%s</span><span>%s</span></div>'
            % (bottom, line, color, left or PERIOD, right))


# ───────────────────────── NOCTURNE ─────────────────────────
NB, NI, NG, NM = '#0B0B0C', '#EDE6DA', '#B08D57', '#8C857A'
RED = '#FF1F3D'


def n_main():
    en, ko = UMBRELLA['nocturne']
    chips = ''.join('<div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(237,230,218,.18);padding:6px 0">'
                    '<span style="font-size:13px;letter-spacing:.14em;color:%s">%s</span>'
                    '<span style="font-family:\'Archivo Black\',sans-serif;font-size:13px;color:%s">%s</span></div>'
                    % (NI, b['name'], b['accent'] if b['key'] not in ('feliz',) else '#FF7AB0', P(b['key'])[0])
                    for b in SIDE_A + SIDE_B)
    inner = (
        fit('nocturne', 'n01_lineup', 0, 300, 1080, 560)
        + '<div style="position:absolute;left:0;right:0;top:330px;height:200px;background:linear-gradient(180deg,#0B0B0C,rgba(11,11,12,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;top:700px;height:380px;background:linear-gradient(0deg,#0B0B0C 55%,rgba(11,11,12,0))"></div>'
        + topbar('NOCTURNE &amp; CO.', 'SIX MOODS · ONE HOUSE<span style="letter-spacing:.04em"> · 여섯 기분, 하나의 집</span>', 'EST. 2026', NM, 46)
        + '<div style="position:absolute;left:64px;top:96px">%s</div>' % chip('%s <span style="%s;font-weight:700;font-size:15px;letter-spacing:0">%s</span>' % (en, KS, ko), RED, '#fff', 19)
        + ('<h1 style="position:absolute;left:58px;top:146px;margin:0;font-family:\'Playfair Display\',serif;font-weight:400;font-size:84px;line-height:1;'
           'background:linear-gradient(180deg,#F3DDB0,#C9A46A 55%,#8E6A3A);-webkit-background-clip:text;background-clip:text;color:transparent">NOCTURNE &amp; CO.</h1>')
        + '<div style="position:absolute;left:64px;top:248px;font-family:\'Playfair Display\',serif;font-style:italic;font-size:32px;color:%s">Pour the mood. Play the moment. <span style="%s;font-style:normal;font-size:17px;color:%s">— 기분을 따르고, 순간을 연주하세요.</span></div>' % (NI, KS, NM)
        + sticker(846, 88, 176, RED, '#fff', [('6 MOODS', 'font-size:18px'), ('6', 'font-family:Anton,sans-serif;font-size:62px;margin:2px 0'), ('SONGS · 여섯 곡', '%s;font-size:12px;font-weight:700' % KS)], ring='rgba(255,255,255,.5)')
        + '<div style="position:absolute;left:64px;right:520px;top:770px">%s</div>' % chips
        + ('<div style="position:absolute;right:64px;top:800px;width:390px;text-align:right">'
           '<div style="font-family:\'Playfair Display\',serif;font-style:italic;font-size:26px;color:%s">Every mood has its own song.</div>'
           '<div style="margin-top:6px;font-size:16px;color:%s">모든 기분에는 저마다의 노래가 있어요.</div>'
           '<div style="margin-top:22px;display:inline-block;border:1px solid %s;color:%s;padding:12px 22px;font-size:16px;letter-spacing:.1em">%s</div></div>'
           % (NI, NM, NG, NI, 'SIDE A · SIDE B'))
        + notice(NOTICE_LIQUOR, NM))
    write('nocturne', 'Main.dc.html', 'NOCTURNE &amp; CO. 메인 배너', card(inner, NB, NI, 1080), NB, 1080, 1080)


def n_card1():
    en, ko = UMBRELLA['nocturne']
    inner = (
        fit('nocturne', 'n09_stac_glass', 0, 380, 1080, 760)
        + '<div style="position:absolute;left:0;right:0;top:380px;height:260px;background:linear-gradient(180deg,#0B0B0C,rgba(11,11,12,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,#0B0B0C 40%,rgba(11,11,12,0))"></div>'
        + topbar('NOCTURNE &amp; CO.', 'POUR THE MOOD<span style="letter-spacing:.04em"> · 기분을 따르세요</span>', '01 / 04', NM)
        + '<div style="position:absolute;left:64px;top:118px">%s</div>' % chip('%s <span style="%s;font-weight:700;font-size:15px;letter-spacing:0">%s</span>' % (en, KS, ko), RED, '#fff', 20)
        + '<h1 style="position:absolute;left:58px;top:170px;margin:0;font-family:Anton,sans-serif;font-weight:400;font-size:178px;line-height:.9;color:#F6F1F2">POUR<br><span style="color:%s">THE MOOD.</span></h1>' % NG
        + '<div style="position:absolute;left:66px;top:520px;font-size:24px;color:%s">기분을 따르세요.</div>' % NI
        + sticker(818, 470, 200, RED, '#fff', [('SIDE A', 'font-size:18px'), ('+', 'font-family:Anton,sans-serif;font-size:40px'), ('SIDE B', 'font-size:18px'), ('여섯 가지 기분', '%s;font-size:13px;font-weight:700;margin-top:4px' % KS)], rot=10, ring='rgba(255,255,255,.5)')
        + ('<div style="position:absolute;left:64px;right:64px;bottom:150px">'
           '<div style="%s;font-weight:400;font-size:52px;color:#fff">6가지 기분, 6곡의 노래</div>'
           '<div style="margin-top:12px;font-size:22px;color:%s">오늘 기분엔 어떤 한 잔이 어울릴까요?</div></div>' % (KSER, NI))
        + period_bar(NI, 'rgba(237,230,218,.2)', 'NOCTURNE &amp; CO. · EST. 2026', '옆으로 넘겨서 확인하기 →', 66)
        + notice(NOTICE_LIQUOR, NM, 22))
    write('nocturne', 'Card_01.dc.html', '카드뉴스 1', card(inner, NB, NI), NB)


def n_side(n, side_en, side_ko, title, brands, nxt):
    rows = ''
    for i, b in enumerate(brands):
        y = 300 + i * 300
        en, ko = P(b['key'])
        name_style = b['font'] + ';font-size:%dpx;line-height:1;color:%s' % (46 if b['key'] != 'snow' else 40, b['accent'] if b['key'] not in ('snow',) else '#FFFFFF')
        if b['key'] == 'feliz':
            name_style = b['font'] + ';font-size:50px;line-height:1;color:#FF5C9C'
        acc = b['accent'] if b['key'] not in ('snow', 'stac') else ('#C8102E' if b['key'] == 'snow' else '#8C4A1C')
        rows += ('<div style="position:absolute;left:64px;top:%dpx;width:952px;height:268px;background:#141215;border:1px solid #241f1c"></div>' % y
                 + fit('nocturne', pb.cinematic.photo_name(b['key'], 'pack'), 64, y, 230, 268)
                 + (('<div style="position:absolute;left:322px;top:%dpx;width:470px">'
                    '<div style="font-size:13px;letter-spacing:.14em;color:%s">%s · %s · ' + LIQ[b['key']]['abv'].replace('%', '%%') + ' ABV</div>'
                    '<div style="margin-top:10px;%s">%s</div>'
                    '<div style="margin-top:12px">%s</div>'
                    '<div style="margin-top:12px;font-family:\'Playfair Display\',serif;font-style:italic;font-size:20px;color:%s">%s</div>'
                    '<div style="margin-top:4px;font-size:15px;color:%s">%s</div>'
                    '<div style="margin-top:10px;font-family:\'Archivo Black\',sans-serif;font-size:18px;color:%s">' + LIQ[b['key']]['price'] + '</div></div>')
                    % (y + 24, NM, b['track'], b['type_ko'], name_style, b['name'] if b['key'] != 'feliz' else 'Feliz Noche',
                       chip('%s · <span style="%s;font-weight:700;letter-spacing:0">%s</span>' % (en, KS, ko), acc, '#fff', 14),
                       NI, pb.cinematic.full_copy(b), NM, b['ko'], NI))
                 + coupon(820, y, 196, 268, acc, '#fff', LIQ[b['key']]['abv'], LIQ[b['key']]['vol'].upper(), '도수 · 용량', '#0B0B0C'))
    inner = (
        topbar('NOCTURNE &amp; CO.', 'POUR THE MOOD<span style="letter-spacing:.04em"> · 기분을 따르세요</span>', '0%d / 04' % n, NM)
        + ('<div style="position:absolute;left:64px;top:118px"><div style="font-family:\'Playfair Display\',serif;font-style:italic;font-size:28px;color:%s">%s <span style="%s;font-style:normal;font-size:17px;color:%s">· %s</span></div>'
           '<h2 style="margin:12px 0 0;%s;font-weight:400;font-size:54px;line-height:1.2;color:#fff">%s</h2></div>' % (NG, side_en, KS, NM, side_ko, KSER, title))
        + rows
        + period_bar(NI, 'rgba(237,230,218,.2)', side_en.upper().split(' —')[0] + ' · ' + side_ko, nxt, 66)
        + notice(NOTICE_LIQUOR, NM, 22))
    write('nocturne', 'Card_%02d.dc.html' % n, '카드뉴스 %d' % n, card(inner, NB, NI), NB)


def n_card4():
    en, ko = UMBRELLA['nocturne']
    tickets = ''.join('<div style="display:flex;justify-content:space-between;align-items:center;padding:12px 18px;border-bottom:1px dashed rgba(11,11,12,.25)">'
                      '<span style="font-size:15px;letter-spacing:.12em;color:#0B0B0C">%s</span>'
                      '<span style="font-family:\'Archivo Black\',sans-serif;font-size:14px;color:%s">%s · %s</span></div>'
                      % (b['name'], '#B3001F', LIQ[b['key']]['abv'], LIQ[b['key']]['vol']) for b in SIDE_A + SIDE_B)
    inner = (
        topbar('NOCTURNE &amp; CO.', 'POUR THE MOOD<span style="letter-spacing:.04em"> · 기분을 따르세요</span>', '04 / 04', NM)
        + ('<div style="position:absolute;left:0;right:0;top:120px;text-align:center"><div style="font-family:\'Playfair Display\',serif;font-style:italic;font-size:30px;color:%s">Every mood has its own song.</div>'
           '<div style="margin-top:8px;font-size:17px;color:%s">모든 기분에는 저마다의 노래가 있어요.</div>'
           '<div style="margin-top:26px;font-family:Anton,sans-serif;font-size:120px;line-height:.95;color:#fff">%s</div>'
           '<div style="margin-top:10px;%s;font-weight:900;font-size:30px;color:%s">%s · %s</div></div>' % (NI, NM, en, KS, RED, ko, '6 SONGS · 여섯 곡'))
        + fit('nocturne', 'n01_lineup', 0, 470, 1080, 430)
        + '<div style="position:absolute;left:0;right:0;top:470px;height:120px;background:linear-gradient(180deg,#0B0B0C,rgba(11,11,12,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;top:800px;height:100px;background:linear-gradient(0deg,#0B0B0C,rgba(11,11,12,0))"></div>'
        + ('<div style="position:absolute;left:120px;right:120px;top:900px;background:%s;box-shadow:0 20px 50px rgba(0,0,0,.5)">'
           '<div style="background:#0B0B0C;color:%s;padding:12px 18px;font-family:\'Archivo Black\',sans-serif;font-size:15px;letter-spacing:.2em;display:flex;justify-content:space-between">'
           '<span>TRACK LIST · 도수 · 용량</span></div>%s</div>' % (NI, NG, tickets))
        + '<div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:18px;letter-spacing:.1em;color:%s">Pour the mood. Play the moment. <span style="letter-spacing:0">— 기분을 따르고, 순간을 연주하세요.</span></div>' % NI
        + notice(NOTICE_LIQUOR, NM, 22))
    write('nocturne', 'Card_04.dc.html', '카드뉴스 4', card(inner, NB, NI), NB)


# ───────────────────────── MUON ─────────────────────────
INK, STONE, COPPER, MUTE, HAIR = '#2A2825', '#E7E3DB', '#8C4F2C', '#6E675E', '#C9C1B4'
SER = "font-family:'Cormorant Garamond',serif"
MUON_PROMO = [('STILL', '캔들', 'still', 'm02_still_candle'), ('SLOW SUPPER', '테이블웨어', 'supper', 'm03_supper_top'),
              ('AFTERGLOW', '조명', 'glowlamp', 'm05_afterglow_lamp')]


def m_badge(x, y, d=190, line2='HOME LIVING'):
    return sticker(x, y, d, COPPER, '#F4EFE6', [('MUON', SER + ';font-size:20px;letter-spacing:.3em'), ('無溫', "font-family:'Noto Serif KR',serif;font-size:46px;margin:2px 0"),
                                                (line2, '%s;font-size:13px' % KS)], rot=0, font="'Cormorant Garamond',serif", ring='rgba(244,239,230,.45)')


def m_main():
    en, ko = UMBRELLA['muon']
    rows = ''.join('<div style="display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid %s;padding:12px 0">'
                   '<span style="font-size:14px;letter-spacing:.2em;color:%s">0%d %s<span style="letter-spacing:.04em"> · %s</span></span>'
                   '<span style="font-family:Inter,sans-serif;font-weight:600;font-size:14px;color:%s">%s</span></div>'
                   % (HAIR, INK, i + 1, n, k, COPPER, MUON_PRICE[key]) for i, (n, k, key, _) in enumerate(MUON_PROMO))
    inner = (
        fit('muon', 'm00_main_still_life', 0, 0, 1080, 1080)
        + '<div style="position:absolute;left:96px;top:96px;%s;font-weight:400;font-size:100px;line-height:1;color:%s">無<br>溫</div>' % (KSER, INK)
        + '<div style="position:absolute;left:520px;top:100px;font-size:13px;letter-spacing:.3em;color:%s">MUON · 무온 — HOME LIVING</div>' % MUTE
        + ('<div style="position:absolute;left:514px;top:140px;%s;font-weight:300;font-size:120px;line-height:.9;color:%s">%s</div>'
           % (SER, INK, en.replace(' ', '<br><span style="font-style:italic;color:%s">' % COPPER) + '</span>'))
        + '<div style="position:absolute;left:522px;top:372px;%s;font-weight:600;font-size:26px;color:%s">%s · 세 가지 라인 기획전</div>' % (KSER, INK, ko)
        + ('<div style="position:absolute;left:522px;top:430px;%s;font-style:italic;font-size:30px;color:%s">Make room for warmth.</div>'
           '<div style="position:absolute;left:522px;top:472px;font-size:16px;line-height:1.7;color:%s">온기가 머물 자리를 만들어요.<br>아무것도 없지만, 따뜻한.</div>' % (SER, INK, MUTE))
        + '<div style="position:absolute;left:522px;right:64px;top:560px">%s<div style="border-top:1px solid %s"></div></div>' % (rows, HAIR)
        + m_badge(820, 760, 180)
        + '<div style="position:absolute;left:522px;top:770px;font-size:15px;letter-spacing:.14em;color:%s">%s</div>' % (MUTE, 'CANDLE · TABLEWARE · LIGHT')
        + notice(NOTICE_OTHER, '#8C857A', 18))
    write('muon', 'Main.dc.html', 'MUON 브랜드 배너', card(inner, STONE, INK, 1080), STONE, 1080, 1080)


def m_card1():
    en, ko = UMBRELLA['muon']
    inner = (
        fit('muon', 'm03_supper_top', 380, 420, 700, 930)
        + '<div style="position:absolute;left:380px;top:420px;width:200px;height:930px;background:linear-gradient(90deg,%s,rgba(231,227,219,0))"></div>' % STONE
        + topbar('MUON — 나를 위한 한 끼', '', '01 / 03 →', MUTE)
        + '<div style="position:absolute;left:64px;top:118px;font-size:16px;color:%s">혼자 먹는 저녁도, 손님처럼</div>' % MUTE
        + ('<div style="position:absolute;left:58px;top:150px;%s;font-weight:300;font-size:176px;line-height:.86;color:%s;letter-spacing:-3px">%s</div>'
           % (SER, INK, en.replace(' ', '<br><span style="font-style:italic;color:%s">' % COPPER) + '</span>'))
        + '<div style="position:absolute;left:66px;top:470px;%s;font-weight:600;font-size:30px;color:%s">%s</div>' % (KSER, INK, ko)
        + ('<div style="position:absolute;left:66px;top:560px;width:330px"><div style="%s;font-weight:500;font-size:50px;line-height:1.02;color:%s">Every meal<br>is a <i style="color:%s">warm</i><br><i style="color:%s">welcome.</i></div>'
           '<div style="margin-top:26px;%s;font-weight:400;font-size:18px;line-height:1.65;color:%s">나를 위한 한 끼를<br>5분 만에 근사하게 차리는 법</div></div>' % (SER, INK, COPPER, COPPER, KSER, MUTE))
        + m_badge(820, 140, 200)
        + ('<div style="position:absolute;left:66px;top:1010px;width:300px;background:%s;color:#F4EFE6;padding:18px 20px">'
           '<div style="font-size:13px;letter-spacing:.2em">5 MINUTES · 5분</div><div style="margin-top:6px;%s;font-size:22px">그릇 하나, 불빛 하나, 향 하나</div>'
           '<div style="margin-top:6px;font-size:14px;letter-spacing:.1em">%s</div></div>' % (COPPER, KSER, 'STILL · SLOW SUPPER · AFTERGLOW'))
        + notice(NOTICE_OTHER, '#8C857A', 22))
    write('muon', 'Card_01.dc.html', 'MUON 카드뉴스 1 표지', card(inner, STONE, INK), STONE)


def m_card2():
    steps = [('/01', '그릇은 하나만, 비워서', '접시 하나 위에 여백을 남기면 음식이 더 귀해 보여요.', 'supper', 'SLOW SUPPER', 'm04_supper_detail'),
             ('/02', '천장 불은 끄고, 빛은 낮게', '식탁 근처의 작은 불빛 하나가 저녁의 분위기를 바꿉니다.', 'glowlamp', 'AFTERGLOW', 'm05_afterglow_lamp'),
             ('/03', '식사 전에 불 하나 붙이기', '향이 있는 고요함이 식사를 하나의 의식으로 만들어요.', 'still', 'STILL', 'm02_still_candle')]
    rows = ''
    for i, (n, t, d, key, name, ph) in enumerate(steps):
        y = 280 + i * 310
        en, ko = P(key)
        rows += ('<div style="position:absolute;left:64px;right:64px;top:%dpx;border-top:1px solid %s"></div>' % (y - 18, HAIR)
                 + (('<div style="position:absolute;left:64px;top:%dpx;width:560px"><div style="%s;font-style:italic;font-size:26px;color:%s">%s</div>'
                    '<div style="margin-top:6px;%s;font-size:34px;color:%s">%s</div><div style="margin-top:10px;font-size:17px;line-height:1.6;color:%s">%s</div>'
                    '<div style="margin-top:18px;display:flex;gap:10px;align-items:center">%s<span style="font-family:Inter,sans-serif;font-weight:600;font-size:16px;color:%s">' + MUON_PRICE[key] + '</span></div></div>')
                    % (y, SER, COPPER, n, KSER, INK, t, MUTE, d,
                       chip('%s · %s <span style="%s;font-weight:500;letter-spacing:0">%s</span>' % (name, en, KS, ko), COPPER, '#F4EFE6', 13, 'Inter,sans-serif'), INK))
                 + fit('muon', ph, 690, y, 326, 250))
    inner = (
        topbar('MUON — 나를 위한 한 끼', '', '02 / 03', MUTE)
        + '<h2 style="position:absolute;left:64px;top:116px;margin:0;%s;font-weight:400;font-size:52px;color:%s">테이블 세팅, 세 가지면 충분해요</h2>' % (KSER, INK)
        + '<div style="position:absolute;left:64px;top:194px;font-size:17px;color:%s">세팅에 필요한 건 MUON의 세 가지면 충분해요.</div>' % MUTE
        + rows
        + period_bar(MUTE, HAIR, 'MUON · 無溫', '다음 장 →', 66)
        + notice(NOTICE_OTHER, '#8C857A', 22))
    write('muon', 'Card_02.dc.html', 'MUON 카드뉴스 2 세 가지 방법', card(inner, STONE, INK), STONE)


def m_card3():
    en, ko = UMBRELLA['muon']
    tiles = ''
    for i, (n, k, key, ph) in enumerate(MUON_PROMO):
        x = 64 + i * 324
        pen, pko = P(key)
        tiles += (fit('muon', ph, x, 560, 300, 380)
                  + ('<div style="position:absolute;left:%dpx;top:956px;width:300px"><div style="%s;font-size:30px;color:#F1E6D3">%s <span style="%s;font-size:14px;color:#B5A994">%s</span></div>'
                     '<div style="margin-top:8px;font-family:Inter,sans-serif;font-weight:600;font-size:14px;color:#E7B98A">%s · %s</div>'
                     '<div style="margin-top:8px;display:flex;justify-content:space-between;align-items:baseline"><span style="font-family:Inter,sans-serif;font-weight:800;font-size:26px;color:#F1E6D3">%s</span>'
                     '<span style="font-size:15px;color:#B5A994">%s</span></div></div>' % (x, SER, n, KS, k, pen, pko, MUON_PRICE[key], k)))
    inner = (
        topbar('MUON — 나를 위한 한 끼', '', '03 / 03', '#B5A994')
        + ('<div style="position:absolute;left:64px;top:120px;%s;font-weight:300;font-size:112px;line-height:.92;color:#F1E6D3">Make room<br>for <i style="color:#E7B98A">warmth.</i></div>'
           '<div style="position:absolute;left:66px;top:350px;font-size:19px;line-height:1.7;color:#C9BDA8">온기가 머물 자리를 만들어요.<br>아무것도 없지만, 따뜻한.</div>' % SER)
        + m_badge(820, 130, 190)
        + '<div style="position:absolute;left:64px;top:480px;font-size:14px;letter-spacing:.24em;color:#B5A994">%s · %s — THREE LINES</div>' % (en, ko)
        + tiles
        + ('<div style="position:absolute;left:64px;right:64px;bottom:66px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(241,230,211,.25);padding-top:16px">'
           '<span style="font-size:15px;letter-spacing:.14em;color:#B5A994">%s</span>'
           '<span style="border:1px solid #F1E6D3;color:#F1E6D3;padding:12px 22px;%s;font-size:17px">컬렉션 보러 가기 →</span></div>' % ('MAKE ROOM FOR WARMTH', KSER))
        + notice(NOTICE_OTHER, '#8F8574', 22))
    write('muon', 'Card_03.dc.html', 'MUON 카드뉴스 3 마무리', card(inner, '#1E1B18', '#F1E6D3'), '#1E1B18')


# ───────────────────────── RANOK ─────────────────────────
RB, RT, RS, AMB = '#0A0F12', '#ECE8DF', '#9AA5AA', '#E7B070'
MAR = "font-family:'Marcellus',serif"


def r_head(n):
    return ('<div style="position:absolute;left:64px;right:64px;top:56px;display:flex;justify-content:space-between;align-items:center">'
            '<span style="%s;font-size:24px;letter-spacing:.3em;color:%s">RANOK <span style="%s;font-size:13px;letter-spacing:.1em">라녹</span></span>'
            '<span style="font-size:13px;letter-spacing:.3em;color:%s">0%d / 03</span></div>' % (MAR, RT, KSER, RS, n))


def r_pill(text, top):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;display:flex;justify-content:center"><div style="display:inline-flex;align-items:center;gap:14px;'
            'background:%s;color:%s;padding:12px 24px;border-radius:999px">%s</div></div>' % (top, AMB, RB, text))


def r_card1():
    en, ko = UMBRELLA['ranok']
    inner = (
        fit('ranok', pick('ranok', 'r10_private_pool', 'r01_0600_sunrise'), 0, 0, 1080, 1350)
        + '<div style="position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(10,15,18,.85),rgba(10,15,18,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:720px;background:linear-gradient(0deg,#0A0F12 45%,rgba(10,15,18,0))"></div>'
        + r_head(1)
        + ('<div style="position:absolute;left:0;right:0;top:700px;text-align:center"><div style="%s;font-size:24px;color:%s">바다 앞 숙소에서</div>'
           '<div style="margin-top:14px;%s;font-weight:400;font-size:96px;line-height:1.15;color:%s">아무것도<br>안 하는 법</div>'
           '<div style="margin-top:16px;%s;font-size:20px;letter-spacing:.42em;color:%s">FIVE WAYS<span style="%s;letter-spacing:.04em"> · 다섯 가지</span></div></div>' % (KSER, RS, KSER, RT, MAR, AMB, KSER))
        + r_pill('<span style="%s;font-size:22px">%s</span><span style="width:1px;height:22px;background:%s;opacity:.4"></span><span style="font-size:15px;font-weight:700">%s · 온수풀 · 자쿠지</span>' % (MAR, en, RB, ko), 1110)
        + '<div style="position:absolute;left:0;right:0;top:1180px;text-align:center;font-size:15px;letter-spacing:.14em;color:%s">%s · 옆으로 넘겨보세요 →</div>' % (RS, '제주 서귀포 · 오션뷰 독채')
        + notice(NOTICE_OTHER, '#7F8A8F', 22))
    write('ranok', 'Card_01.dc.html', 'RANOK 카드뉴스 1 표지', card(inner, RB, RT), RB)


def r_card2():
    ways = [('01', '알람을 끄고, 파도에 눈뜨기', '커튼 사이로 들어오는 첫 빛이 알람입니다.'), ('02', '커피는 천천히 내리기', '김이 피어오르는 걸 끝까지 바라봅니다.'),
            ('03', '자쿠지에서 수평선 보기', '따뜻한 물에 몸을 담그면 하루의 속도가 느려집니다.'), ('04', '수평선만 보며 멍하니', '할 일 목록은 객실 밖에 두고 들어옵니다.'),
            ('05', '블루아워에 불 켜지 않기', '해 진 뒤 푸른 시간을 그대로 두세요.')]
    rows = ''.join('<div style="display:flex;gap:28px;align-items:baseline;border-top:1px solid #1E2A30;padding:20px 0">'
                   '<span style="%s;font-size:28px;color:%s">%s</span><div><div style="%s;font-size:32px;color:%s">%s</div>'
                   '<div style="margin-top:6px;%s;font-size:17px;color:%s">%s</div></div></div>' % (MAR, AMB, n, KSER, RT, t, KSER, RS, d) for n, t, d in ways)
    en, ko = UMBRELLA['ranok']
    inner = (
        r_head(2)
        + fit('ranok', pick('ranok', 'r11_jacuzzi', 'r03_1700_bluehour'), 64, 120, 952, 250)
        + '<div style="position:absolute;left:64px;right:64px;top:400px">%s<div style="border-top:1px solid #1E2A30"></div></div>' % rows
        + ('<div style="position:absolute;left:64px;right:64px;top:1080px;background:%s;color:%s;padding:22px 28px;display:flex;justify-content:space-between;align-items:center">'
           '<div><div style="%s;font-size:26px">%s <span style="%s;font-size:17px">· %s</span></div><div style="margin-top:6px;font-size:15px;letter-spacing:.1em">%s</div></div>'
           '<div style="text-align:right;font-size:16px;line-height:1.6;font-weight:700">체크인 %s<br>체크아웃 %s</div></div>' % (AMB, RB, MAR, en, KSER, ko, RAF['pool'], RAF['checkin'], RAF['checkout']))
        + '<div style="position:absolute;left:0;right:0;top:1218px;text-align:center;%s;font-size:16px;color:%s">다음 장 →</div>' % (KSER, RS)
        + notice(NOTICE_OTHER, '#7F8A8F', 22))
    write('ranok', 'Card_02.dc.html', 'RANOK 카드뉴스 2 다섯 가지 방법', card(inner, RB, RT), RB)


TAG_KO = {'JACUZZI': '자쿠지', 'POOL': '온수 풀', 'POOL+BBQ': '풀 · 바비큐'}


def r_card3():
    en, ko = UMBRELLA['ranok']
    rooms = [(rm['name'], rm['cap'] + ' · ' + rm['price'], ph, tag) for rm, ph, tag in zip(RAF['rooms'], [pick('ranok', n, f) for n, f in (('r22_villa_horizon', 'r05_horizon_room'), ('r23_villa_tide', 'r06_tide_suite'), ('r24_villa_salt', 'r07_salt_house'))], ('JACUZZI', 'POOL', 'POOL+BBQ'))]
    rows = ''
    for i, (n, p, ph, tag) in enumerate(rooms):
        y = 470 + i * 220
        rows += (fit('ranok', ph, 64, y, 300, 196)
                 + ('<div style="position:absolute;left:392px;top:%dpx;right:64px"><div style="display:flex;align-items:center;gap:14px">'
                    '<span style="%s;font-size:36px;color:%s">%s</span>'
                    '<span style="background:%s;color:%s;border-radius:999px;padding:5px 12px;font-family:\'Archivo Black\',sans-serif;font-size:13px;letter-spacing:.06em;white-space:nowrap">%s'
                    '<span style="%s;font-weight:700;font-size:12px;letter-spacing:0;margin-left:6px">%s</span></span></div>'
                    '<div style="margin-top:8px;%s;font-size:16px;color:%s">%s</div>'
                    '<div style="margin-top:14px;%s;font-size:15px;color:%s">자세히 보기 →</div></div>'
                    % (y + 26, MAR, RT, n, AMB, RB, tag, KS, TAG_KO[tag], KSER, RS, p, KSER, AMB)))
    inner = (
        r_head(3)
        + ('<div style="position:absolute;left:0;right:0;top:130px;text-align:center"><div style="%s;font-size:72px;line-height:1.1;color:%s">Let your days<br>flow with the sea.</div>'
           '<div style="margin-top:16px;%s;font-size:20px;color:%s">당신의 하루가 바다와 함께 흐르도록.</div></div>' % (MAR, RT, KSER, RS))
        + r_pill('<span style="%s;font-size:20px">%s</span><span style="font-size:15px;font-weight:700">%s · %s</span>' % (MAR, en, ko, '오션뷰 독채 3동'), 380)
        + rows
        + ('<div style="position:absolute;left:64px;right:64px;bottom:66px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #1E2A30;padding-top:16px">'
           '<span style="%s;font-size:15px;color:%s">RANOK · 아침이라는 뜻</span><span style="border:1px solid %s;color:%s;padding:12px 24px;%s;font-size:17px">예약하기 →</span></div>' % (KSER, '#C9D0D3', RT, RT, KSER))
        + notice(NOTICE_OTHER, '#A9B3B7', 22))
    write('ranok', 'Card_03.dc.html', 'RANOK 카드뉴스 3 마무리', card(inner, RB, RT), RB)


def main():
    n_main(); n_card1()
    n_side(2, 'Side A — bold moods', '대담한 기분', '짜릿하고 대담한 기분엔', SIDE_A, '다음 장: 고요하고 따뜻한 기분 →')
    n_side(3, 'Side B — quiet moods', '고요한 기분', '고요하고 따뜻한 기분엔', SIDE_B, '다음 장: 마무리 →')
    n_card4()
    m_main(); m_card1(); m_card2(); m_card3()
    r_card1(); r_card2(); r_card3()
    print('wrote promo cards (10) + brand mains (2)')


if __name__ == '__main__':
    main()
