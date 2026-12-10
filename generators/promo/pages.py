"""Promo sections for the detail pages (860) and the responsive landing pages, matching the promo banners.

Runs after the brand generators (it edits their freshly written Detail_*/Landing dc.html):
  detail  — a campaign band at the top and a price / benefit box after the hero
  landing — a brand bar on top and a line-up / villas section after the hero
Numbers stay [placeholders]. Idempotent: a page that already has data-promo is left alone.

Run:  python3 generators/promo/pages.py
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tree import root_children  # noqa: E402

_spec = importlib.util.spec_from_file_location('promo_cards', os.path.join(HERE, 'cards.py'))
pc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pc)
pb = pc.pb
P, UMBRELLA, KS, KSER, PERIOD, chip, fit = pc.P, pc.UMBRELLA, pc.KS, pc.KSER, pc.PERIOD, pc.chip, pc.fit
B, SIDE_A, SIDE_B = pc.B, pc.SIDE_A, pc.SIDE_B
ROOT = pb.ROOT

THEME = {
    'nocturne': dict(bg='#0B0B0C', fg='#EDE6DA', sub='#8C857A', acc='#FF1F3D', acc_fg='#FFFFFF', line='rgba(237,230,218,.18)',
                     head="font-family:Anton,sans-serif", serif="font-family:'Playfair Display',serif", cta='구매하기 →'),
    'muon': dict(bg='#E7E3DB', fg='#2A2825', sub='#6E675E', acc='#8C4F2C', acc_fg='#F4EFE6', line='#C9C1B4',
                 head="font-family:'Cormorant Garamond',serif;font-weight:300", serif="font-family:'Cormorant Garamond',serif", cta='구매하기 →'),
    'ranok': dict(bg='#0A0F12', fg='#ECE8DF', sub='#9AA5AA', acc='#E7B070', acc_fg='#0A0F12', line='#1E2A30',
                  head="font-family:'Marcellus',serif", serif="font-family:'Marcellus',serif", cta='예약하기 →'),
}


def with_fonts(src):
    """The promo blocks use Anton / Archivo Black / Inter, which the brand pages do not load."""
    return src.replace('<helmet>\n', '<helmet>\n' + pb.FONTS + '\n', 1)


def insert(src, at, html):
    """Insert html before root child number `at` (len(children) = before the root closes)."""
    _, close, kids = root_children(src)
    pos = kids[at][0] if at < len(kids) else close
    return src[:pos] + html + src[pos:]


# ───────── detail ─────────

def band(brand, label, info):
    t = THEME[brand]
    en, ko = UMBRELLA[brand]
    return ('<div data-promo="band" style="position:relative;background:%s;color:%s;padding:18px 56px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:18px;letter-spacing:.08em">%s <span style="%s;font-weight:700;font-size:15px;letter-spacing:0">· %s</span></span>'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:16px;letter-spacing:.06em">%s</span>'
            '<span style="%s;font-size:14px;letter-spacing:.1em;font-weight:700">%s</span></div>'
            % (t['acc'], t['acc_fg'], en, KS, ko, label, KS, info))


def buybox(brand, name, en, ko, rows, price, price_note):
    t = THEME[brand]
    info = ''.join('<div style="display:flex;justify-content:space-between;gap:20px;border-top:1px solid %s;padding:12px 0;font-size:16px">'
                   '<span style="color:%s;flex:none">%s</span><span style="text-align:right">%s</span></div>' % (t['line'], t['sub'], k, v) for k, v in rows)
    return ('<div data-promo="buy" style="padding:24px 56px 64px"><div style="border:1px solid %s;padding:36px 40px;display:flex;gap:40px;flex-wrap:wrap;align-items:stretch">'
            '<div style="flex:1 1 300px;min-width:0">'
            '<div style="font-size:13px;letter-spacing:.28em;color:%s">PRODUCT INFO · 제품 정보</div>'
            '<div style="margin-top:10px;%s;font-size:40px;line-height:1.1">%s</div>'
            '<div style="margin-top:12px">%s</div>'
            '<div style="margin-top:18px">%s<div style="border-top:1px solid %s"></div></div></div>'
            '<div style="flex:0 0 220px;background:%s;color:%s;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:28px 20px">'
            '<div style="font-size:13px;letter-spacing:.2em">PRICE · 가격</div>'
            '<div style="margin-top:10px;font-family:\'Archivo Black\',sans-serif;font-size:28px;line-height:1.2">%s</div>'
            '<div style="%s;font-size:13px;font-weight:700;margin-top:6px">%s</div>'
            '<div style="margin-top:20px;border:1.5px solid %s;padding:10px 22px;%s;font-size:16px;font-weight:700">%s</div></div></div></div>'
            % (t['line'], t['sub'], t['serif'], name, chip('%s · <span style="%s;font-weight:700;letter-spacing:0">%s</span>' % (en, KS, ko), t['acc'], t['acc_fg'], 14),
               info, t['line'], t['acc'], t['acc_fg'], price, KS, price_note, t['acc_fg'], KS, t['cta']))


def detail_pages():
    L, M, R = pb.LIQUOR, pb.MUON_F, pb.RANOK_F
    s_en, s_ko = P('stac')
    st = L['stac']
    sup = M['supper']
    hz = R['rooms'][0]
    jobs = [
        ('nocturne', 'Detail_Stacvore.dc.html', 0, 2, band('nocturne', 'STACVORE · %s' % s_en, '%s · %s · %s 숙성' % (st['abv'], st['vol'], st['age'])),
         buybox('nocturne', 'STACVORE', s_en, s_ko, [('도수 · 용량', '%s · %s' % (st['abv'], st['vol'])), ('숙성', '%s · 버번 캐스크' % st['age']),
                                                   ('원재료', st['ingr']), ('추천 음용', st['serve'])], st['price'], '700ml 1병')),
        ('muon', 'Detail_SlowSupper.dc.html', 1, 3, band('muon', 'SLOW SUPPER · %s' % P('supper')[0], 'STONEWARE · 4 PIECES'),
         buybox('muon', 'SLOW SUPPER — 4 PIECE SET', P('supper')[0], P('supper')[1],
                [(n, '%s · %s' % (d, p)) for n, d, p in sup['items']] + [('관리', sup['care'])], sup['set_price'].replace('4P 세트 ', ''), '4P 세트')),
        ('ranok', 'Detail_Ranok.dc.html', 1, 3, band('ranok', 'HORIZON · TIDE · SALT', '체크인 %s · 체크아웃 %s' % (R['checkin'], R['checkout'])),
         buybox('ranok', 'Horizon Room', P('ranok')[0], P('ranok')[1],
                [('정원', hz['cap']), ('구성', hz['size']), ('특징', hz['feat']), ('체크인 · 체크아웃', '%s · %s' % (R['checkin'], R['checkout'])), ('부대시설', R['pool'])],
                hz['price'].replace('1박 ', '').replace('부터', ''), '1박 · 비수기 주중 기준')),
    ]
    for brand, fn, at_band, at_buy, b_html, buy_html in jobs:
        path = os.path.join(ROOT, 'canvases', brand, fn)
        src = open(path, encoding='utf-8').read()
        if 'data-promo' in src:
            continue
        src = insert(src, at_buy, buy_html)   # later index first so the earlier insert does not shift it
        src = with_fonts(insert(src, at_band, b_html))
        open(path, 'w', encoding='utf-8').write(src)


# ───────── landing ─────────

def announce(brand, line):
    t = THEME[brand]
    en, ko = UMBRELLA[brand]
    return ('<div data-promo="bar" style="background:%s;color:%s;padding:12px 24px;display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:wrap;text-align:center">'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:15px;letter-spacing:.1em">%s</span>'
            '<span style="%s;font-weight:700;font-size:14px">%s · %s</span></div>' % (t['acc'], t['acc_fg'], en, KS, ko, line))


def tile(brand, photo_name, name, sub, label, theme, name_font=None, spec='', price=''):
    en, ko = label
    return ('<div style="background:%s;border:1px solid %s;padding:20px;display:flex;flex-direction:column;align-items:center;text-align:center">'
            '<div style="position:relative;width:240px;height:280px">%s</div>'
            '<div style="margin-top:16px;%s;font-size:26px;line-height:1.1">%s</div>'
            '<div style="margin-top:4px;font-size:13px;letter-spacing:.12em;color:%s">%s</div>'
            '<div style="margin-top:12px">%s</div>'
            '<div style="margin-top:12px;font-size:15px;color:%s">%s</div>'
            '<div style="margin-top:4px;font-family:\'Archivo Black\',sans-serif;font-size:20px;color:%s">%s</div></div>'
            % (theme['tile'], theme['line'], fit(brand, photo_name, 0, 0, 240, 280), name_font or theme['serif'], name, theme['sub'], sub,
               chip('%s · <span style="%s;font-weight:700;letter-spacing:0">%s</span>' % (en, KS, ko), theme['acc'], theme['acc_fg'], 13),
               theme['sub'], spec, theme['fg'], price))


def event(brand, kicker, title, sub, note, tiles_html):
    t = THEME[brand]
    return ('<section data-promo="event" style="background:%s;color:%s;padding:96px 24px">'
            '<div style="max-width:1200px;margin:0 auto">'
            '<div style="text-align:center"><div style="font-size:13px;letter-spacing:.32em;color:%s">%s</div>'
            '<div style="margin-top:14px;%s;font-size:clamp(48px,7vw,96px);line-height:1">%s</div>'
            '<div style="margin-top:12px;%s;font-weight:700;font-size:20px;color:%s">%s</div>'
            '<div style="margin-top:8px;font-size:15px;color:%s">%s</div></div>'
            '<div style="margin-top:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,340px),1fr));gap:20px">%s</div></div></section>'
            % (t['bg'], t['fg'], t['sub'], kicker, t['head'], title, KS, t['acc'], sub, t['sub'], note, tiles_html))


def landing_pages():
    L, M, R = pb.LIQUOR, pb.MUON_F, pb.RANOK_F
    tn = dict(THEME['nocturne'], tile='#141215')
    tm = dict(THEME['muon'], tile='#EFEBE4')
    tr = dict(THEME['ranok'], tile='#0F161A')
    n_tiles = ''.join(tile('nocturne', pb.cinematic.photo_name(b['key'], 'pack'), b['name'] if b['key'] != 'feliz' else 'Feliz Noche',
                           b['type_ko'], P(b['key']), tn, b['font'].replace(' 0.24em', ' .12em'),
                           '%s · %s' % (L[b['key']]['abv'], L[b['key']]['vol']), L[b['key']]['price']) for b in SIDE_A + SIDE_B)
    m_spec = {'still': M['still']['spec'], 'supper': 'STONEWARE · 4 PIECES', 'glowlamp': M['glowlamp']['spec']}
    m_tiles = ''.join(tile('muon', ph, n, k, P(key), tm, spec=m_spec[key], price=pc.MUON_PRICE[key]) for n, k, key, ph in pc.MUON_PROMO)
    r_tiles = ''.join(tile('ranok', ph, rm['name'], rm['cap'], (rm['size'], ''), tr, spec=rm['feat'], price=rm['price'])
                      for rm, ph in zip(R['rooms'], ('r05_horizon_room', 'r06_tide_suite', 'r07_salt_house')))
    r_tiles = r_tiles.replace(' · <span style="%s;font-weight:700;letter-spacing:0"></span>' % KS, '')
    jobs = [('nocturne', 2, '6 MOODS · 여섯 가지 기분 · SIDE A + SIDE B',
             event('nocturne', 'LINE-UP · 라인업', 'SIX MOODS', '여섯 가지 기분 · 여섯 곡', '※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.', n_tiles)),
            ('muon', 3, 'CANDLE · TABLEWARE · LIGHT',
             event('muon', 'COLLECTION · 컬렉션', 'WARM WEEK', '웜 위크 · 세 가지 라인', '※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.', m_tiles)),
            ('ranok', 2, '제주 서귀포 · 오션뷰 독채 3동',
             event('ranok', 'THE VILLAS · 독채', 'PRIVATE POOL VILLA', '프라이빗 풀빌라 · 독채 3동', '체크인 %s · 체크아웃 %s · %s' % (R['checkin'], R['checkout'], R['pool']), r_tiles))]
    for brand, at, line, ev in jobs:
        path = os.path.join(ROOT, 'canvases', brand, 'Landing.dc.html')
        src = open(path, encoding='utf-8').read()
        if 'data-promo' in src:
            continue
        src = insert(src, at, ev)
        src = with_fonts(insert(src, 0, announce(brand, line)))
        open(path, 'w', encoding='utf-8').write(src)


def main():
    detail_pages()
    landing_pages()
    print('promo sections added to 3 detail + 3 landing pages')


if __name__ == '__main__':
    main()
