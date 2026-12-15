"""Responsive promo banners, one page per topic (주류 6 · 홈리빙 3 · 숙소 1).

Same copy and photos as the 1080×1080 banners (generators/promo/build.py), redrawn with container-query units so
each banner reflows to square 1:1, landscape 1.91:1 (web/SNS ad, 1200×628) and story 9:16 (1080×1920).
web/banners/<brand>.html shows them with a ratio switch; ?b=<id>&r=<ratio> renders one banner full-window
(tools/export_web_banners.js writes the JPGs)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common'))
from common import doc, img, NOTICE_LIQ, NOTICE_MUON
from cards import PAGE_CSS, FONTS

RATIOS = [('11', '정사각 1:1', 1, 1), ('191', '가로형 1.91:1', 191, 100), ('916', '스토리 9:16', 9, 16)]
NOTICE_R = '※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.'

CSS = """
.card{position:relative;aspect-ratio:var(--aw)/var(--ah);container:card/size;overflow:hidden;background:var(--cb);color:var(--cf)}
.card>*{--u:min(1cqw,1.15cqh)}
.c *{margin:0}
.bg{position:absolute;inset:0}
.bg img{width:100%;height:100%;object-fit:cover;object-position:var(--px,50%) var(--py,50%)}
.bg::after{content:"";position:absolute;inset:0;background:var(--sq)}
.c{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;gap:calc(var(--u)*1.8);padding:calc(var(--u)*5) calc(var(--u)*5) calc(var(--u)*2.6)}
.top{display:flex;justify-content:space-between;gap:1em;font:500 calc(var(--u)*1.15)/1.3 'Noto Sans KR',sans-serif;letter-spacing:.16em;text-transform:uppercase;opacity:.75}
.grow{flex:1 1 0;min-height:0}
.ft{display:flex;justify-content:space-between;gap:1.2em;flex-wrap:wrap;font:500 calc(var(--u)*1.2)/1.3 'Noto Sans KR',sans-serif;letter-spacing:.08em;border-top:1px solid color-mix(in srgb,currentColor 30%,transparent);padding-top:calc(var(--u)*1.3)}
.nt{font:calc(var(--u)*.95)/1.35 'Noto Sans KR',sans-serif;opacity:.6;text-align:center}
.stk{position:absolute;z-index:2;border-radius:50%;display:grid;place-content:center;text-align:center;line-height:1.1;transform:rotate(-12deg);width:calc(var(--u)*15);aspect-ratio:1;right:var(--sr,6%);top:var(--st,6%)}
.chip{display:inline-block;padding:.35em .7em;font-weight:700}
.sm{font-size:calc(var(--u)*1.5);line-height:1.45}
.wide-only{display:none}
@container card (aspect-ratio > 1.3){
 .c{padding-right:52%}
 .bg{left:44%}
 .bg::after{background:linear-gradient(90deg,var(--cb) 0%,color-mix(in srgb,var(--cb) 40%,transparent) 14%,transparent 34%)}
 .bg img{object-position:var(--wx,var(--px,50%)) var(--py,50%)}
 .wide-only{display:block}
 .stk{right:var(--wr,4%);top:var(--wt,8%);width:calc(var(--u)*13)}
 .wide-full{position:absolute!important;inset:0 0 0 auto!important;width:46%!important;height:100%!important;margin:0!important;transform:none!important;border-radius:0!important;max-width:none!important}
}
@container card (aspect-ratio < .7){
 .bg::after{background:var(--tl,var(--sq))}
 .bg img{object-position:var(--tx,var(--px,50%)) var(--py,50%)}
 .stk{top:var(--tt,34%)}
 .tall-gap{flex:1 1 0}
}
"""

DARK = 'linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 35%,rgba(0,0,0,0) 60%,rgba(0,0,0,.85))'
WIDE = 'linear-gradient(90deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.65) 42%,rgba(0,0,0,0) 70%)'


def bg(brand, name, alt, eager=False):
    return '<div class="bg">%s</div>' % img(brand, name, alt, eager=eager, sizes='(min-width:800px) 760px, 92vw')


def ban(cls, vars_, inner):
    return cls, vars_, inner


# ---------------------------------------------------------------- 주류
def gin():
    v = '--cb:#0B0B0C;--cf:#fff;--px:78%%;--tx:72%%;--sq:%s;--wd:%s;--tl:%s' % (
        'linear-gradient(90deg,rgba(11,11,12,.85),rgba(11,11,12,0) 60%),linear-gradient(0deg,rgba(11,11,12,.9),rgba(11,11,12,0) 35%)', WIDE,
        'linear-gradient(180deg,rgba(11,11,12,.85),rgba(11,11,12,0) 40%,rgba(11,11,12,0) 62%,rgba(11,11,12,.95))')
    return ban('gin', v, bg('nocturne', 'n02_gin', '레드 크래프트 진 병과 진토닉', True) +
               '<div class="stk" style="background:#FF1F3D;color:#fff;border:calc(var(--u)*.35) solid #fff;font:calc(var(--u)*1.4) \'Archivo Black\',sans-serif">'
               'SERVE<b style="font:calc(var(--u)*3.6) Anton,sans-serif">G&amp;T</b>+ CRANBERRY<small style="font:700 calc(var(--u)*1.05) \'Noto Sans KR\'">진토닉으로</small></div>'
               '<div class="c"><div class="top"><span>NOCTURNE &amp; CO. · CRAFT RED GIN · 레드 크래프트 진</span></div>'
               '<div><span class="chip" style="background:#FF1F3D;font:calc(var(--u)*1.3) \'Archivo Black\',sans-serif">NEW RELEASE <span style="font-family:\'Noto Sans KR\'">신제품 출시</span></span></div>'
               '<p style="font:calc(var(--u)*13)/.9 Anton,sans-serif;text-transform:uppercase">Red<br>Noel<br><span style="color:#FF1F3D">Gin</span></p>'
               '<div class="grow tall-gap"></div>'
               '<div><p style="font:calc(var(--u)*3) Anton,sans-serif">NOT EVERY GIN PLAYS IT SAFE.</p><p class="sm" style="font-family:\'Noto Sans KR\'">모든 진이 무난할 필요는 없죠.</p></div>'
               '<div class="ft"><span>CRAFT RED GIN</span><span>CRANBERRY · HIBISCUS · PINK PEPPER</span><span>40%% ABV · 700ML</span></div><p class="nt">%s</p></div>' % NOTICE_LIQ)


def fizz():
    v = '--cb:#141416;--cf:#fff;--sq:none;--sr:5%;--st:56%;--wr:4%;--wt:56%;--tt:58%'
    letters = ''.join('<span style="display:inline-block;padding:0 .06em;margin:.02em;background:%s;color:%s;transform:rotate(%sdeg);font-family:%s">%s</span>' % (
        b, f, r, ff, ch) for ch, b, f, r, ff in [
        ('C', '#E3C27A', '#111', -4, "'Archivo Black'"), ('R', '#fff', '#111', 3, "'Abril Fatface'"), ('A', '#E0123F', '#fff', -2, "'Bebas Neue'"),
        ('C', '#111', '#E3C27A', 4, "'Archivo Black'"), ('K', '#E3C27A', '#111', -3, "'Abril Fatface'")])
    letters2 = ''.join('<span style="display:inline-block;padding:0 .06em;margin:.02em;background:%s;color:%s;transform:rotate(%sdeg);font-family:%s">%s</span>' % (
        b, f, r, ff, ch) for ch, b, f, r, ff in [
        ('I', '#fff', '#111', 2, "'Bebas Neue'"), ('T', '#E0123F', '#fff', -3, "'Archivo Black'"), ('O', '#E3C27A', '#111', 3, "'Abril Fatface'"),
        ('P', '#fff', '#111', -2, "'Archivo Black'"), ('E', '#111', '#E3C27A', 4, "'Bebas Neue'"), ('N', '#E0123F', '#fff', -4, "'Abril Fatface'"), ('.', '#fff', '#111', 2, "'Archivo Black'")])
    tick = ' ✦ OPEN AT MIDNIGHT · 자정에 따는 캔 · BLACK CHERRY HIGHBALL' * 4
    return ban('fizz', v,
               '<div style="position:absolute;inset:0;background:repeating-linear-gradient(135deg,#141416 0 calc(var(--u)*3),#1b1b1e calc(var(--u)*3) calc(var(--u)*6))"></div>'
               '<div class="stk" style="background:#E0123F;color:#fff;font:calc(var(--u)*1.2)/1.15 \'Noto Sans KR\',sans-serif;font-weight:700">'
               '<b style="font:calc(var(--u)*4.6)/1 Anton,sans-serif">9.5%%</b><span style="font:calc(var(--u)*1.6) Anton,sans-serif">500ML CAN</span>얼음 가득,<br>아주 차갑게</div>'
               '<div class="c"><div class="top"><span>NOCTURNE &amp; CO. · MIDNIGHT FIZZ · 위스키 하이볼 캔</span><span>12:00 AM · WHISKY HIGHBALL</span></div>'
               '<div style="display:flex;gap:calc(var(--u)*3);align-items:flex-start;flex-wrap:wrap"><p style="font-size:calc(var(--u)*8.6);line-height:1.05">%s<br>%s</p></div>'
               '<div class="grow wide-full" style="position:relative;min-height:calc(var(--u)*20)"><div style="position:absolute;inset:4%% 6%% 8%% auto;aspect-ratio:4/5;max-width:100%%;background:#fff;padding:calc(var(--u)*1.2) calc(var(--u)*1.2) calc(var(--u)*4);transform:rotate(4deg);box-shadow:0 calc(var(--u)*1) calc(var(--u)*3) rgba(0,0,0,.5)">'
               '<div style="position:relative;width:100%%;height:100%%;overflow:hidden">%s</div></div></div>'
               '<div style="margin-inline:calc(var(--u)*-6);background:#E3C27A;color:#111;transform:rotate(-3deg);white-space:nowrap;overflow:hidden;font:calc(var(--u)*1.5) \'Archivo Black\',sans-serif;padding:.4em 0">%s</div>'
               '<div><p style="font:calc(var(--u)*3) Anton,sans-serif">THE NIGHT JUST STARTED.</p><p class="sm" style="font-family:\'Noto Sans KR\'">캔을 따세요. 밤은 이제 시작이에요.</p></div>'
               '<div class="ft"><span>12:00 AM</span><span>SCOTCH WHISKY · BLACK CHERRY · 블랙체리</span><span>9.5%% ABV · 500ML</span></div><p class="nt">%s</p></div>' % (
                   letters, letters2, img('nocturne', 'n03_fizz', '블랙체리 하이볼 캔', eager=True, sizes='400px').replace('<img ', '<img style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover" '),
                   tick, NOTICE_LIQ))


def feliz():
    v = '--cb:#3A0A22;--cf:#fff;--px:80%%;--tx:70%%;--sq:%s;--wd:%s;--sr:5%%;--st:4%%;--tt:4%%' % (
        'linear-gradient(90deg,rgba(40,4,22,.9),rgba(40,4,22,0) 62%),linear-gradient(0deg,rgba(40,4,22,.85),rgba(40,4,22,0) 30%)',
        'linear-gradient(90deg,rgba(40,4,22,.95) 0%,rgba(40,4,22,.7) 42%,rgba(40,4,22,0) 70%)')
    return ban('feliz', v, bg('nocturne', 'n04_feliz', '히비스커스 데킬라 병', True) +
               '<div class="stk" style="background:#7CE36B;color:#111;font:calc(var(--u)*1.9)/1 \'Archivo Black\',sans-serif">SALT<br>&amp;<br>LIME<small style="font:700 calc(var(--u)*1) \'Noto Sans KR\';margin-top:.4em">소금과 라임</small></div>'
               '<div class="c"><div class="top"><span>NOCTURNE &amp; CO. · HIBISCUS TEQUILA BLANCO · 히비스커스 데킬라</span></div>'
               '<p style="font:calc(var(--u)*13)/.88 Anton,sans-serif"><span style="color:transparent;-webkit-text-stroke:calc(var(--u)*.25) #FF3E8A">PARTY</span><br><span style="color:#FF3E8A">WEEK</span></p>'
               '<p style="font:italic calc(var(--u)*5) \'Abril Fatface\',serif">Feliz Noche</p>'
               '<div><p style="font:calc(var(--u)*1.9) \'Archivo Black\',sans-serif">Made for nights that don\'t end early.</p><p class="sm" style="font-family:\'Noto Sans KR\'">일찍 끝나지 않는 밤을 위해.</p></div>'
               '<div class="grow tall-gap"></div>'
               '<div style="display:flex;align-self:flex-start;background:#fff;color:#2a0616;transform:rotate(-3deg);font-family:\'Noto Sans KR\'">'
               '<div style="padding:calc(var(--u)*1.2) calc(var(--u)*2)"><p style="font:calc(var(--u)*1) \'Archivo Black\';letter-spacing:.12em;color:#E1062C">ADMIT ONE · 입장권</p>'
               '<p style="font:calc(var(--u)*2.6) \'Abril Fatface\',serif">Party Week</p><p style="font-weight:700;font-size:calc(var(--u)*1.1);color:#E1062C">파티 위크 · LATE NIGHT · 늦게까지</p></div>'
               '<div style="background:#E1062C;color:#fff;padding:calc(var(--u)*1.2) calc(var(--u)*2);display:grid;place-content:center;text-align:center;border-left:calc(var(--u)*.3) dashed #fff">'
               '<b style="font:calc(var(--u)*4) Anton,sans-serif;font-weight:400">35%%</b><span style="font:calc(var(--u)*1.2) \'Archivo Black\'">BLANCO</span><small style="font-size:calc(var(--u)*.95)">히비스커스 데킬라</small></div></div>'
               '<div class="ft"><span>SIP SLOW. PARTY FAST. · 천천히 마시고, 신나게 놀아요.</span><span>35%% ABV · 750ML</span></div><p class="nt">%s</p></div>' % NOTICE_LIQ)


def snow():
    v = '--cb:#F6F4EF;--cf:#1A1A1A;--sq:none'
    return ban('snow', v,
               '<div class="c" style="align-items:center;text-align:center;padding-right:calc(var(--u)*5)">'
               '<div class="top" style="justify-content:center;width:100%%"><span>SPARKLING MAKGEOLLI · 스파클링 막걸리</span></div>'
               '<p style="font:600 calc(var(--u)*5.6) \'Noto Serif KR\',serif">한정판</p><p style="font:calc(var(--u)*1.3) \'Noto Serif KR\';letter-spacing:.5em;color:#C8102E;margin-top:calc(var(--u)*-1)">LIMITED EDITION</p>'
               '<div class="grow" style="width:min(62%%,calc(var(--u)*46));aspect-ratio:3/4;max-height:100%%;border-radius:999px 999px 0 0;overflow:hidden;position:relative;border:1px solid #d9d4ca">%s</div>'
               '<p style="font:300 calc(var(--u)*4) \'Noto Serif KR\',serif;letter-spacing:.4em;padding-left:.4em">SNOW RIOT</p>'
               '<p class="sm" style="font-family:\'Noto Sans KR\'"><span style="color:#C8102E;font-weight:700">Pure white. Then, a whisper.</span> — 완전한 하양. 그리고, 속삭임.</p>'
               '<p style="font:calc(var(--u)*1.2) \'Noto Sans KR\';letter-spacing:.12em;opacity:.7">쌀 · 누룩 · 천연 탄산 · 6.5%% · 935ML</p><p class="nt">%s</p></div>' % (
                   img('nocturne', 'n05_snow', '하얀 막걸리 병', eager=True, sizes='500px').replace('<img ', '<img style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%" '),
                   NOTICE_LIQ))


def glow():
    v = '--cb:#2A0A10;--cf:#fff;--px:80%%;--tx:70%%;--sq:%s;--wd:%s;--sr:5%%;--st:5%%;--wr:4%%;--tt:5%%' % (
        'linear-gradient(90deg,rgba(30,6,10,.92),rgba(30,6,10,0) 60%),linear-gradient(0deg,rgba(30,6,10,.85),rgba(30,6,10,0) 30%)',
        'linear-gradient(90deg,rgba(30,6,10,.96) 0%,rgba(30,6,10,.7) 42%,rgba(30,6,10,0) 70%)')
    chips = ''.join('<span style="border:1px solid rgba(255,255,255,.5);padding:.3em .8em;border-radius:999px">%s</span>' % t for t in ['ORANGE · 오렌지', 'CINNAMON · 시나몬', 'CLOVE · 정향'])
    return ban('glow', v, bg('nocturne', 'n06_glow', '뱅쇼 병과 따뜻한 잔', True) +
               '<div class="stk" style="border-radius:calc(var(--u)*1);transform:rotate(8deg);background:#E8743B;color:#2a0a10;width:calc(var(--u)*14);aspect-ratio:3/4;font:700 calc(var(--u)*1.05)/1.3 \'Noto Sans KR\'">'
               '<span style="font:calc(var(--u)*1.4) \'Archivo Black\'">HOT WINE<br>NIGHTS</span>따뜻한 와인의 밤<span style="margin-top:.6em;font:calc(var(--u)*1.1) \'Archivo Black\'">SERVE AT</span>'
               '<b style="font:calc(var(--u)*4.4) Anton,sans-serif;font-weight:400">70°C</b>1L · 9.5%%<br>김이 오를 때까지 데워서</div>'
               '<div class="c"><div class="top"><span>NOCTURNE &amp; CO. · GLOW WINE · 뱅쇼</span></div>'
               '<p style="font:calc(var(--u)*8.6)/.95 \'Archivo Black\',sans-serif">HOT<br><span style="color:#E8743B">WINE</span><br><span style="font-size:.62em">FOR COLD<br>CITIES.</span></p>'
               '<p class="sm" style="font-family:\'Noto Sans KR\';font-weight:700">차가운 도시를 위한 따뜻한 와인.</p>'
               '<div style="display:flex;gap:.6em;flex-wrap:wrap;font:calc(var(--u)*1.1) \'Noto Sans KR\'">%s</div>'
               '<p style="font:calc(var(--u)*1.3) \'Archivo Black\';color:#E8743B">SERVE WARM OR COLD <span style="font-family:\'Noto Sans KR\'">· 따뜻하게도, 차갑게도</span></p>'
               '<div class="grow"></div>'
               '<div class="ft"><span>SPICED RED WINE</span><span>HOT WINE NIGHTS · 따뜻한 와인의 밤</span><span>9.5%% ABV · 1L</span></div><p class="nt">%s</p></div>' % (chips, NOTICE_LIQ))


def stac():
    v = '--cb:#0D0B0A;--cf:#EDE6DA;--px:75%%;--tx:65%%;--sq:%s;--wd:%s;--sr:5%%;--st:24%%;--wr:4%%;--wt:10%%;--tt:30%%' % (
        'linear-gradient(90deg,rgba(13,11,10,.92),rgba(13,11,10,0) 60%),linear-gradient(0deg,rgba(13,11,10,.9),rgba(13,11,10,0) 30%),linear-gradient(180deg,rgba(13,11,10,.8),rgba(13,11,10,0) 25%)',
        'linear-gradient(90deg,rgba(13,11,10,.97) 0%,rgba(13,11,10,.75) 44%,rgba(13,11,10,0) 72%)')
    bars = ''.join('<i style="display:inline-block;height:100%%;width:%s;background:#EDE6DA;margin-right:%s"></i>' % (w, m) for w, m in
                   [('2px', '2px'), ('4px', '3px'), ('1px', '2px'), ('3px', '2px'), ('1px', '4px'), ('4px', '2px'), ('2px', '3px'), ('1px', '2px'), ('3px', '2px'), ('2px', '0')])
    return ban('stac', v, bg('nocturne', 'n07_stac', 'STACVORE 병과 바위 기둥', True) +
               '<div class="stk" style="background:#8C4A1C;color:#EDE6DA;border:calc(var(--u)*.25) solid #B08D57;font:calc(var(--u)*1.2) Cinzel,serif;transform:none">'
               'AGED<b style="font:calc(var(--u)*5)/1 Cinzel,serif">10</b>YEARS<small style="font:calc(var(--u)*1) \'Noto Sans KR\'">10년 숙성</small></div>'
               '<div class="c"><div class="top"><span>ISSUE 03 · SIDE B · TRACK B3</span><span>NOCTURNE &amp; CO.</span></div>'
               '<p style="font:600 calc(var(--u)*9.4)/1 Cinzel,serif;letter-spacing:.04em;background:linear-gradient(180deg,#E8CF9A,#B08D57);-webkit-background-clip:text;background-clip:text;color:transparent">STACVORE</p>'
               '<div><span class="chip" style="background:#8C4A1C;font:calc(var(--u)*1.2) Cinzel,serif;letter-spacing:.14em">LIMITED RELEASE</span><p style="font:600 calc(var(--u)*2.6) \'Noto Sans KR\';margin-top:.4em">한정 출시</p></div>'
               '<div><p style="font:italic calc(var(--u)*2.6)/1.3 \'Playfair Display\',serif">Pick a night. Any night.<br><span style="color:#B08D57">Warm, slow, and deeply smoky.</span></p>'
               '<p class="sm" style="font-family:\'Noto Sans KR\';margin-top:.4em">아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게.</p></div>'
               '<p style="font:calc(var(--u)*1.2)/1.6 \'Noto Sans KR\';letter-spacing:.1em;opacity:.8">ISLAY STYLE · HEAVILY PEATED<br>PEAT · SEA SALT · DARK CHOCOLATE<br>피트 · 바다 소금 · 다크 초콜릿</p>'
               '<div class="grow"></div><div style="height:calc(var(--u)*4)">%s</div>'
               '<div class="ft"><span>BOURBON CASK · 버번 캐스크</span><span>46%% ABV · 700ML</span></div><p class="nt">%s</p></div>' % (bars, NOTICE_LIQ))


# ---------------------------------------------------------------- 홈리빙
MB = '#E7E3DB'


def still():
    v = '--cb:%s;--cf:#2A2825;--px:50%%;--sq:%s;--wd:%s;--tl:%s;--sr:6%%;--st:16%%;--wr:4%%;--wt:12%%;--tt:22%%' % (
        MB, 'linear-gradient(180deg,rgba(231,227,219,.85),rgba(231,227,219,0) 42%,rgba(231,227,219,0) 78%,rgba(231,227,219,.9))',
        'linear-gradient(90deg,rgba(231,227,219,.97) 0%,rgba(231,227,219,.8) 42%,rgba(231,227,219,0) 68%)',
        'linear-gradient(180deg,rgba(231,227,219,.9),rgba(231,227,219,0) 38%,rgba(231,227,219,0) 72%,rgba(231,227,219,.95))')
    return ban('still', v, bg('muon', 'm02_still_candle', '구리 용기 소이 캔들', True) +
               '<div class="stk" style="background:#8C4F2C;color:#F3EDE3;transform:none;font:calc(var(--u)*1.1)/1.2 \'Noto Sans KR\'">'
               '<b style="font:300 calc(var(--u)*5)/1 \'Cormorant Garamond\',serif">45</b><span style="font:calc(var(--u)*1.3) \'Cormorant Garamond\';letter-spacing:.2em">HOURS</span>200g 소이 왁스</div>'
               '<div class="c" style="font-family:\'Noto Serif KR\',serif"><div class="top"><span>MUON — STILL</span><span>CANDLE · 캔들</span></div>'
               '<p style="font:300 calc(var(--u)*12)/.86 \'Cormorant Garamond\',serif">WARM<br><i style="color:#8C4F2C">WEEK</i></p>'
               '<p style="font-size:calc(var(--u)*1.9)">웜 위크 · 캔들 기획전</p>'
               '<div class="grow"></div>'
               '<div><p style="font:calc(var(--u)*5) \'Cormorant Garamond\',serif;letter-spacing:.06em">STILL</p><p class="sm"><i style="font-family:\'Cormorant Garamond\'">Stillness, scented.</i> — 향이 있는 고요함.</p>'
               '<p style="font:calc(var(--u)*1.1)/1.6 \'Noto Sans KR\';letter-spacing:.12em;margin-top:.6em;opacity:.8">SOY WAX · COTTON WICK<br>COPPER VESSEL · 구리빛 용기</p></div>'
               '<div class="ft"><span>CANDLE · 캔들</span><span>MAKE ROOM FOR WARMTH · 온기가 머물 자리를 만들어요</span></div><p class="nt">%s</p></div>' % NOTICE_MUON)


def supper():
    v = '--cb:%s;--cf:#2A2825;--px:60%%;--sq:%s;--wd:%s;--tl:%s;--sr:5%%;--st:auto;--wr:4%%' % (
        MB, 'linear-gradient(90deg,rgba(231,227,219,.95),rgba(231,227,219,.55) 45%,rgba(231,227,219,0) 70%)',
        'linear-gradient(90deg,rgba(231,227,219,.98) 0%,rgba(231,227,219,.85) 44%,rgba(231,227,219,0) 70%)',
        'linear-gradient(180deg,rgba(231,227,219,.95),rgba(231,227,219,0) 40%,rgba(231,227,219,0) 55%,rgba(231,227,219,.97) 80%)')
    rows = ''.join('<p style="display:flex;justify-content:space-between;gap:1em;border-top:1px solid rgba(42,40,37,.2);padding:.35em 0"><span>%s</span><span style="opacity:.7">%s</span></p>' % r
                   for r in [('디너 플레이트', '지름 27cm'), ('디저트 플레이트', '지름 20cm'), ('딥 볼', '지름 15cm'), ('머그', '용량 350ml')])
    return ban('supper', v, bg('muon', 'm03_supper_banner', '연청 그릇 세트', True) +
               '<div class="stk" style="background:#8C4F2C;color:#F3EDE3;bottom:14%%;transform:none;font:calc(var(--u)*1.6)/1.1 \'Cormorant Garamond\',serif;letter-spacing:.1em">'
               'HAND<br>MADE<br><span style="font-size:.75em">STONEWARE</span><small style="font:calc(var(--u)*.95) \'Noto Sans KR\';letter-spacing:0;margin-top:.4em">손으로 빚은 스톤웨어</small></div>'
               '<div class="c" style="font-family:\'Noto Serif KR\',serif"><div class="top"><span>MUON — N°02 SLOW SUPPER</span><span>TABLEWARE · 테이블웨어</span></div>'
               '<p style="font:300 calc(var(--u)*11)/.9 \'Cormorant Garamond\',serif">Slow<br><i style="color:#8C4F2C">Supper</i></p>'
               '<div><span style="display:inline-block;border:1px solid #8C4F2C;color:#8C4F2C;padding:.35em .8em;font:500 calc(var(--u)*1.15) \'Noto Sans KR\';letter-spacing:.1em">TABLE FOR ONE · 나를 위한 식탁</span></div>'
               '<div><p style="font:italic calc(var(--u)*2.2)/1.3 \'Cormorant Garamond\',serif">Every meal is a warm welcome. Nothing more.</p><p class="sm">모든 식사는 따뜻한 환대예요.<br>그 이상은 필요 없어요.</p></div>'
               '<div class="grow"></div>'
               '<div style="background:rgba(241,238,232,.92);padding:calc(var(--u)*1.6) calc(var(--u)*2);font:calc(var(--u)*1.3) \'Noto Sans KR\';max-width:calc(var(--u)*42)">'
               '<p style="font-size:.85em;letter-spacing:.14em;opacity:.7;margin-bottom:.4em">4 PIECES · 네 가지 그릇</p>%s</div><p class="nt">%s</p></div>' % (rows, NOTICE_MUON))


def afterglow():
    v = '--cb:#1E1B18;--cf:#F1E6D3;--px:62%%;--tx:62%%;--sq:%s;--wd:%s;--tl:%s' % (
        'linear-gradient(90deg,rgba(20,17,14,.9),rgba(20,17,14,0) 55%),linear-gradient(0deg,rgba(20,17,14,.9),rgba(20,17,14,0) 35%)',
        'linear-gradient(90deg,rgba(20,17,14,.96) 0%,rgba(20,17,14,.7) 42%,rgba(20,17,14,0) 70%)',
        'linear-gradient(180deg,rgba(20,17,14,.9),rgba(20,17,14,0) 38%,rgba(20,17,14,0) 62%,rgba(20,17,14,.95))')
    return ban('afterglow', v, bg('muon', 'm05_afterglow_lamp', '리넨 갓 조명이 켜진 저녁', True) +
               '<div class="c" style="font-family:\'Noto Serif KR\',serif"><div class="top"><span>MUON — AFTERGLOW</span><span>LIGHT · 조명</span></div>'
               '<div><span style="display:inline-block;border:1px solid #F1E6D3;padding:.35em .8em;font:500 calc(var(--u)*1.15) \'Noto Sans KR\';letter-spacing:.1em">NEW LIGHT · 새 조명 출시</span></div>'
               '<p style="font:calc(var(--u)*1.1) \'Noto Sans KR\';letter-spacing:.2em;opacity:.7">WARM WHITE · 2700K</p>'
               '<div><p style="font:calc(var(--u)*4.4)/1.1 \'Cormorant Garamond\',serif">Light, lowered.</p><p class="sm" style="opacity:.8">빛은 낮게, 저녁은 길게.</p></div>'
               '<div><p style="font:italic calc(var(--u)*2.2)/1.3 \'Cormorant Garamond\',serif">Just enough light<br>to change everything.</p><p class="sm" style="opacity:.8">모든 걸 바꾸기에 딱 충분한 빛.</p></div>'
               '<div class="grow"></div>'
               '<p style="font:300 calc(var(--u)*10.4)/1 \'Cormorant Garamond\',serif;letter-spacing:.02em;white-space:nowrap">AFTER<i style="color:#C98A5E">glow</i></p>'
               '<div class="ft"><span>LIGHT · 조명</span><span>LINEN SHADE · CERAMIC BASE · 리넨 갓 · 도자 받침</span></div><p class="nt">%s</p></div>' % NOTICE_MUON)


# ---------------------------------------------------------------- 숙소
def ranok():
    v = '--cb:#0A0F12;--cf:#ECE8DF;--px:50%%;--sq:%s;--wd:%s;--tl:%s' % (
        'linear-gradient(180deg,rgba(10,15,18,.75),rgba(10,15,18,0) 45%,rgba(10,15,18,.2) 65%,rgba(10,15,18,.92))',
        'linear-gradient(90deg,rgba(10,15,18,.95) 0%,rgba(10,15,18,.7) 42%,rgba(10,15,18,0) 70%)',
        'linear-gradient(180deg,rgba(10,15,18,.8),rgba(10,15,18,0) 35%,rgba(10,15,18,0) 60%,rgba(10,15,18,.95))')
    return ban('ranok', v, bg('ranok', 'r10_private_pool', '바다와 맞닿은 프라이빗 온수풀', True) +
               '<div class="c" style="font-family:\'Noto Serif KR\',serif;text-align:center;align-items:center"><div class="top" style="width:100%%"><span style="font-family:Marcellus,serif;letter-spacing:.3em">RANOK 라녹</span><span>OCEAN VIEW STAY · 바다 앞 숙소</span></div>'
               '<p style="font:calc(var(--u)*7.4)/1.05 Marcellus,serif;letter-spacing:.04em">PRIVATE POOL<br>VILLA</p>'
               '<p style="font-size:calc(var(--u)*2.2);color:#E7B070">프라이빗 풀빌라</p>'
               '<p style="background:#E7B070;color:#0A0F12;border-radius:999px;padding:.5em 1.2em;font-size:calc(var(--u)*1.35)"><b style="font-family:Marcellus,serif;font-weight:400;margin-right:.5em">Private Pool</b>사계절 온수풀 · 오션뷰 자쿠지 · 통창 욕조</p>'
               '<div class="grow"></div>'
               '<p style="font:calc(var(--u)*2.8)/1.25 Marcellus,serif">Sea air. Open horizon.<br>Rolling waves. Nowhere to be.</p>'
               '<p class="sm" style="color:#C9D0D3">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.</p>'
               '<p style="display:flex;gap:1.4em;align-items:center;flex-wrap:wrap;justify-content:center;font:calc(var(--u)*1.3) \'Noto Sans KR\'"><span style="letter-spacing:.12em">JEJU · SEOGWIPO · 독채 3동</span>'
               '<span style="border:1px solid #ECE8DF;padding:.5em 1.2em">예약하기 →</span></p>'
               '<div class="ft" style="width:100%%"><span>체크인 16:00 · 체크아웃 11:00</span><span>HORIZON · TIDE · SALT</span></div><p class="nt">%s</p></div>' % NOTICE_R)


TOPICS = [
    ('nocturne', '주류 배너', 'NOCTURNE &amp; CO.', [('gin', 'RED NOEL GIN', gin), ('fizz', 'MIDNIGHT FIZZ', fizz), ('feliz', 'FELIZ NOCHE', feliz),
                                                    ('snow', 'SNOW RIOT', snow), ('glow', 'GLOW WINE', glow), ('stac', 'STACVORE', stac)],
     '#0B0B0C', '#EDE6DA', '#2A2A2E', 'dark'),
    ('muon', '홈리빙 배너', 'MUON 無溫', [('still', 'STILL', still), ('supper', 'SLOW SUPPER', supper), ('afterglow', 'AFTERGLOW', afterglow)],
     '#E7E3DB', '#2A2825', '#C9C3B8', 'light'),
    ('ranok', '숙소 배너', 'RANOK 라녹', [('ranok', 'PRIVATE POOL VILLA', ranok)], '#0A0F12', '#ECE8DF', '#24323A', 'dark'),
]

JS = """
const RAT = %s;
const q = new URLSearchParams(location.search), root = document.documentElement;
const set = r => { const v = RAT.find(x => x[0] === r) || RAT[0]; root.style.setProperty('--aw', v[2]); root.style.setProperty('--ah', v[3]);
  document.querySelectorAll('[data-r]').forEach(b => b.setAttribute('aria-pressed', b.dataset.r === v[0])); };
const solo = q.get('b');
if (solo) {
  document.body.classList.add('solo');
  const c = document.querySelector('.slide[data-id="' + solo + '"] .card'); document.body.replaceChildren(c); set(q.get('r') || '11');
} else {
  let cur = '11'; try { cur = localStorage.getItem('bannerRatio') || '11'; } catch (e) {}
  set(cur);
  document.addEventListener('click', e => { const b = e.target.closest('[data-r]'); if (!b) return; set(b.dataset.r); try { localStorage.setItem('bannerRatio', b.dataset.r); } catch (e) {} });
  const slides = [...document.querySelectorAll('.slide')], pos = document.getElementById('pos'), rail = document.querySelector('.rail');
  let i = 0; const go = n => { i = Math.max(0, Math.min(slides.length - 1, n)); slides[i].scrollIntoView({behavior: 'smooth', inline: 'center', block: 'nearest'}); };
  const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { i = slides.indexOf(en.target); pos.textContent = (i + 1) + ' / ' + slides.length; } }), {root: rail, threshold: .6});
  slides.forEach(s => io.observe(s));
  document.getElementById('prev').onclick = () => go(i - 1); document.getElementById('next').onclick = () => go(i + 1);
  addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
}
""" % (str([[a, b, w, h] for a, b, w, h in RATIOS]).replace("'", '"'))


def build():
    out = []
    for key, title, brand, items, pg, pi, pl, scheme in TOPICS:
        tabs = ''.join('<a href="%s.html"%s>%s</a>' % (k, ' aria-current="page"' if k == key else '', t) for k, t, *_ in TOPICS)
        rat = ''.join('<button type="button" data-r="%s" aria-pressed="false">%s</button>' % (a, b) for a, b, *_ in RATIOS)
        slides = ''
        for n, (bid, nm, fn) in enumerate(items):
            cls, vars_, inner = fn()
            slides += '<figure class="slide" data-id="%s"><div class="card" style="%s">%s</div><figcaption><span>%d / %d</span><span>%s</span></figcaption></figure>' % (
                bid, vars_, inner, n + 1, len(items), nm)
        body = ('<header class="h g"><div class="in hb"><h1>%s<small>%s · %d장</small></h1><nav class="seg" aria-label="주제">%s'
                '<a href="../index.html">홈페이지 보기</a></nav></div></header>'
                '<main class="g"><div class="in"><p class="intro">비율 버튼을 누르면 같은 배너가 정사각(1:1), 가로형(1.91:1 · 웹·SNS 광고 1200×628), 스토리(9:16 · 1080×1920)에 맞게 다시 배치돼요.</p>'
                '<div class="seg" role="group" aria-label="비율">%s</div></div><div class="rail" tabindex="0" aria-label="배너 넘기기">%s</div>'
                '<div class="in nav"><button type="button" id="prev" aria-label="이전 배너">←</button><button type="button" id="next" aria-label="다음 배너">→</button><span id="pos">1 / %d</span></div>'
                '<p class="in help">JPG 파일은 exports/banners_web/에 주제·비율별로 들어 있어요.</p></main>') % (title, brand, len(items), tabs, rat, slides, len(items))
        vars_ = ':root{--pg:%s;--pi:%s;--pl:%s;--aw:1;--ah:1;color-scheme:%s}' % (pg, pi, pl, scheme)
        doc('banners/%s.html' % key, '%s · %s' % (brand.replace('&amp;', '&'), title), '%s %s, 정사각·가로형·스토리 비율로 바뀌는 반응형 배너' % (brand, title),
            FONTS + '&family=Marcellus', vars_ + PAGE_CSS + CSS, body, JS, scheme=scheme, theme=pg)
        out.append((key, [i[0] for i in items]))
    return out


if __name__ == '__main__':
    print(build())
