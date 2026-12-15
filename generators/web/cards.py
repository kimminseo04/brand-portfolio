"""Responsive card news, one page per topic (주류 NOCTURNE 4 · 홈리빙 MUON 3 · 숙소 RANOK 3).

Each card is drawn with container-query units, so the same card reflows to Instagram feed 4:5, square 1:1,
story 9:16 and web 16:9. web/cards/<brand>.html shows the set as a swipe carousel with a ratio switch;
?card=<id>&r=<ratio> renders one card full-window (tools/export_web.js uses it to write PNGs).
Copy is the confirmed copy of the 1080×1350 cards (generators/promo/cards.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import doc, img, img_file, NOTICE_LIQ, NOTICE_MUON
from facts import LIQUOR, MUON as MF, RANOK as RF

RATIOS = [('45', '피드 4:5', 4, 5), ('11', '정사각 1:1', 1, 1), ('916', '스토리 9:16', 9, 16), ('169', '웹 16:9', 16, 9)]

CARD_CSS = """
.card{position:relative;aspect-ratio:var(--aw)/var(--ah);container:card/size;overflow:hidden;background:var(--cb);color:var(--cf)}
.card>*{--u:min(1cqw,.8cqh)}
.c{position:absolute;inset:0;display:flex;flex-direction:column;padding:calc(var(--u)*5.6) calc(var(--u)*5.6) calc(var(--u)*3.4);gap:calc(var(--u)*2.4);font-size:calc(var(--u)*1.9);line-height:1.45}
.c *{margin:0}
.top{display:flex;justify-content:space-between;gap:1em;font-size:calc(var(--u)*1.25);letter-spacing:.18em;text-transform:uppercase;opacity:.75;flex:none}
.foot{display:flex;justify-content:space-between;align-items:center;gap:1em;font-size:calc(var(--u)*1.45);border-top:1px solid color-mix(in srgb,currentColor 25%,transparent);padding-top:calc(var(--u)*1.6);flex:none}
.note{font-size:calc(var(--u)*1.05);opacity:.6;text-align:center;flex:none;line-height:1.35}
.grow{flex:1 1 0;min-height:0}
.ph{position:relative;overflow:hidden}
.ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.bgph{position:absolute;inset:0}
.bgph img{width:100%;height:100%;object-fit:cover}
.split{display:flex;flex-direction:column;gap:calc(var(--u)*2.4)}
.rows{display:flex;flex-direction:column;gap:calc(var(--u)*1.6)}
@container card (aspect-ratio > 1.2){
 .split{flex-direction:row;align-items:stretch}
 .split>*{flex:1 1 0}
 .rows.h{flex-direction:row}
 .rows.h>*{flex:1 1 0}
 .land-hide{display:none!important}
}
@container card (aspect-ratio < .7){
 .c{gap:calc(var(--u)*3.2)}
 .tall-big{font-size:1.15em}
}
"""

PAGE_CSS = """
body{background:var(--pg);color:var(--pi);font:16px/1.55 'Noto Sans KR',system-ui,sans-serif}
header.h{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--pg);border-bottom:1px solid var(--pl)}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:env(safe-area-inset-top,0px);background:var(--pg);z-index:6}
.hb{display:flex;flex-wrap:wrap;gap:10px 20px;align-items:center;justify-content:space-between;padding-block:12px}
.hb h1{font-size:20px;margin:0;font-weight:700;letter-spacing:-.01em}
.hb h1 small{font-weight:400;opacity:.7;margin-left:8px;font-size:15px}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg button,.seg a{font:inherit;font-size:14px;padding:8px 12px;border:1px solid var(--pl);background:none;color:var(--pi);border-radius:999px;cursor:pointer;text-decoration:none;white-space:nowrap}
.seg [aria-pressed=true],.seg [aria-current=page]{background:var(--pi);color:var(--pg);border-color:var(--pi)}
.intro{padding-block:22px 6px;max-width:72ch;opacity:.85}
.rail{display:flex;gap:0;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;padding-block:18px 26px;scrollbar-width:none}
.rail::-webkit-scrollbar{display:none}
.slide{flex:0 0 100%;margin:0;scroll-snap-align:center;scroll-snap-stop:always;display:flex;flex-direction:column;align-items:center}
.slide>.card,.slide figcaption{width:min(100%,calc(72svh*var(--aw)/var(--ah)),760px)}
.slide figcaption{font-size:14px;padding-top:8px;opacity:.75;display:flex;justify-content:space-between;gap:10px}
.nav{display:flex;gap:8px;align-items:center;padding-bottom:30px}
.nav button{font:inherit;font-size:15px;min-width:44px;min-height:44px;padding:0 16px;border:1px solid var(--pl);background:none;color:var(--pi);cursor:pointer;border-radius:2px}
.nav span{font-size:14px;opacity:.75;margin-left:6px}
.help{font-size:14px;opacity:.7;padding-bottom:40px;max-width:72ch}
body.solo{background:var(--cb)}
body.solo .card{width:100vw;height:100vh;aspect-ratio:auto}
"""

FONTS = ('family=Noto+Sans+KR:wght@400;500;700;900&family=Noto+Serif+KR:wght@300;400;600&family=Anton&family=Bebas+Neue'
         '&family=Abril+Fatface&family=Archivo+Black&family=Cinzel:wght@400;600&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400'
         '&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Marcellus')

# ---------------------------------------------------------------- NOCTURNE (주류)
NB, NI, NG = '#0B0B0C', '#EDE6DA', '#B08D57'
NPROD = {
    'gin': ('A1 · 레드 크래프트 진', 'RED NOEL GIN', "font-family:Anton,sans-serif;color:#FF1F3D;letter-spacing:.02em", 'NEW RELEASE · 신제품 출시', '#FF1F3D', '#fff',
            'Not every gin plays it safe.', '모든 진이 무난할 필요는 없죠.', 'n_pack_gin'),
    'fizz': ('A2 · 위스키 하이볼 캔', 'MIDNIGHT FIZZ', "font-family:'Bebas Neue',sans-serif;color:#E3C27A;letter-spacing:.03em", 'OPEN AT MIDNIGHT · 자정에 따는 캔', '#E3C27A', '#1a1206',
             'Crack it open. The night just started.', '캔을 따세요. 밤은 이제 시작이에요.', 'n_pack_fizz'),
    'feliz': ('A3 · 히비스커스 데킬라', 'Feliz Noche', "font-family:'Abril Fatface',serif;color:#FF3E8A;font-style:italic", 'PARTY WEEK · 파티 위크', '#E1062C', '#fff',
              "Made for nights that don't end early.", '일찍 끝나지 않는 밤을 위해.', 'n_pack_feliz'),
    'snow': ('B1 · 스파클링 막걸리', 'SNOW RIOT', "font-family:'Noto Serif KR',serif;font-weight:300;color:#fff;letter-spacing:.18em", 'LIMITED EDITION · 한정판', '#C8102E', '#fff',
             'Pure white. Then, a whisper.', '완전한 하양. 그리고, 속삭임.', 'n_pack_snow'),
    'glow': ('B2 · 뱅쇼', 'GLOW WINE', "font-family:'Archivo Black',sans-serif;color:#E8743B", 'HOT WINE NIGHTS · 따뜻한 와인의 밤', '#E8743B', '#2a0a10',
             'Hot wine for cold cities.', '차가운 도시를 위한 따뜻한 와인.', 'n_pack_glow'),
    'stac': ('B3 · 피티드 싱글몰트', 'STACVORE', "font-family:Cinzel,serif;color:#C9A46A;letter-spacing:.08em", 'LIMITED RELEASE · 한정 출시', '#8C4A1C', '#fff',
             'Pick a night. Any night. Warm, slow, and deeply smoky.', '아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게.', 'n_pack_stac'),
}
NCSS = """
.nb{--cb:%s;--cf:%s}
.nb .bgph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,12,.72) 0%%,rgba(11,11,12,.1) 38%%,rgba(11,11,12,.15) 60%%,rgba(11,11,12,.92) 100%%)}
@container card (aspect-ratio > 1.2){.nb .bgph::after{background:linear-gradient(90deg,rgba(11,11,12,.95) 0%%,rgba(11,11,12,.6) 45%%,rgba(11,11,12,0) 75%%)}.nb .bgph img{object-position:70%% 50%%}}
.nb .c{z-index:1}
.chipn{display:inline-block;background:#FF1F3D;color:#fff;font-family:'Archivo Black',sans-serif;font-size:calc(var(--u)*1.35);padding:.35em .7em;letter-spacing:.04em}
.big{font-family:Anton,sans-serif;font-size:calc(var(--u)*13);line-height:.92;letter-spacing:.005em;text-transform:uppercase}
.big .gd{color:%s}
.stk{position:absolute;right:calc(var(--u)*6);top:38%%;width:calc(var(--u)*15);aspect-ratio:1;border-radius:50%%;background:#FF1F3D;color:#fff;display:grid;place-content:center;text-align:center;font-family:'Archivo Black',sans-serif;font-size:calc(var(--u)*1.6);line-height:1.2;transform:rotate(-12deg);z-index:2;border:calc(var(--u)*.35) solid #fff}
.stk small{display:block;font-family:'Noto Sans KR',sans-serif;font-weight:700;font-size:.75em}
@container card (aspect-ratio > 1.2){.stk{right:auto;left:48%%;top:auto;bottom:24%%}}
.cap h2{font-family:'Noto Serif KR',serif;font-weight:400;font-size:calc(var(--u)*4)}
.side{font-family:'Playfair Display',serif;font-style:italic;color:%s;font-size:calc(var(--u)*2.2)}
.side small{font-family:'Noto Sans KR';font-style:normal;color:%s;opacity:.7;font-size:.6em;margin-left:.6em}
.nt{font-family:'Noto Serif KR',serif;font-size:calc(var(--u)*4.4);font-weight:400;line-height:1.25}
.prow{display:flex;background:#151517;border:1px solid #26262a;min-height:0}
.prow .pk{flex:0 0 26%%;background:#fff}
.prow .pk img{object-fit:contain;padding:4%%}
.prow .tx{flex:1 1 0;padding:calc(var(--u)*1.6) calc(var(--u)*2);display:flex;flex-direction:column;justify-content:center;gap:calc(var(--u)*.6)}
.prow .tr{font-size:calc(var(--u)*1.1);letter-spacing:.12em;opacity:.6}
.prow .nm{font-size:calc(var(--u)*3.4);line-height:1}
.prow .tg{align-self:flex-start;font-family:'Archivo Black',sans-serif;font-size:calc(var(--u)*1.05);padding:.3em .6em}
.prow .en{font-family:'Playfair Display',serif;font-style:italic;font-size:calc(var(--u)*1.6);line-height:1.3}
.prow .ko{font-size:calc(var(--u)*1.3);opacity:.7}
.prow .pr{font-weight:700;font-size:calc(var(--u)*1.6)}
.prow .cp{flex:0 0 21%%;display:grid;place-content:center;text-align:center;font-family:Anton,sans-serif;line-height:1;-webkit-mask:radial-gradient(circle at 0 50%%,transparent calc(var(--u)*1.2),#000 calc(var(--u)*1.25))}
.prow .cp b{font-size:calc(var(--u)*5.6);font-weight:400}
.prow .cp span{font-size:calc(var(--u)*1.6);letter-spacing:.04em}
.prow .cp small{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.05);font-weight:700;margin-top:.4em}
@container card (aspect-ratio > 1.2){
 .prow{flex-direction:column}
 .prow .pk{flex:1.3 1 0;min-height:0;position:relative}
 .prow .tx{flex:1 1 auto;justify-content:flex-start}
 .prow .cp{flex:0 0 auto;padding:calc(var(--u)*1.2);-webkit-mask:none;grid-auto-flow:column;gap:.6em;align-items:baseline}
 .prow .cp b{font-size:calc(var(--u)*3.6)}
 .prow .en{font-size:calc(var(--u)*1.4)}
}
.sixm{font-family:Anton,sans-serif;font-size:calc(var(--u)*10);line-height:.95;text-align:center;letter-spacing:.01em}
.sixs{color:#FF1F3D;font-weight:900;text-align:center;font-size:calc(var(--u)*2)}
.tl{background:%s;color:%s;padding:calc(var(--u)*2) calc(var(--u)*2.6)}
.tl h4{font-size:calc(var(--u)*1.2);letter-spacing:.16em;margin-bottom:.6em}
.tl ul{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:0 calc(var(--u)*3)}
.tl li{display:flex;justify-content:space-between;gap:1em;border-top:1px solid rgba(0,0,0,.15);padding:.45em 0;font-size:calc(var(--u)*1.45);font-weight:700}
.tl li span{font-weight:400;white-space:nowrap}
.slog{text-align:center;font-size:calc(var(--u)*1.7)}
""" % (NB, NI, NG, NG, NI, NI, NB)


def n_prow(k):
    tr, nm, st, tag, tb, tf, en, ko, pk = NPROD[k]
    f = LIQUOR[k]
    return ('<div class="prow grow"><div class="pk ph">%s</div><div class="tx"><span class="tr">%s · %s ABV</span>'
            '<span class="nm" style="%s">%s</span><span class="tg" style="background:%s;color:%s">%s</span>'
            '<span class="en">%s</span><span class="ko">%s</span><span class="pr">%s</span></div>'
            '<div class="cp" style="background:%s;color:%s"><b>%s</b><span>%s</span><small>도수 · 용량</small></div></div>') % (
        img('nocturne', pk, nm + ' 제품 사진', sizes='300px'), tr, f['abv'], st, nm, tb, tf, tag, en, ko, f['price'],
        tb, tf, f['abv'], f['vol'].upper(), )


def n_cards():
    top = lambda n: '<div class="top"><span>NOCTURNE &amp; CO.</span><span class="land-hide">POUR THE MOOD · 기분을 따르세요</span><span>%02d / 04</span></div>' % n
    note = '<p class="note">%s</p>' % NOTICE_LIQ
    c1 = ('<div class="bgph">%s</div><div class="c">%s'
          '<div><span class="chipn">SIX MOODS · 여섯 가지 기분</span></div>'
          '<p class="big">Pour<br><span class="gd">the mood.</span></p><p style="font-size:calc(var(--u)*2)">기분을 따르세요.</p>'
          '<div class="grow"></div>'
          '<div class="cap"><h2>6가지 기분, 6곡의 노래</h2><p>오늘 기분엔 어떤 한 잔이 어울릴까요?</p></div>'
          '<div class="foot"><span>NOCTURNE &amp; CO. · EST. 2026</span><span>옆으로 넘겨서 확인하기 →</span></div>%s</div>'
          '<div class="stk">SIDE A<br>+<br>SIDE B<small>여섯 가지 기분</small></div>') % (
        img('nocturne', 'n09_stac_glass', '얼음 위로 위스키가 담긴 잔', eager=True), top(1), note)
    side = lambda n, en, ko, title, keys, nxt: (
        '<div class="c">%s<div><p class="side">%s<small>%s</small></p><p class="nt">%s</p></div>'
        '<div class="rows h grow">%s</div><div class="foot"><span>%s</span><span>%s</span></div>%s</div>') % (
        top(n), en, ko, title, ''.join(n_prow(k) for k in keys), 'SIDE %s · %s' % (en[5], ko), nxt, note)
    c2 = side(2, 'Side A — bold moods', '대담한 기분', '짜릿하고 대담한 기분엔', ['gin', 'fizz', 'feliz'], '다음 장: 고요하고 따뜻한 기분 →')
    c3 = side(3, 'Side B — quiet moods', '고요한 기분', '고요하고 따뜻한 기분엔', ['snow', 'glow', 'stac'], '다음 장: 마무리 →')
    tl = ''.join('<li>%s<span>%s · %s</span></li>' % (NPROD[k][1].upper(), LIQUOR[k]['abv'], LIQUOR[k]['vol'])
                 for k in ['gin', 'fizz', 'feliz', 'snow', 'glow', 'stac'])
    c4 = ('<div class="c">%s<p class="slog" style="font-family:\'Playfair Display\',serif;font-style:italic;font-size:calc(var(--u)*2.4)">Every mood has its own song.<br>'
          '<span style="font-family:\'Noto Sans KR\';font-style:normal;font-size:.7em;opacity:.8">모든 기분에는 저마다의 노래가 있어요.</span></p>'
          '<p class="sixm">SIX MOODS</p><p class="sixs">여섯 가지 기분 · 6 SONGS · 여섯 곡</p>'
          '<div class="split grow"><div class="ph grow" style="min-height:calc(var(--u)*18)">%s</div>'
          '<div class="tl" style="align-self:center;width:100%%"><h4>TRACK LIST · 도수 · 용량</h4><ul>%s</ul></div></div>'
          '<p class="slog">Pour the mood. Play the moment. — 기분을 따르고, 순간을 연주하세요.</p>%s</div>') % (
        top(4), img('nocturne', 'n01_lineup', '여섯 병이 나란히 선 라인업 사진', sizes='(min-width:800px) 760px, 86vw'), tl, note)
    return [('n1', '표지', c1), ('n2', 'Side A · 대담한 기분', c2), ('n3', 'Side B · 고요한 기분', c3), ('n4', '마무리 · 트랙 리스트', c4)]


# ---------------------------------------------------------------- MUON (홈리빙)
STONE, INK, COP, DARK, CREAM = '#E7E3DB', '#2A2825', '#8C4F2C', '#1E1B18', '#F1E6D3'
MCSS = """
.mb{--cb:%s;--cf:%s}
.mb.dk{--cb:%s;--cf:%s}
.mb .c{font-family:'Noto Serif KR',serif}
.ww{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:calc(var(--u)*13);line-height:.85;letter-spacing:-.01em}
.ww i{color:%s}
.mk{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:calc(var(--u)*7.4);line-height:.98}
.mk i{color:#C98A5E}
.mh{font-size:calc(var(--u)*3.4);font-weight:400;line-height:1.3}
.en3{font-family:'Cormorant Garamond',serif;font-size:calc(var(--u)*3.6);line-height:1.05}
.en3 i{color:%s}
.badge{position:absolute;right:calc(var(--u)*5.6);top:calc(var(--u)*8);width:calc(var(--u)*15);aspect-ratio:1;border-radius:50%%;background:%s;color:%s;display:grid;place-content:center;text-align:center;font-family:'Noto Serif KR',serif;z-index:2;line-height:1.1}
.badge b{font-size:calc(var(--u)*3.6);font-weight:600}
.badge span{font-family:'Cormorant Garamond',serif;font-size:calc(var(--u)*1.5);letter-spacing:.2em}
.badge small{font-family:'Noto Sans KR';font-size:calc(var(--u)*.95);letter-spacing:.14em}
.mbox{background:%s;color:%s;padding:calc(var(--u)*1.8) calc(var(--u)*2.2);font-size:calc(var(--u)*1.5);line-height:1.5}
.mbox b{display:block;font-family:'Noto Sans KR';font-size:.8em;letter-spacing:.14em;font-weight:500}
.mbox strong{display:block;font-size:1.25em;font-weight:400}
.mbox small{display:block;font-family:'Noto Sans KR';font-size:.75em;letter-spacing:.1em;opacity:.8}
.step{display:flex;gap:calc(var(--u)*2.6);align-items:stretch;border-top:1px solid rgba(42,40,37,.2);padding-top:calc(var(--u)*1.8)}
.step .tx{flex:1 1 0;display:flex;flex-direction:column;gap:calc(var(--u)*.7)}
.step .no{font-family:'Cormorant Garamond',serif;font-style:italic;color:%s;font-size:calc(var(--u)*2)}
.step h3{font-weight:400;font-size:calc(var(--u)*2.8);line-height:1.25}
.step p{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.4);opacity:.75}
.step .pill{align-self:flex-start;font-family:'Noto Sans KR';font-size:calc(var(--u)*1.1);font-weight:700;background:%s;color:#fff;padding:.3em .7em;letter-spacing:.04em}
.step .pr{font-family:'Noto Sans KR';font-weight:700;font-size:calc(var(--u)*1.5)}
.step .ph{flex:0 0 36%%}
@container card (aspect-ratio > 1.2){.step{flex-direction:column-reverse;border-top:0;padding-top:0}.step .ph{flex:1 1 0;min-height:calc(var(--u)*12)}}
.prod{display:flex;flex-direction:column;gap:calc(var(--u)*.7)}
.prod .ph{flex:1 1 0;min-height:calc(var(--u)*10)}
.prod h4{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:calc(var(--u)*2.6);letter-spacing:.02em}
.prod h4 small{font-family:'Noto Serif KR';font-size:.5em;margin-left:.4em;opacity:.75}
.prod .t{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.1);font-weight:700;color:#C98A5E;letter-spacing:.04em}
.prod .pr{font-family:'Noto Sans KR';font-weight:700;font-size:calc(var(--u)*1.8)}
.btn{border:1px solid currentColor;padding:.6em 1.2em;font-family:'Noto Sans KR';white-space:nowrap}
""" % (STONE, INK, DARK, CREAM, COP, COP, COP, '#F3EDE3', '#F3EDE3', INK, COP, COP)


def m_cards():
    note = lambda: '<p class="note" style="font-family:\'Noto Sans KR\'">%s</p>' % NOTICE_MUON
    top = lambda n, extra='': '<div class="top" style="font-family:\'Noto Sans KR\'"><span>MUON — 나를 위한 한 끼</span><span>%02d / 03%s</span></div>' % (n, extra)
    badge = '<div class="badge"><span>MUON</span><b>無溫</b><small>HOME LIVING</small></div>'
    s = MF['supper']
    c1 = ('<div class="c">%s<p style="font-family:\'Noto Sans KR\';font-size:calc(var(--u)*1.4)">혼자 먹는 저녁도, 손님처럼</p>'
          '<div class="split grow"><div style="display:flex;flex-direction:column;gap:calc(var(--u)*2)">'
          '<p class="ww">WARM<br><i>WEEK</i></p><p style="font-size:calc(var(--u)*2.2)">웜 위크</p>'
          '<p class="en3">Every meal<br>is a <i>warm</i><br><i>welcome.</i></p>'
          '<p style="font-size:calc(var(--u)*1.6);opacity:.8">나를 위한 한 끼를<br>5분 만에 근사하게 차리는 법</p></div>'
          '<div class="ph grow" style="min-height:calc(var(--u)*24)">%s'
          '<div class="mbox" style="position:absolute;left:calc(var(--u)*2);bottom:calc(var(--u)*2);max-width:70%%"><b>5 MINUTES · 5분</b>'
          '<strong>그릇 하나, 불빛 하나, 향 하나</strong><small>STILL · SLOW SUPPER · AFTERGLOW</small></div></div></div>%s</div>%s') % (
        top(1, ' →'), img('muon', 'm03_supper_top', '연청 그릇이 겹쳐 놓인 저녁 식탁', eager=True, sizes='(min-width:800px) 600px, 86vw'),
        note(), badge)
    st = [('/01', '그릇은 하나만, 비워서', '접시 하나 위에 여백을 남기면 음식이 더 귀해 보여요.', 'SLOW SUPPER · TABLE FOR ONE 나를 위한 식탁',
           s['set_price'], 'm04_supper_detail', '연청 접시 클로즈업'),
          ('/02', '천장 불은 끄고, 빛은 낮게', '식탁 근처의 작은 불빛 하나가 저녁의 분위기를 바꿉니다.', 'AFTERGLOW · NEW LIGHT 새 조명 출시',
           MF['glowlamp']['price'], 'm05_afterglow_lamp', '리넨 갓 조명이 켜진 저녁'),
          ('/03', '식사 전에 불 하나 붙이기', '향이 있는 고요함이 식사를 하나의 의식으로 만들어요.', 'STILL · WARM WEEK 웜 위크',
           MF['still']['price'], 'm02_still_candle', '구리 용기 캔들')]
    steps = ''.join('<div class="step grow"><div class="tx"><span class="no">%s</span><h3>%s</h3><p>%s</p>'
                    '<span class="pill">%s</span><span class="pr">%s</span></div><div class="ph">%s</div></div>' % (
                        a, b, c, d, e, img('muon', f, g, sizes='300px')) for a, b, c, d, e, f, g in st)
    c2 = ('<div class="c">%s<div><p class="mh">테이블 세팅, 세 가지면 충분해요</p>'
          '<p style="font-family:\'Noto Sans KR\';font-size:calc(var(--u)*1.4);opacity:.75">세팅에 필요한 건 MUON의 세 가지면 충분해요.</p></div>'
          '<div class="rows h grow">%s</div><div class="foot" style="font-family:\'Noto Sans KR\'"><span>MUON · 無溫</span><span>다음 장 →</span></div>%s</div>') % (
        top(2), steps, note())
    pr = [('STILL', '캔들', 'WARM WEEK · 웜 위크', MF['still']['price'], 'm02_still_candle'),
          ('SLOW SUPPER', '테이블웨어', 'TABLE FOR ONE · 나를 위한 식탁', s['set_price'], 'm11_supper_bright'),
          ('AFTERGLOW', '조명', 'NEW LIGHT · 새 조명 출시', MF['glowlamp']['price'], 'm05_afterglow_lamp')]
    prods = ''.join('<div class="prod grow"><div class="ph">%s</div><h4>%s<small>%s</small></h4><span class="t">%s</span><span class="pr">%s</span></div>' % (
        img('muon', f, a + ' ' + b, sizes='260px'), a, b, t, p) for a, b, t, p, f in pr)
    c3 = ('<div class="c">%s<p class="mk">Make room<br>for <i>warmth.</i></p>'
          '<p style="font-size:calc(var(--u)*1.7);opacity:.85">온기가 머물 자리를 만들어요.<br>아무것도 없지만, 따뜻한.</p>'
          '<p style="font-family:\'Noto Sans KR\';font-size:calc(var(--u)*1.15);letter-spacing:.16em;opacity:.7">WARM WEEK · 웜 위크 — THREE LINES</p>'
          '<div class="rows h grow" style="flex-direction:row">%s</div>'
          '<div class="foot" style="font-family:\'Noto Sans KR\'"><span>MAKE ROOM FOR WARMTH</span><span class="btn">컬렉션 보러 가기 →</span></div>%s</div>%s') % (
        top(3), prods, note(), badge.replace('class="badge"', 'class="badge" style="background:#8C4F2C;color:#F3EDE3"'))
    return [('m1', '표지 · 웜 위크', c1), ('m2', '세 가지 세팅', c2), ('m3', '마무리 · 세 가지 라인', c3, 'dk')]


# ---------------------------------------------------------------- RANOK (숙소)
RB, RT, RS, AMB = '#0A0F12', '#ECE8DF', '#9AA5AA', '#E7B070'
RCSS = """
.rb{--cb:%s;--cf:%s}
.rb .c{font-family:'Noto Serif KR',serif}
.rb .top{font-family:Marcellus,serif;letter-spacing:.3em}
.rb .bgph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,15,18,.55) 0%%,rgba(10,15,18,0) 30%%,rgba(10,15,18,.25) 55%%,rgba(10,15,18,.9) 100%%)}
.rb .c{z-index:1}
.rh{font-size:calc(var(--u)*6.4);font-weight:400;line-height:1.25;text-align:center;letter-spacing:.04em}
.rsub{font-family:Marcellus,serif;letter-spacing:.3em;text-align:center;font-size:calc(var(--u)*1.5)}
.rpill{align-self:center;background:%s;color:%s;border-radius:999px;padding:.5em 1.2em;font-size:calc(var(--u)*1.35);text-align:center}
.rpill b{font-family:Marcellus,serif;font-weight:400;margin-right:.5em}
.wl{list-style:none;padding:0;display:flex;flex-direction:column;justify-content:space-between}
.wl li{display:flex;gap:calc(var(--u)*2);border-bottom:1px solid #1E2A30;padding:calc(var(--u)*1.2) 0;align-items:baseline}
.wl li b{font-family:Marcellus,serif;font-weight:400;color:%s;font-size:calc(var(--u)*2)}
.wl li h3{font-weight:400;font-size:calc(var(--u)*2.4)}
.wl li p{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.35);color:%s}
.info{background:%s;color:%s;display:flex;justify-content:space-between;gap:1em;align-items:center;padding:calc(var(--u)*1.6) calc(var(--u)*2.2);font-size:calc(var(--u)*1.4)}
.info b{font-family:Marcellus,serif;font-weight:400;font-size:1.25em;display:block}
.info span{white-space:nowrap;text-align:right;font-weight:600}
.rm{display:flex;gap:calc(var(--u)*2.4);align-items:center}
.rm .ph{flex:0 0 34%%;aspect-ratio:4/3}
.rm h3{font-family:Marcellus,serif;font-weight:400;font-size:calc(var(--u)*3)}
.rm h3 em{font-style:normal;font-family:'Noto Sans KR';font-size:calc(var(--u)*1.05);font-weight:700;background:%s;color:%s;border-radius:999px;padding:.25em .7em;margin-left:.6em;vertical-align:middle}
.rm p{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.4);color:%s}
.rm a{font-family:'Noto Sans KR';font-size:calc(var(--u)*1.3);text-decoration:none}
@container card (aspect-ratio > 1.2){.rm{flex-direction:column;align-items:stretch}.rm .ph{flex:none}.wl li{padding:calc(var(--u)*.8) 0}}
.rbtn{border:1px solid %s;padding:.6em 1.3em;white-space:nowrap}
""" % (RB, RT, AMB, RB, AMB, RS, AMB, RB, AMB, RB, RS, RT)


def r_cards():
    note = '<p class="note" style="font-family:\'Noto Sans KR\'">※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.</p>'
    top = lambda n: '<div class="top"><span>RANOK 라녹</span><span>%02d / 03</span></div>' % n
    c1 = ('<div class="bgph">%s</div><div class="c">%s<div class="grow"></div>'
          '<p class="rh" style="font-size:calc(var(--u)*3.4)">바다 앞 숙소에서</p><p class="rh tall-big">아무것도<br>안 하는 법</p>'
          '<p class="rsub">FIVE WAYS · 다섯 가지</p>'
          '<p class="rpill"><b>PRIVATE POOL VILLA</b>프라이빗 풀빌라 · 온수풀 · 자쿠지</p>'
          '<p style="text-align:center;font-family:\'Noto Sans KR\';font-size:calc(var(--u)*1.35);color:#C9D0D3">제주 서귀포 · 오션뷰 독채 · 옆으로 넘겨보세요 →</p>%s</div>') % (
        img('ranok', 'r10_private_pool', '바다와 맞닿은 프라이빗 온수풀', eager=True), top(1), note)
    ways = [('01', '알람을 끄고, 파도에 눈뜨기', '커튼 사이로 들어오는 첫 빛이 알람입니다.'),
            ('02', '커피는 천천히 내리기', '김이 피어오르는 걸 끝까지 바라봅니다.'),
            ('03', '자쿠지에서 수평선 보기', '따뜻한 물에 몸을 담그면 하루의 속도가 느려집니다.'),
            ('04', '수평선만 보며 멍하니', '할 일 목록은 객실 밖에 두고 들어옵니다.'),
            ('05', '블루아워에 불 켜지 않기', '해 진 뒤 푸른 시간을 그대로 두세요.')]
    wl = ''.join('<li><b>%s</b><div><h3>%s</h3><p>%s</p></div></li>' % w for w in ways)
    c2 = ('<div class="c">%s<div class="split grow"><div class="ph grow" style="min-height:calc(var(--u)*16)">%s</div>'
          '<ul class="wl grow">%s</ul></div>'
          '<div class="info"><div><b>PRIVATE POOL VILLA · 프라이빗 풀빌라</b>%s</div><span>체크인 %s<br>체크아웃 %s</span></div>'
          '<p style="text-align:center;font-family:\'Noto Sans KR\';font-size:calc(var(--u)*1.35);color:%s">다음 장 →</p>%s</div>') % (
        top(2), img('ranok', 'r11_jacuzzi', '바다를 마주한 노천 자쿠지', sizes='(min-width:800px) 600px, 86vw'), wl,
        RF['pool'], RF['checkin'], RF['checkout'], RS, note)
    tags = {'Horizon Room': 'JACUZZI · 자쿠지', 'Tide Suite': 'POOL · 온수 풀', 'Salt House': 'POOL+BBQ · 풀 · 바비큐'}
    pics = {'Horizon Room': 'r22_villa_horizon', 'Tide Suite': 'r23_villa_tide', 'Salt House': 'r24_villa_salt'}
    rms = ''.join('<div class="rm grow"><div class="ph">%s</div><div><h3>%s<em>%s</em></h3><p>%s · %s</p><a>자세히 보기 →</a></div></div>' % (
        img('ranok', pics[r['name']], r['name'] + ' 객실', sizes='300px'), r['name'], tags[r['name']], r['cap'], r['price'])
        for r in RF['rooms'])
    c3 = ('<div class="c">%s<p class="rh" style="font-family:Marcellus,serif;font-size:calc(var(--u)*5)">Let your days<br>flow with the sea.</p>'
          '<p style="text-align:center;font-size:calc(var(--u)*1.6);color:%s">당신의 하루가 바다와 함께 흐르도록.</p>'
          '<p class="rpill"><b>PRIVATE POOL VILLA</b>프라이빗 풀빌라 · 오션뷰 독채 3동</p>'
          '<div class="rows h grow">%s</div>'
          '<div class="foot" style="font-family:\'Noto Sans KR\'"><span>RANOK · 아침이라는 뜻</span><span class="rbtn">예약하기 →</span></div>%s</div>') % (
        top(3), RS, rms, note)
    return [('r1', '표지 · 아무것도 안 하는 법', c1), ('r2', '다섯 가지 방법', c2), ('r3', '마무리 · 객실 3동', c3)]


TOPICS = [
    ('nocturne', '주류 카드뉴스', 'NOCTURNE & CO.', 'nb', NCSS, n_cards, '#0B0B0C', '#EDE6DA', '#2A2A2E', 'dark',
     '여섯 가지 술을 기분의 A면·B면으로 소개하는 4장 세트예요.'),
    ('muon', '홈리빙 카드뉴스', 'MUON 無溫', 'mb', MCSS, m_cards, '#E7E3DB', '#2A2825', '#C9C3B8', 'light',
     '혼자 먹는 저녁을 손님처럼 차리는 세 가지 방법, 3장 세트예요.'),
    ('ranok', '숙소 카드뉴스', 'RANOK 라녹', 'rb', RCSS, r_cards, '#0A0F12', '#ECE8DF', '#24323A', 'dark',
     '바다 앞 풀빌라에서 아무것도 안 하는 다섯 가지 방법, 3장 세트예요.'),
]

JS = """
const RAT = %s;
const q = new URLSearchParams(location.search);
const root = document.documentElement;
const set = r => { const v = RAT.find(x => x[0] === r) || RAT[0]; root.style.setProperty('--aw', v[2]); root.style.setProperty('--ah', v[3]);
  document.querySelectorAll('[data-r]').forEach(b => b.setAttribute('aria-pressed', b.dataset.r === v[0])); };
const solo = q.get('card');
if (solo) {
  document.body.classList.add('solo');
  document.querySelectorAll('.slide').forEach(s => { if (s.dataset.id !== solo) s.remove(); });
  const c = document.querySelector('.card'); document.body.replaceChildren(c);
  set(q.get('r') || '45');
} else {
  let cur = '45';
  try { cur = localStorage.getItem('cardRatio') || '45'; } catch (e) {}
  set(cur);
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-r]'); if (!b) return;
    set(b.dataset.r); try { localStorage.setItem('cardRatio', b.dataset.r); } catch (e) {}
  });
  const rail = document.querySelector('.rail'), slides = [...document.querySelectorAll('.slide')], pos = document.getElementById('pos');
  let i = 0;
  const go = n => { i = Math.max(0, Math.min(slides.length - 1, n)); slides[i].scrollIntoView({behavior: 'smooth', inline: 'center', block: 'nearest'}); };
  const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { i = slides.indexOf(en.target); pos.textContent = (i + 1) + ' / ' + slides.length; } }), {root: rail, threshold: .6});
  slides.forEach(s => io.observe(s));
  document.getElementById('prev').onclick = () => go(i - 1);
  document.getElementById('next').onclick = () => go(i + 1);
  addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
}
""" % (str([[a, b, w, h] for a, b, w, h in RATIOS]).replace("'", '"'))


def build():
    out = []
    for key, title, brand, cls, css, fn, pg, pi, pl, scheme, intro in TOPICS:
        cards = fn()
        tabs = ''.join('<a href="%s.html"%s>%s</a>' % (k, ' aria-current="page"' if k == key else '', t) for k, t, *_ in TOPICS)
        rat = ''.join('<button type="button" data-r="%s" aria-pressed="false">%s</button>' % (a, b) for a, b, *_ in RATIOS)
        slides = ''.join('<figure class="slide" data-id="%s"><div class="card %s %s">%s</div><figcaption><span>%d / %d</span><span>%s</span></figcaption></figure>' % (
            c[0], cls, c[3] if len(c) > 3 else '', c[2], i + 1, len(cards), c[1]) for i, c in enumerate(cards))
        body = ('<header class="h g"><div class="in hb"><h1>%s<small>%s · %d장</small></h1><nav class="seg" aria-label="주제">%s'
                '<a href="../index.html">홈페이지 보기</a></nav></div></header>'
                '<main class="g"><div class="in"><p class="intro">%s 비율 버튼을 누르면 같은 카드가 인스타그램 피드(4:5), 정사각(1:1), 스토리(9:16), 웹(16:9)에 맞게 다시 배치돼요.</p>'
                '<div class="seg" role="group" aria-label="비율">%s</div></div>'
                '<div class="rail" tabindex="0" aria-label="카드 넘기기">%s</div>'
                '<div class="in nav"><button type="button" id="prev" aria-label="이전 카드">←</button><button type="button" id="next" aria-label="다음 카드">→</button><span id="pos">1 / %d</span></div>'
                '<p class="in help">PNG 파일은 exports/cards_web/에 비율별로 들어 있어요 (1080×1350 · 1080×1080 · 1080×1920 · 1920×1080).</p></main>') % (
            title, brand, len(cards), tabs, intro, rat, slides, len(cards))
        vars_ = ':root{--pg:%s;--pi:%s;--pl:%s;--aw:4;--ah:5;color-scheme:%s}' % (pg, pi, pl, scheme)
        doc('cards/%s.html' % key, '%s · %s' % (brand, title), '%s %s, 인스타그램·웹 비율에 맞춰 바뀌는 반응형 카드뉴스' % (brand, title),
            FONTS, vars_ + CARD_CSS + PAGE_CSS + css, body, JS, scheme=scheme, theme=pg)
        out.append((key, [c[0] for c in cards]))
    return out


if __name__ == '__main__':
    print(build())
