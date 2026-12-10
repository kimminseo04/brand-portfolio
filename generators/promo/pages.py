"""Promo sections for the detail pages (860) and the responsive landing pages, matching the promo banners.

Runs after the brand generators (it edits their freshly written Detail_*/Landing dc.html):
  detail  — a campaign band at the top and a price / benefit box after the hero
  landing — a campaign announcement bar on top and an EVENT section after the hero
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

def band(brand, label, width=860):
    t = THEME[brand]
    en, ko = UMBRELLA[brand]
    return ('<div data-promo="band" style="position:relative;background:%s;color:%s;padding:18px 56px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:18px;letter-spacing:.08em">%s <span style="%s;font-weight:700;font-size:15px;letter-spacing:0">· %s</span></span>'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:16px;letter-spacing:.06em">%s · [00]%% OFF</span>'
            '<span style="%s;font-size:14px;letter-spacing:.1em;font-weight:700">%s</span></div>'
            % (t['acc'], t['acc_fg'], en, KS, ko, label, KS, PERIOD))


def buybox(brand, name, en, ko, rows):
    t = THEME[brand]
    info = ''.join('<div style="display:flex;justify-content:space-between;border-top:1px solid %s;padding:12px 0;font-size:16px">'
                   '<span style="color:%s">%s</span><span>%s</span></div>' % (t['line'], t['sub'], k, v) for k, v in rows)
    return ('<div data-promo="buy" style="padding:24px 56px 64px"><div style="border:1px solid %s;padding:36px 40px;display:flex;gap:40px;flex-wrap:wrap;align-items:stretch">'
            '<div style="flex:1 1 300px;min-width:0">'
            '<div style="font-size:13px;letter-spacing:.28em;color:%s">PRICE &amp; BENEFIT · 가격과 혜택</div>'
            '<div style="margin-top:10px;%s;font-size:40px;line-height:1.1">%s</div>'
            '<div style="margin-top:12px">%s</div>'
            '<div style="margin-top:18px">%s<div style="border-top:1px solid %s"></div></div></div>'
            '<div style="flex:0 0 220px;background:%s;color:%s;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:28px 20px">'
            '<div style="font-size:14px;text-decoration:line-through;opacity:.75">정가 [YOUR PRICE]</div>'
            '<div style="margin-top:6px;font-family:Anton,sans-serif;font-size:76px;line-height:1">[00]%%</div>'
            '<div style="font-family:\'Archivo Black\',sans-serif;font-size:18px">OFF</div>'
            '<div style="margin-top:12px;font-family:\'Archivo Black\',sans-serif;font-size:22px">[YOUR PRICE]</div>'
            '<div style="%s;font-size:13px;font-weight:700;margin-top:2px">할인가</div>'
            '<div style="margin-top:18px;border:1.5px solid %s;padding:10px 22px;%s;font-size:16px;font-weight:700">%s</div></div></div></div>'
            % (t['line'], t['sub'], t['serif'], name, chip('%s · <span style="%s;font-weight:700;letter-spacing:0">%s</span>' % (en, KS, ko), t['acc'], t['acc_fg'], 14),
               info, t['line'], t['acc'], t['acc_fg'], KS, t['acc_fg'], KS, t['cta']))


def detail_pages():
    s_en, s_ko = P('stac')
    jobs = [
        ('nocturne', 'Detail_Stacvore.dc.html', 0, 2, band('nocturne', 'STACVORE · %s' % s_en),
         buybox('nocturne', 'STACVORE', s_en, s_ko, [('행사 기간', PERIOD), ('용량 · 도수', '[000]ml · [00]%'), ('혜택', '한정 출시가 · 조기 품절 시 종료')])),
        ('muon', 'Detail_SlowSupper.dc.html', 1, 3, band('muon', 'SLOW SUPPER · %s' % P('supper')[0]),
         buybox('muon', 'SLOW SUPPER — 4 PIECE SET', P('supper')[0], P('supper')[1],
                [('세트 구성', '디너 플레이트 · 디저트 플레이트 · 딥 볼 · 머그'), ('행사 기간', PERIOD), ('배송', '[00]일 이내 출고')])),
        ('ranok', 'Detail_Ranok.dc.html', 1, 3, band('ranok', 'HORIZON ROOM · %s' % P('ranok')[0]),
         buybox('ranok', 'Horizon Room', P('ranok')[0], P('ranok')[1],
                [('예약 기간', '%s 예약 시' % PERIOD), ('기준', '1박 · 2인'), ('대상 객실', 'Horizon · Tide · Salt 전 객실')])),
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

def announce(brand):
    t = THEME[brand]
    en, ko = UMBRELLA[brand]
    return ('<div data-promo="bar" style="background:%s;color:%s;padding:12px 24px;display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:wrap;text-align:center">'
            '<span style="font-family:\'Archivo Black\',sans-serif;font-size:15px;letter-spacing:.1em">%s</span>'
            '<span style="%s;font-weight:700;font-size:14px">%s · UP TO [00]%% · %s</span></div>' % (t['acc'], t['acc_fg'], en, KS, ko, PERIOD))


def tile(brand, photo_name, name, sub, label, theme, name_font=None):
    en, ko = label
    return ('<div style="background:%s;border:1px solid %s;padding:20px;display:flex;flex-direction:column;align-items:center;text-align:center">'
            '<div style="position:relative;width:240px;height:280px">%s</div>'
            '<div style="margin-top:16px;%s;font-size:26px;line-height:1.1">%s</div>'
            '<div style="margin-top:4px;font-size:13px;letter-spacing:.12em;color:%s">%s</div>'
            '<div style="margin-top:12px">%s</div>'
            '<div style="margin-top:12px;display:flex;gap:14px;align-items:baseline;justify-content:center">'
            '<span style="font-family:Anton,sans-serif;font-size:32px;white-space:nowrap;color:%s">[00]%% OFF</span><span style="font-size:15px;color:%s">[YOUR PRICE]</span></div></div>'
            % (theme['tile'], theme['line'], fit(brand, photo_name, 0, 0, 240, 280), name_font or theme['serif'], name, theme['sub'], sub,
               chip('%s · <span style="%s;font-weight:700;letter-spacing:0">%s</span>' % (en, KS, ko), theme['acc'], theme['acc_fg'], 13),
               theme['fg'], theme['sub']))


def event(brand, tiles_html, title_ko, note):
    t = THEME[brand]
    en, ko = UMBRELLA[brand]
    return ('<section data-promo="event" style="background:%s;color:%s;padding:96px 24px">'
            '<div style="max-width:1200px;margin:0 auto">'
            '<div style="text-align:center"><div style="font-size:13px;letter-spacing:.32em;color:%s">EVENT · 이번 주 혜택</div>'
            '<div style="margin-top:14px;%s;font-size:clamp(48px,7vw,96px);line-height:1">%s</div>'
            '<div style="margin-top:12px;%s;font-weight:700;font-size:20px;color:%s">%s · %s</div>'
            '<div style="margin-top:8px;font-size:15px;color:%s">%s</div></div>'
            '<div style="margin-top:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,340px),1fr));gap:20px">%s</div></div></section>'
            % (t['bg'], t['fg'], t['sub'], t['head'], en, KS, t['acc'] if brand != 'muon' else t['acc'], ko + ' · ' + title_ko, PERIOD, t['sub'], note, tiles_html))


def landing_pages():
    tn = dict(THEME['nocturne'], tile='#141215')
    tm = dict(THEME['muon'], tile='#EFEBE4')
    tr = dict(THEME['ranok'], tile='#0F161A')
    n_tiles = ''.join(tile('nocturne', pb.cinematic.photo_name(b['key'], 'pack'), b['name'] if b['key'] != 'feliz' else 'Feliz Noche',
                           b['type_ko'], P(b['key']), tn, b['font'].replace(' 0.24em', ' .12em')) for b in SIDE_A + SIDE_B)
    m_tiles = ''.join(tile('muon', ph, n, k, P(key), tm) for n, k, key, ph in pc.MUON_PROMO)
    r_tiles = ''.join(tile('ranok', ph, n, p + ' · 1박', P('ranok'), tr)
                      for n, p, ph in [('Horizon Room', '2인', 'r05_horizon_room'), ('Tide Suite', '2–3인', 'r06_tide_suite'), ('Salt House', '4인 독채', 'r07_salt_house')])
    jobs = [('nocturne', 2, event('nocturne', n_tiles, '6종 전부', '쿠폰은 기간 내 1회 · ※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.')),
            ('muon', 3, event('muon', m_tiles, '세 가지 라인', '※ 포트폴리오용 가상 브랜드입니다. [ ] 표시는 실제 정보가 들어갈 자리입니다.')),
            ('ranok', 2, event('ranok', r_tiles, '전 객실', '예약 기간 내 결제 시 · [ ] 표시는 실제 정보가 들어갈 자리입니다.'))]
    for brand, at, ev in jobs:
        path = os.path.join(ROOT, 'canvases', brand, 'Landing.dc.html')
        src = open(path, encoding='utf-8').read()
        if 'data-promo' in src:
            continue
        src = insert(src, at, ev)
        src = with_fonts(insert(src, 0, announce(brand)))
        open(path, 'w', encoding='utf-8').write(src)


def main():
    detail_pages()
    landing_pages()
    print('promo sections added to 3 detail + 3 landing pages')


if __name__ == '__main__':
    main()
