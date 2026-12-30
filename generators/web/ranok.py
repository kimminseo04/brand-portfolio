"""RANOK 라녹 responsive website: web/ranok/index.html (stay homepage, from the landing) and
web/ranok/villa.html (room page, from the detail page; #horizon / #tide / #salt switch the room)."""
import sys, os, re, json
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
sys.path.insert(0, os.path.join(HERE, '..', 'ranok'))
from common import doc, img, img_file, NOTICE_RANOK, svg_file
from facts import RANOK as RF

FONTS = 'family=Marcellus&family=Noto+Serif+KR:wght@300;400;600&family=Noto+Sans+KR:wght@400;500;700'

LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0E1A26"/>'
        '<path d="M10 40h44" stroke="#9AA5AA" stroke-width="2"/><path d="M18 40a14 14 0 0 1 28 0" fill="#D8C3A0"/>'
        '<path d="M12 47c6-3 10 3 16 0s10 3 16 0 8 2 10 0" stroke="#ECE8DF" stroke-width="2" fill="none"/></svg>')

# Amenity line icons, drawn for the web pages (amber line on dark)
ICON = {
    'pool': '<path d="M6 30c4-3 8 3 12 0s8 3 12 0 8 3 12 0"/><path d="M6 37c4-3 8 3 12 0s8 3 12 0 8 3 12 0"/><path d="M14 26V10a4 4 0 0 1 8 0M30 26V10a4 4 0 0 1 8 0M14 16h16M14 22h16"/>',
    'jacuzzi': '<ellipse cx="24" cy="32" rx="18" ry="7"/><path d="M6 32v4c0 4 8 7 18 7s18-3 18-7v-4"/><path d="M16 22c-3-4 3-6 0-10M24 22c-3-4 3-6 0-10M32 22c-3-4 3-6 0-10"/>',
    'basket': '<path d="M8 20h32l-4 20H12z"/><path d="M15 20l6-10M33 20l-6-10"/><path d="M8 20h32"/><path d="M18 27v7M24 27v7M30 27v7"/>',
    'kitchen': '<rect x="8" y="10" width="32" height="30" rx="2"/><path d="M8 20h32"/><circle cx="17" cy="15" r="2"/><circle cx="31" cy="15" r="2"/><rect x="14" y="26" width="20" height="9" rx="1"/>',
    'bbq': '<path d="M8 20h32a16 16 0 0 1-32 0z"/><path d="M16 34l-5 10M32 34l5 10M24 36v8"/><path d="M18 14c-2-3 2-4 0-7M26 14c-2-3 2-4 0-7M34 14c-2-3 2-4 0-7"/>',
    'parking': '<rect x="8" y="8" width="32" height="32" rx="4"/><path d="M19 34V14h7a6 6 0 0 1 0 12h-7"/>',
    'sea': '<path d="M4 30c5-4 10 4 15 0s10 4 15 0 9 4 10 2"/><path d="M14 22a10 10 0 0 1 20 0"/><path d="M24 4v4M10 10l3 3M38 10l-3 3"/>',
    'clock': '<circle cx="24" cy="24" r="17"/><path d="M24 13v11l7 5"/>',
    'pet': '<circle cx="14" cy="18" r="4"/><circle cx="34" cy="18" r="4"/><circle cx="20" cy="10" r="3.5"/><circle cx="28" cy="10" r="3.5"/><path d="M15 34c0-7 4-12 9-12s9 5 9 12c0 5-5 5-9 3-4 2-9 2-9-3z"/><path d="M6 42L42 6"/>',
}


def icon(k):
    return ('<svg class="ic" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % ICON[k])


CSS = """
/* VOICE occasion-hushed: a seaside stay's own homepage
   IDEA a framed window onto the sea: every section opens on a big photograph, text in calm two-line pairs
   PICTURE full-bleed photographs of the villa and the sea; a road map of the coast
   COLOUR near-black sea #0E1A26, sand ink #ECE8DF, one amber #D8C3A0 for sun and calls to action; cream #F1EDE4 for info bands
   TYPE Marcellus + Noto Serif KR, Noto Sans KR for details
   LAYOUT laptop: hero full screen, villas 3 across, info bands 2 columns; phone: one column, book bar at bottom */
:root{--bg:#0E1A26;--ink:#ECE8DF;--sub:#9AA5AA;--amb:#D8C3A0;--line:#1F2B31;--cream:#F1EDE4;--cink:#1B2226;--cline:#D9D3C7;color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:16px/1.75 'Noto Serif KR',serif}
h1,h2,h3,p{margin:0;font-weight:400}
.mar{font-family:Marcellus,serif;letter-spacing:.24em}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:31}
.hd{position:sticky;top:env(safe-area-inset-top,0px);z-index:30;background:rgba(14,26,38,.88);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hd .in{display:flex;align-items:center;justify-content:space-between;gap:10px 24px;min-height:62px}
.logo{font-family:Marcellus,serif;font-size:22px;letter-spacing:.3em;text-decoration:none;white-space:nowrap}
.logo small{font-family:'Noto Serif KR',serif;font-size:13px;letter-spacing:0;color:var(--sub);margin-left:6px}
.hd nav{display:flex;gap:4px 22px;font:13px Marcellus,serif;letter-spacing:.18em;overflow-x:auto;scrollbar-width:none}
.hd nav a{text-decoration:none;padding:10px 0;white-space:nowrap;color:#C9D0D3}
.hd nav a:hover{color:var(--amb)}
.btn{display:inline-flex;align-items:center;gap:.5em;font:500 15px 'Noto Sans KR',sans-serif;border:1px solid var(--ink);color:var(--ink);background:none;padding:12px 22px;text-decoration:none;cursor:pointer;min-height:44px;white-space:nowrap}
.btn.amb{background:var(--amb);border-color:var(--amb);color:#0E1A26}
.btn:hover{background:var(--ink);color:#0E1A26;border-color:var(--ink)}
.hero{position:relative;min-height:min(94svh,980px);display:grid;place-items:center;text-align:center;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,38,.35),rgba(14,26,38,.1) 40%,rgba(14,26,38,.75))}
.hero .tx{position:relative;z-index:1;padding:80px 16px}
.hero h1{font-family:Marcellus,serif;font-size:clamp(56px,10vw,140px);letter-spacing:.24em;line-height:1;margin:14px 0 22px;padding-left:.24em}
.hero p.k{font-size:clamp(17px,1.9vw,22px)}
.hero p.e{font-family:Marcellus,serif;color:#D5DADC;margin-top:6px;letter-spacing:.06em}
.sec{padding-block:clamp(64px,9vw,128px)}
.lab{font:13px Marcellus,serif;letter-spacing:.3em;color:var(--amb)}
.h2{font-size:clamp(28px,3.6vw,44px);line-height:1.4;margin-top:12px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,6vw,96px);align-items:center}
.ph{position:relative;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover}
.muted{color:var(--sub)}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:32px;border-top:1px solid var(--line);padding-top:22px}
.stats b{font-family:Marcellus,serif;font-weight:400;font-size:clamp(32px,4vw,48px);color:var(--amb);display:block;line-height:1.1}
.stats span{font:14px 'Noto Sans KR',sans-serif;color:var(--sub)}
.gal{display:flex;gap:0;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;padding-bottom:6px;scrollbar-width:none}
.gal::-webkit-scrollbar{display:none}
.gal figure{flex:0 0 100%;margin:0;scroll-snap-align:start;scroll-snap-stop:always}
.gal .ph{aspect-ratio:3/2}
.gal figcaption{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;padding-top:12px}
.gal figcaption b{font:13px Marcellus,serif;letter-spacing:.2em;color:var(--amb);white-space:nowrap}
.gal figcaption span{color:#C9D0D3}
.gnav{display:flex;align-items:center;gap:8px;margin-top:18px}
.gnav button{font:inherit;width:48px;height:48px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer;font-size:18px}
.gnav span{font:14px Marcellus,serif;letter-spacing:.2em;color:var(--sub);margin-left:8px}
.thumbs{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:6px;margin-top:16px}
.thumbs button{padding:0;border:2px solid transparent;background:none;cursor:pointer;aspect-ratio:1;overflow:hidden;opacity:.55}
.thumbs button[aria-current=true]{border-color:var(--ink);opacity:1}
.thumbs img{width:100%;height:100%;object-fit:cover}
.villas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:40px}
.vl{border:1px solid var(--line);display:flex;flex-direction:column;background:#0D1418}
.vl .ph{aspect-ratio:3/2}
.vl .bd{padding:22px;display:flex;flex-direction:column;gap:8px;flex:1}
.vl h3{font-family:Marcellus,serif;font-size:28px;letter-spacing:.04em}
.vl .cap{font:14px 'Noto Sans KR',sans-serif;color:var(--sub)}
.vl .ft{font-size:15px;color:var(--amb)}
.vl .parts{font:14px/1.7 'Noto Sans KR',sans-serif;color:#C9D0D3;border-top:1px solid var(--line);padding-top:12px;margin-top:4px}
.vl .row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:auto;padding-top:14px;flex-wrap:wrap}
.vl .pr{font:700 18px 'Noto Sans KR',sans-serif;white-space:nowrap}
.cream{background:var(--cream);color:var(--cink)}
.cream .lab{color:#8A7350}
.cream .muted{color:#5E6A6F}
.am{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:36px;border-top:1px solid var(--cline)}
.am div{display:flex;gap:16px;align-items:flex-start;padding:22px 18px 22px 0;border-bottom:1px solid var(--cline)}
.ic{width:42px;height:42px;flex:none;color:#8A7350}
.am b{display:block;font-weight:600;font-size:17px}
.am span{font:14px 'Noto Sans KR',sans-serif;color:#5E6A6F}
.gd{width:100%;border-collapse:collapse;font:15px 'Noto Sans KR',sans-serif}
.gd th,.gd td{text-align:left;padding:16px 8px;border-bottom:1px solid var(--line);vertical-align:top}
.gd th{font-weight:500;color:var(--sub);width:30%;white-space:nowrap}
.map{border:1px solid var(--line);overflow:hidden;margin-top:28px}
.addr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 40px;margin-top:22px;font:15px 'Noto Sans KR',sans-serif}
.book{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(24px,5vw,72px)}
.rooms label{display:flex;justify-content:space-between;gap:12px;align-items:center;border:1px solid var(--line);padding:16px 18px;cursor:pointer;margin-bottom:10px}
.rooms input{position:absolute;opacity:0}
.rooms label:has(input:checked){border-color:var(--ink);background:var(--ink);color:#0E1A26}
.rooms label:has(input:focus-visible){outline:2px solid var(--amb);outline-offset:2px}
.rooms b{font-family:Marcellus,serif;font-weight:400;font-size:20px}
.rooms span{font:14px 'Noto Sans KR',sans-serif}
.step{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding:14px 0;font:15px 'Noto Sans KR',sans-serif}
.step div{display:flex;align-items:center;gap:6px}
.step button{width:44px;height:44px;border:1px solid var(--line);background:none;color:var(--ink);font-size:18px;cursor:pointer}
.step output{min-width:4ch;text-align:center}
.sum{background:#132233;border:1px solid var(--line);padding:28px;display:flex;flex-direction:column;gap:10px;align-self:start}
.sum h3{font-family:Marcellus,serif;font-size:30px}
.sum .tt{font:700 28px 'Noto Sans KR',sans-serif}
.sum small{color:var(--sub);font:13px 'Noto Sans KR',sans-serif}
.ok{color:var(--amb);font:15px 'Noto Sans KR',sans-serif;min-height:1.5em}
.ft-site{border-top:1px solid var(--line);padding-block:44px calc(96px + env(safe-area-inset-bottom,0px));font:14px 'Noto Sans KR',sans-serif;color:var(--sub)}
.ft-site .in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px 40px}
.ft-site .logo{color:var(--ink)}
.ft-site nav{display:flex;flex-direction:column;gap:4px}
.ft-site nav a{text-decoration:none}
.ft-site .n{grid-column:1/-1;border-top:1px solid var(--line);padding-top:16px;font-size:13px}
.mbar{display:none}
.perk{display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:center;margin-top:22px;font:14px 'Noto Sans KR',sans-serif;color:#ECE8DF}
.perk b{color:var(--amb);font-weight:500;letter-spacing:.04em}
.perk span{border:1px solid rgba(236,232,223,.35);padding:6px 12px;white-space:nowrap}
.cmp-top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px 32px;margin-bottom:22px}
.cmp-ask{display:flex;align-items:center;gap:10px;font:15px 'Noto Sans KR',sans-serif}
.cmp-ask div{display:flex;align-items:center;gap:6px}
.cmp-ask button{width:44px;height:44px;border:1px solid var(--line);background:none;color:var(--ink);font-size:18px;cursor:pointer}
.cmp-ask output{min-width:3.5ch;text-align:center}
.cmp{width:100%;border-collapse:collapse;font:15px 'Noto Sans KR',sans-serif;min-width:760px}
.cmp th,.cmp td{text-align:left;padding:16px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.cmp thead th{font-weight:500;color:var(--sub);font-size:14px}
.cmp tbody th{font:400 22px Marcellus,serif;white-space:nowrap}
.cmp tr.fit{background:#132233}
.cmp tr.best{background:#1B2B3E;box-shadow:inset 3px 0 0 var(--amb)}
.cmp tr.no td,.cmp tr.no th{color:#5D6A70}
.cmp .tag{display:inline-block;font:12px 'Noto Sans KR',sans-serif;color:#0E1A26;background:var(--amb);padding:2px 8px;margin-left:8px;vertical-align:middle;letter-spacing:0}
.cmp .pick{font:14px 'Noto Sans KR',sans-serif;color:var(--ink);background:none;border:1px solid var(--line);padding:9px 14px;cursor:pointer;white-space:nowrap}
.cmp tr.best .pick{background:var(--amb);border-color:var(--amb);color:#0E1A26}
.cmp-note{margin-top:12px;font:14px 'Noto Sans KR',sans-serif;color:var(--sub)}
.faq{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:clamp(28px,6vw,96px);align-items:start}
.faq details{border-bottom:1px solid var(--cline)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:20px 0;font-size:17px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font:300 24px/1 'Noto Sans KR',sans-serif;color:#8A7350}
.faq details[open] summary::after{content:"−"}
.faq details p{padding:0 0 20px;font:15px/1.8 'Noto Sans KR',sans-serif;color:#46535A}
.kk{display:inline-flex;align-items:center;gap:8px;background:#F4F0E8;color:#0E1A26;border:1px solid #D8C3A0;font:600 15px 'Noto Sans KR',sans-serif;padding:13px 20px;text-decoration:none;cursor:pointer;margin-top:24px}
.kk svg{width:20px;height:20px}
.kk-float{position:fixed;right:max(20px,env(safe-area-inset-right,0px));bottom:calc(24px + env(safe-area-inset-bottom,0px));z-index:29;margin:0;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.kk-msg{position:fixed;right:max(20px,env(safe-area-inset-right,0px));bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:29;max-width:300px;background:#ECE8DF;color:#0E1A26;font:14px 'Noto Sans KR',sans-serif;padding:12px 14px}
.dates{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-bottom:6px}
.dates label{display:flex;flex-direction:column;gap:6px;font:14px 'Noto Sans KR',sans-serif;color:var(--sub)}
.dates input{font:16px 'Noto Sans KR',sans-serif;color:var(--ink);background:#132233;border:1px solid var(--line);padding:12px;min-height:48px;color-scheme:dark}
.adds{display:flex;flex-direction:column;gap:10px;padding:14px 0;border-bottom:1px solid var(--line);font:15px 'Noto Sans KR',sans-serif}
.adds label{display:flex;gap:10px;align-items:center;cursor:pointer}
.adds input{width:20px;height:20px;accent-color:#D8C3A0}
.adds small{color:var(--sub)}
.lines{list-style:none;padding:0;margin:4px 0 0;font:15px 'Noto Sans KR',sans-serif}
.lines li{display:flex;justify-content:space-between;gap:12px;padding:6px 0;border-bottom:1px dashed var(--line)}
.lines li span:last-child{white-space:nowrap}
.err{color:#F0A08C;font:14px 'Noto Sans KR',sans-serif;min-height:1.4em}
@media(max-width:900px){.faq{grid-template-columns:minmax(0,1fr)}.kk-float{display:none}}
@media(max-width:600px){.cmp{min-width:0}.cmp thead{display:none}.cmp tr{display:grid;gap:6px;padding:16px 14px;border-bottom:1px solid var(--line)}.cmp th,.cmp td{border:0;padding:0}.cmp td[data-l]{display:flex;justify-content:space-between;gap:14px}.cmp td[data-l]::before{content:attr(data-l);color:var(--sub);white-space:nowrap}.cmp td[data-l]{text-align:right}.cmp .pick{width:100%;margin-top:6px;min-height:44px}.dates{grid-template-columns:minmax(0,1fr)}.kk-msg{bottom:calc(76px + env(safe-area-inset-bottom,0px));left:16px;right:16px;max-width:none}}
@media(max-width:900px){.two,.book{grid-template-columns:minmax(0,1fr)}.villas{grid-template-columns:minmax(0,1fr)}.am{grid-template-columns:repeat(2,minmax(0,1fr))}.thumbs{grid-template-columns:repeat(6,minmax(0,1fr))}.hd .cta{display:none}}
@media(max-width:600px){.am,.addr{grid-template-columns:minmax(0,1fr)}.ft-site .in{grid-template-columns:minmax(0,1fr)}.gd th{width:auto;white-space:normal}
 .hd .in{flex-direction:column;align-items:flex-start;gap:0;padding-block:6px}.hd nav{width:100%;gap:0}.hd nav a{margin-right:18px}
 .mbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:30;background:rgba(14,26,38,.96);border-top:1px solid var(--line);padding:10px max(16px,env(safe-area-inset-left,0px)) calc(10px + env(safe-area-inset-bottom,0px));justify-content:space-between;align-items:center;gap:12px;font:14px 'Noto Sans KR',sans-serif}}
"""

SPACES = [('r14_exterior_aerial', 'EXTERIOR', '외관 전경', '현무암 돌담 안에 낮게 앉은 독채 세 동, 그 앞은 바로 바다.'),
          ('r15_entrance_stonewall', 'ENTRANCE', '돌담 입구', '현무암 돌담 사이로 난 입구에서 머무는 시간이 시작됩니다.'),
          ('r16_living_poolview', 'LIVING', '거실', '통창 너머로 풀과 수평선이 한 번에 보이는 거실.'),
          ('r17_kitchen_dining', 'DINING', '주방 · 다이닝', '바다를 보며 차리는 아침과 저녁.'),
          ('r13_bedroom', 'BEDROOM 1', '침실 1 · 바다', '눈을 뜨면 가장 먼저 바다가 보이는 침대.'),
          ('r18_bedroom_garden', 'BEDROOM 2', '침실 2 · 정원', '정원 쪽으로 열린 조용한 두 번째 침실.'),
          ('r12_bathtub', 'BATH', '통창 욕조', '욕조 너머로 파도가 보이는 바스룸.'),
          ('r11_jacuzzi', 'JACUZZI', '노천 자쿠지', '따뜻한 물에 몸을 담그고 바다만 바라보는 시간.'),
          ('r10_private_pool', 'POOL', '프라이빗 온수풀', '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.'),
          ('r19_rooftop_sunset', 'ROOFTOP', '루프탑 데크', '해 질 녘, 지붕 위에서 보는 바다.'),
          ('r20_garden_bbq', 'GARDEN', '정원 · 바비큐 마당', '돌담 안 마당에서 피우는 저녁 불.'),
          ('r21_night_exterior', 'NIGHT', '밤의 라녹', '불을 낮추면 파도 소리만 남는 밤.')]

ROOMS = [
    dict(key='horizon', ph='r22_villa_horizon', parts='침실 1 (킹) · 거실 겸 다이닝 · 욕실 1 · 통창 욕조 · 오션뷰 노천 자쿠지 · 테라스',
         inside=[('r11_jacuzzi', 'JACUZZI', '오션뷰 자쿠지', '따뜻한 물에 몸을 담그고 바다만 바라보는 시간.'),
                 ('r12_bathtub', 'BATH', '통창 욕조', '욕조 너머로 파도가 보이는 바스룸.'),
                 ('r13_bedroom', 'BEDROOM', '침실', '눈을 뜨면 가장 먼저 바다가 보이는 침대.'),
                 ('r16_living_poolview', 'LIVING', '거실 겸 다이닝', '통창 너머로 수평선이 보이는 거실.')]),
    dict(key='tide', ph='r23_villa_tide', parts='침실 2 (퀸 2) · 거실 · 아일랜드 주방 · 욕실 2 · 야외 온수 풀 · 노천탕 · 루프탑 데크',
         inside=[('r10_private_pool', 'PRIVATE POOL', '프라이빗 온수풀', '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.'),
                 ('r19_rooftop_sunset', 'ROOFTOP', '루프탑 데크', '해 질 녘, 지붕 위에서 보는 바다.'),
                 ('r17_kitchen_dining', 'KITCHEN', '아일랜드 주방', '바다를 보며 차리는 아침과 저녁.'),
                 ('r13_bedroom', 'BEDROOM', '침실 2 (퀸 2)', '눈을 뜨면 가장 먼저 바다가 보이는 침대.')]),
    dict(key='salt', ph='r24_villa_salt', parts='본채 침실 2 · 별채 침실 1 · 거실 · 다이닝 · 주방 · 욕실 3 · 온수 풀 · 노천탕 · 바비큐 마당 · 화로',
         inside=[('r10_private_pool', 'PRIVATE POOL', '온수 풀', '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.'),
                 ('r20_garden_bbq', 'GARDEN', '바비큐 마당 · 화로', '돌담 안 마당에서 피우는 저녁 불.'),
                 ('r18_bedroom_garden', 'ANNEX', '별채 침실', '정원 쪽으로 열린 조용한 별채.'),
                 ('r17_kitchen_dining', 'DINING', '다이닝 · 주방', '여럿이 둘러앉는 긴 식탁.')]),
]
for r, f in zip(ROOMS, RF['rooms']):
    r.update(f)


KAKAO_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0E1A26" d="M12 3C6.5 3 2 6.5 2 10.8c0 2.8 1.9 5.2 4.7 6.6l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.5.1 5.5 0 10-3.5 10-7.9S17.5 3 12 3z"/></svg>')
# The real channel address is not decided yet ([KAKAO CHANNEL URL]); the button explains that instead of opening a link.
KAKAO_FLOAT = ('<button type="button" class="kk kk-float" data-kakao aria-label="카카오톡 채널로 상담하기">' + KAKAO_SVG + '카카오톡 상담</button>'
               '<p class="kk-msg" id="kkmsg" role="status" hidden></p>'
               '<script>{const m=document.getElementById("kkmsg");document.querySelectorAll("[data-kakao]").forEach(b=>b.onclick=()=>{'
               'm.textContent="카카오톡 채널 [KAKAO CHANNEL URL]로 연결돼요. 포트폴리오용 가상 숙소라 실제 상담은 열리지 않아요.";m.hidden=false;'
               'clearTimeout(m._t);m._t=setTimeout(()=>m.hidden=true,4000);});}</script>')


def header(home=True):
    p = '' if home else 'index.html'
    return ('<header class="hd g"><div class="in"><a class="logo" href="index.html">RANOK<small>라녹</small></a>'
            '<nav aria-label="메뉴"><a href="%s#about">ABOUT</a><a href="%s#space">SPACE</a><a href="villa.html">VILLAS</a><a href="%s#amenity">AMENITY</a>'
            '<a href="%s#guide">GUIDE</a><a href="%s#faq">FAQ</a><a href="%s#location">LOCATION</a><a href="../cards/ranok.html">카드뉴스</a></nav>'
            '<a class="btn amb cta" href="%s#reserve">예약하기</a></div></header>') % (p, p, p, p, p, p, p)


def footer():
    return ('<footer class="ft-site g"><div class="in"><div><a class="logo" href="index.html">RANOK<small>라녹</small></a>'
            '<p style="margin-top:10px">주소 %s<br>문의 %s</p><p style="margin-top:8px;font-family:Marcellus,serif;letter-spacing:.06em">Let your days flow with the sea.</p></div>'
            '<nav aria-label="바닥 메뉴"><a href="index.html#space">공간</a><a href="villa.html">객실</a><a href="index.html#guide">이용 안내</a><a href="index.html#reserve">예약</a><a href="../index.html">포트폴리오 홈</a></nav>'
            '<p class="n">%s</p></div></footer>' + KAKAO_FLOAT) % (RF['address'], RF['tel'], NOTICE_RANOK)


def ranok_map():
    import rbuild
    return rbuild.real_map()


def home():
    gal = ''.join('<figure id="sp%d"><div class="ph">%s</div><figcaption><b>%02d · %s</b><span>%s — %s</span></figcaption></figure>' % (
        i, img('ranok', ph, ko, sizes='(min-width:1200px) 920px, 80vw'), i + 1, en, ko, d) for i, (ph, en, ko, d) in enumerate(SPACES))
    thumbs = ''.join('<button type="button" data-i="%d" aria-label="%s"%s><img src="%s-s.jpg" alt="" loading="lazy"></button>' % (
        i, ko, ' aria-current="true"' if i == 0 else '', img_file('ranok', ph)) for i, (ph, en, ko, d) in enumerate(SPACES))
    villas = ''.join(('<article class="vl"><div class="ph">%s</div><div class="bd"><h3>%s</h3><p class="cap">%s · %s</p><p class="ft">%s</p>'
                      '<p class="parts">%s</p><div class="row"><span class="pr">%s</span><a class="btn" href="villa.html#%s">객실 보기 →</a></div></div></article>') % (
        img('ranok', r['ph'], r['name'], sizes='(min-width:900px) 400px, 92vw'), r['name'], r['size'], r['cap'], r['feat'], r['parts'], r['price'], r['key'])
        for r in ROOMS)
    am = [('pool', '사계절 온수 풀', '연중 운영, 수온 약 30°C'), ('jacuzzi', '노천 자쿠지', '무료 · 입실 2일 전 신청'),
          ('basket', '브런치 바구니', '무료 · 체크인 2일 전 신청'), ('kitchen', '주방', '인덕션 · 오븐 · 식기 일체'),
          ('bbq', '바비큐 · 화로', 'Salt House 마당'), ('parking', '전용 주차', '독채별 1–2대')]
    ams = ''.join('<div>%s<p><b>%s</b><span>%s</span></p></div>' % (icon(k), a, b) for k, a, b in am)
    guide = [('체크인 · 체크아웃', '%s · %s' % (RF['checkin'], RF['checkout'])), ('기준 · 최대 인원', '객실별 상이 (객실 안내 참고) · 영유아 포함 · 기준 초과 1인 1박 %s원' % format(RF['extra_guest'], ',')),
             ('수영장 · 자쿠지', '풀은 07:00–22:00 · 자쿠지는 입실 2일 전 신청'), ('브런치', RF['breakfast']),
             ('반려동물', '동반 불가'), ('흡연', '전 구역 금연 (실외 포함)')]
    rooms_in = ''.join('<label><input type="radio" name="room" id="rm-%s" value="%d"%s><b>%s</b><span>%s</span></label>' % (
        r['key'], i, ' checked' if i == 0 else '', r['name'], r['cap']) for i, r in enumerate(ROOMS))
    body = (header() + '<main id="top">'
            '<section class="hero">%s<div class="tx"><p class="mar" style="font-size:13px;color:#D5DADC">JEJU · OCEANFRONT PRIVATE POOL VILLA</p>'
            '<h1>RANOK</h1><p class="k">바다 바로 앞, 돌담 안의 독채 세 동.</p><p class="e">Sea air. Open horizon. Nowhere to be.</p>'
            '<p class="e" style="font-family:\'Noto Serif KR\';font-size:15px;color:#C9D0D3">바다향. 탁 트인 수평선. 서둘러 갈 곳은 없어요.</p>'
            '<div style="margin-top:30px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn amb" href="#reserve">객실 예약 →</a><a class="btn" href="#compare">독채 비교하기</a></div>'
            '<p class="perk"><b>홈페이지 직접 예약 혜택</b><span>노천 자쿠지 무료</span><span>브런치 바구니 무료</span></p></div></section>'
            '<section class="sec g" id="about"><div class="in two"><div><p class="lab">ABOUT</p><h2 class="h2">돌담 안의 세 채,<br>창은 모두 수평선을<br>향해 있어요.</h2>'
            '<p class="muted" style="margin-top:20px;max-width:50ch">라녹(RANOK)은 \'아침\'이라는 뜻입니다. 서귀포 남원 바닷가, 현무암 돌담으로 둘러싼 대지에 독채 세 동을 낮게 앉혔습니다. '
            '노출 콘크리트와 삼나무, 석회 미장으로 꾸밈을 덜어내고, 모든 방의 창을 수평선에 맞췄습니다.</p>'
            '<div class="stats"><p><b>3</b><span>독채 · 동</span></p><p><b>12</b><span>공간 · 사진 갤러리</span></p><p><b>%s</b><span>체크인 · %s 체크아웃</span></p></div></div>'
            '<div class="ph" style="aspect-ratio:4/5">%s</div></div></section>'
            '<section class="sec g" id="space" style="padding-top:0"><div class="in"><p class="lab">SPACE</p><h2 class="h2" style="margin-bottom:28px">공간 둘러보기</h2>'
            '<div class="gal" id="gal" tabindex="0" aria-label="공간 사진 넘기기">%s</div>'
            '<div class="gnav"><button type="button" id="gp" aria-label="이전 사진">‹</button><button type="button" id="gn" aria-label="다음 사진">›</button><span id="gi">01 / 12</span></div>'
            '<div class="thumbs" role="group" aria-label="공간 바로 가기">%s</div></div></section>'
            '<section class="sec g" id="villas" style="background:#0A131D"><div class="in"><p class="lab">VILLAS</p><h2 class="h2">독채 세 동</h2>'
            '<p class="muted" style="margin-top:10px">모든 객실에서 수평선이 보입니다. 방마다 다른 방식으로 바다를 들입니다.</p><div class="villas">%s</div></div></section>'
            '__COMPARE__'
            '<section class="sec g cream" id="amenity"><div class="in"><p class="lab">AMENITY</p><h2 class="h2">머무는 동안<br>쓸 수 있는 것들</h2><div class="am">%s</div></div></section>'
            '<section class="sec g" id="guide"><div class="in two" style="align-items:start"><div><p class="lab">GUIDE</p><h2 class="h2">이용 안내</h2>'
            '<p class="muted" style="margin-top:14px">%s</p></div><div class="scroll"><table class="gd"><tbody>%s</tbody></table></div></div></section>'
            '__FAQ__'
            '<section class="sec g" id="location" style="padding-top:0"><div class="in"><p class="lab">LOCATION</p><h2 class="h2">오시는 길</h2>'
            '<div class="map">%s</div><div class="addr"><p><b style="font-family:Marcellus,serif;font-weight:400;font-size:20px">RANOK</b> 라녹 · 가상 위치<br>%s</p>'
            '<p>제주국제공항 → 남조로(1118) 경유 차로 약 1시간<br>서귀포 시내 → 일주동로(1132) 약 25분<br>%s</p></div>'
            '<p class="muted" style="font:13px \'Noto Sans KR\',sans-serif;margin-top:12px">주변 지명과 도로 번호는 실제 기준이며, 라녹의 위치는 가상입니다.</p></div></section>'
            '<section class="sec g" id="reserve" style="background:#0A131D"><div class="in"><p class="lab">RESERVATION</p><h2 class="h2" style="margin-bottom:28px">바다 앞에서<br>하룻밤.</h2>'
            '<form class="book" id="bk" novalidate><div><div class="rooms" role="radiogroup" aria-label="객실">%s</div>'
            '<div class="dates"><label for="ci">체크인 (16:00부터)<input type="date" id="ci" required></label><label for="co">체크아웃 (11:00까지)<input type="date" id="co" required></label></div>'
            '<div class="step"><span>인원</span><div><button type="button" data-s="g" data-d="-1" aria-label="인원 줄이기">−</button><output id="gv">2명</output><button type="button" data-s="g" data-d="1" aria-label="인원 늘리기">+</button></div></div>'
            '<div class="adds"><label><input type="checkbox" id="ad-j" checked>노천 자쿠지 <small>무료 · 직접 예약 혜택</small></label><label><input type="checkbox" id="ad-b" checked>브런치 바구니 <small>무료 · 직접 예약 혜택</small></label></div></div>'
            '<div class="sum" aria-live="polite"><p class="lab">YOUR STAY</p><h3 id="sn">Horizon Room</h3><p id="sd" class="muted"></p>'
            '<ul class="lines" id="sl"></ul><p class="tt" id="st"></p>'
            '<small>비수기 주중 기준 요금이에요. 성수기·주말 요금은 카카오톡 채널로 안내해요.</small><p class="err" id="er"></p>'
            '<button class="btn amb" type="submit">예약하기</button><button class="kk" type="button" data-kakao style="margin-top:0;justify-content:center">' + KAKAO_SVG + '예약 전에 카카오톡으로 물어보기</button><p class="ok" id="ok"></p></div></form></div></section>'
            '</main>' + footer() +
            '<div class="mbar"><span id="mb">Horizon Room · 298,000원~</span><span style="display:flex;gap:8px"><button type="button" class="kk" data-kakao aria-label="카카오톡 채널로 상담하기" style="margin:0;padding:12px">__KK__</button><a class="btn amb" href="#reserve">예약하기</a></span></div>') % (
        img('ranok', 'r00_main_bluehour', '블루아워의 라녹 전경', eager=True), RF['checkin'], RF['checkout'],
        img('ranok', 'r15_entrance_stonewall', '현무암 돌담 입구', sizes='(min-width:900px) 560px, 92vw'),
        gal, thumbs, villas, ams, RF['pool'], ''.join('<tr><th>%s</th><td>%s</td></tr>' % g for g in guide),
        ranok_map(), RF['address'], RF['parking'], rooms_in)
    BASE = {'horizon': 2, 'tide': 4, 'salt': 4}
    rows = ''.join(('<tr data-k="%d"><th scope="row">%s<span class="tag" hidden>추천</span></th><td data-l="인원">%s</td><td data-l="구성">%s</td><td data-l="물놀이 · 바깥 공간">%s</td><td data-l="요금">%s</td>'
                    '<td><button type="button" class="pick" data-pick="%d">이 독채로 예약</button></td></tr>') % (
        i, r['name'], r['cap'], r['size'], r['feat'], r['price'], i) for i, r in enumerate(ROOMS))
    compare = ('<section class="sec g" id="compare" style="padding-top:0;background:#0A131D"><div class="in"><div class="cmp-top"><div><p class="lab">COMPARE</p>'
               '<h2 class="h2">독채 한눈에 비교하기</h2><p class="muted" style="margin-top:10px">몇 명이 오시는지 알려 주시면 맞는 독채를 골라 드려요.</p></div>'
               '<div class="cmp-ask"><span>오시는 인원</span><div><button type="button" data-c="-1" aria-label="인원 줄이기">−</button><output id="cv">2명</output>'
               '<button type="button" data-c="1" aria-label="인원 늘리기">+</button></div></div></div>'
               '<div class="scroll"><table class="cmp"><thead><tr><th>독채</th><th>인원</th><th>구성</th><th>물놀이 · 바깥 공간</th><th>요금</th><th></th></tr></thead>'
               '<tbody>' + rows + '</tbody></table></div><p class="cmp-note" id="cn"></p></div></section>')
    qa = [('체크인 · 체크아웃 시간이 궁금해요.', '체크인은 %s부터, 체크아웃은 %s까지예요.' % (RF['checkin'], RF['checkout'])),
          ('독채마다 몇 명까지 묵을 수 있나요?', ' · '.join('%s %s' % (r['name'], r['cap']) for r in ROOMS) + '. 영유아도 인원에 포함되고, 기준 인원을 넘으면 1인 1박 %s원이 더해져요.' % format(RF['extra_guest'], ',')),
          ('수영장과 자쿠지는 언제 쓸 수 있나요?', '사계절 온수 풀은 07:00–22:00에 쓸 수 있어요. 노천 자쿠지는 무료이고, 입실 2일 전까지 신청해 주세요.'),
          ('브런치는 어떻게 받나요?', RF['breakfast'] + '이에요. 예약할 때 함께 신청할 수 있어요.'),
          ('반려동물과 함께 갈 수 있나요?', '죄송하지만 반려동물은 동반할 수 없어요.'),
          ('주차는 할 수 있나요?', '독채마다 전용 주차 공간이 있어요.'),
          ('제주공항에서 얼마나 걸리나요?', '남조로(1118)를 지나 차로 약 1시간이에요.'),
          ('흡연할 수 있는 곳이 있나요?', '실외를 포함해 전 구역 금연이에요.')]
    faq = ('<section class="sec g cream" id="faq"><div class="in faq"><div><p class="lab">FAQ</p><h2 class="h2">자주 묻는 질문</h2>'
           '<p class="muted" style="margin-top:14px">여기 없는 내용은 카카오톡 채널로 바로 물어보세요.</p>'
           '<button type="button" class="kk" data-kakao>' + KAKAO_SVG + '카카오톡 채널 상담</button></div><div>'
           + ''.join('<details><summary>%s</summary><p>%s</p></details>' % qa_ for qa_ in qa) + '</div></div></section>')
    body = body.replace('__COMPARE__', compare).replace('__FAQ__', faq).replace('__KK__', KAKAO_SVG)
    data = json.dumps([dict(name=r['name'], cap=r['cap'], rate=r['rate'], max=r['max'], base=BASE[r['key']]) for r in ROOMS], ensure_ascii=False)
    extra = RF['extra_guest']
    js = """
const R = %s;
const EX = %d;
const gal = document.getElementById('gal'), figs = [...gal.children], gi = document.getElementById('gi'), th = [...document.querySelectorAll('.thumbs button')];
let gx = 0;
const gto = n => { gx = (n + figs.length) %% figs.length; gal.scrollTo({left: figs[gx].offsetLeft - gal.offsetLeft, behavior: 'smooth'}); };
const gio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { gx = figs.indexOf(e.target); gi.textContent = String(gx + 1).padStart(2, '0') + ' / ' + figs.length; th.forEach((b, i) => b.setAttribute('aria-current', i === gx)); } }), {root: gal, threshold: .6});
figs.forEach(f => gio.observe(f));
document.getElementById('gp').onclick = () => gto(gx - 1);
document.getElementById('gn').onclick = () => gto(gx + 1);
th.forEach(b => b.onclick = () => gto(+b.dataset.i));
gal.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') { e.preventDefault(); gto(gx - 1); } if (e.key === 'ArrowRight') { e.preventDefault(); gto(gx + 1); } });
let room = 0, guests = 2, people = 2;
const won = n => n.toLocaleString('ko-KR') + '원';
const $ = id => document.getElementById(id);
const ymd = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const day = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const today = new Date(); today.setHours(0, 0, 0, 0);
const plus = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
const ci = $('ci'), co = $('co');
ci.min = ymd(today); ci.value = ymd(plus(today, 14)); co.value = ymd(plus(today, 15)); co.min = ymd(plus(day(ci.value), 1));
const nightsOf = () => (ci.value && co.value) ? Math.round((day(co.value) - day(ci.value)) / 864e5) : 0;
const draw = () => { const r = R[room]; guests = Math.min(guests, r.max); const n = nightsOf();
  $('gv').textContent = guests + '명'; $('sn').textContent = r.name;
  $('sd').textContent = (n > 0 ? ci.value.replaceAll('-', '.') + ' → ' + co.value.replaceAll('-', '.') + ' · ' + n + '박' : '날짜를 골라 주세요') + ' · ' + guests + '명';
  const li = [[r.name + ' × ' + Math.max(n, 0) + '박', won(r.rate * Math.max(n, 0))]];
  const ex = Math.max(guests - r.base, 0) * EX * Math.max(n, 0);
  if (guests > r.base) li.push(['기준 인원 초과 ' + (guests - r.base) + '명 × ' + Math.max(n, 0) + '박', won(ex)]);
  if ($('ad-j').checked) li.push(['노천 자쿠지', '무료']);
  if ($('ad-b').checked) li.push(['브런치 바구니', '무료']);
  $('sl').innerHTML = ''; li.forEach(([a, b]) => { const e = document.createElement('li'); e.append(Object.assign(document.createElement('span'), {textContent: a}), Object.assign(document.createElement('span'), {textContent: b})); $('sl').append(e); });
  $('st').textContent = '합계 ' + won(r.rate * Math.max(n, 0) + ex);
  $('mb').textContent = r.name + ' · ' + won(r.rate) + '~'; $('ok').textContent = ''; $('er').textContent = ''; };
const setRoom = i => { room = i; document.querySelectorAll('input[name=room]')[i].checked = true; draw(); };
document.querySelectorAll('input[name=room]').forEach(i => i.addEventListener('change', () => setRoom(+i.value)));
ci.addEventListener('change', () => { if (!ci.value) return; co.min = ymd(plus(day(ci.value), 1)); if (!co.value || day(co.value) <= day(ci.value)) co.value = ymd(plus(day(ci.value), 1)); draw(); });
co.addEventListener('change', draw); $('ad-j').onchange = draw; $('ad-b').onchange = draw;
document.querySelectorAll('[data-s]').forEach(b => b.onclick = () => { guests = Math.max(1, Math.min(R[room].max, guests + +b.dataset.d)); draw(); });
$('bk').addEventListener('submit', e => { e.preventDefault(); const n = nightsOf();
  if (!ci.value || !co.value || n < 1) { $('er').textContent = '체크인과 체크아웃 날짜를 다시 골라 주세요.'; return; }
  if (day(ci.value) < today) { $('er').textContent = '지난 날짜는 예약할 수 없어요.'; return; }
  $('ok').textContent = R[room].name + ' ' + n + '박 ' + guests + '명 예약이 완료됐어요. (포트폴리오용 가상 숙소라 실제 예약은 되지 않아요)'; });
const fit = () => { const b = R.findIndex(r => people <= r.max);
  [...document.querySelectorAll('.cmp tbody tr')].forEach((tr, i) => { const ok = people <= R[i].max; tr.classList.toggle('fit', ok); tr.classList.toggle('no', !ok); tr.classList.toggle('best', i === b); tr.querySelector('.tag').hidden = i !== b; });
  $('cv').textContent = people + '명';
  $('cn').textContent = b >= 0 ? people + '명이라면 이 독채를 추천해요: ' + R[b].name + ' (' + R[b].cap + ')' : '';
};
document.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { people = Math.max(1, Math.min(6, people + +b.dataset.c)); fit(); });
document.querySelectorAll('[data-pick]').forEach(b => b.onclick = () => { guests = Math.min(people, R[+b.dataset.pick].max); setRoom(+b.dataset.pick); document.getElementById('reserve').scrollIntoView({behavior: 'smooth'}); });
fit();
const pick = location.hash.match(/^#(horizon|tide|salt)$/);
draw();
""" % (data, extra)
    doc('ranok/index.html', 'RANOK 라녹 — 제주 오션뷰 프라이빗 풀빌라', '서귀포 남원 바닷가, 돌담 안의 오션뷰 독채 세 동 (포트폴리오용 가상 숙소).',
        FONTS, CSS + '.scroll{overflow-x:auto}', body, js, scheme='dark', theme='#0E1A26', icon='logo.svg')


VCSS = """
.vh{position:relative;min-height:min(88svh,900px);display:grid;align-items:end;overflow:hidden}
.vh>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vh::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,38,.2),rgba(14,26,38,.85))}
.vh .in{position:relative;z-index:1;width:100%;padding-block:64px 48px}
.vh h1{font-family:Marcellus,serif;font-size:clamp(48px,7vw,104px);letter-spacing:.04em;line-height:1.05;margin-top:12px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-top:22px}
.tabs a{font:14px Marcellus,serif;letter-spacing:.12em;border:1px solid rgba(236,232,223,.5);padding:10px 16px;text-decoration:none;white-space:nowrap}
.tabs a[aria-current=true]{background:var(--ink);color:#0E1A26;border-color:var(--ink)}
.pi{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);border:1px solid var(--line)}
.pi dl{display:grid;grid-template-columns:auto 1fr;gap:0;margin:0;padding:12px 28px}
.pi dt,.pi dd{padding:14px 0;border-bottom:1px solid var(--line);margin:0;font:15px 'Noto Sans KR',sans-serif}
.pi dt{color:var(--sub);padding-right:24px;white-space:nowrap}
.pi .price{background:#132233;padding:32px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.pi .price b{font:700 36px 'Noto Sans KR',sans-serif}
.pi .price small{color:var(--sub);font:13px 'Noto Sans KR',sans-serif}
.inside{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:36px}
.inside .ph{aspect-ratio:3/4}
.inside b{display:block;font:13px Marcellus,serif;letter-spacing:.2em;color:var(--amb);margin-top:14px}
.inside h3{font-size:19px;margin-top:4px}
.inside p{font:14px 'Noto Sans KR',sans-serif;color:var(--sub);margin-top:4px}
.info{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:30px;border-top:1px solid var(--cline)}
.info div{display:flex;gap:14px;padding:20px 16px 20px 0;border-bottom:1px solid var(--cline)}
.info b{display:block;font-weight:600}
.info span{font:14px 'Noto Sans KR',sans-serif;color:#5E6A6F}
.closing{position:relative;min-height:560px;display:grid;place-items:center;text-align:center;overflow:hidden}
.closing>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.closing::after{content:"";position:absolute;inset:0;background:rgba(14,26,38,.45)}
.closing div{position:relative;z-index:1;padding:48px 16px}
.closing p.b{font-family:Marcellus,serif;font-size:clamp(36px,5.4vw,72px);line-height:1.2}
@media(max-width:900px){.pi{grid-template-columns:minmax(0,1fr)}.inside{grid-template-columns:repeat(2,minmax(0,1fr))}.info{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.info{grid-template-columns:minmax(0,1fr)}.pi dl{padding:6px 18px}}
"""


def villa():
    # every room's data is rendered once; the hash shows one
    secs = []
    for r in ROOMS:
        inside = ''.join('<div><div class="ph">%s</div><b>%s</b><h3>%s</h3><p>%s</p></div>' % (
            img('ranok', ph, ko, sizes='(min-width:900px) 300px, 45vw'), en, ko, d) for ph, en, ko, d in r['inside'])
        others = ''.join('<a class="btn" href="#%s">%s 보기 →</a>' % (o['key'], o['name']) for o in ROOMS if o is not r)
        secs.append(('<article class="room" data-room="%s"%s>'
                     '<section class="vh">%s<div class="in g"><div class="in" style="padding:0"><p class="lab">PRIVATE POOL VILLA · 프라이빗 풀빌라</p>'
                     '<h1>%s</h1><p style="font-size:18px;margin-top:8px">%s · %s</p><p class="mar" style="font-size:13px;color:#C9D0D3;margin-top:4px">HORIZON · TIDE · SALT · 체크인 %s · 체크아웃 %s</p>'
                     '<nav class="tabs" aria-label="객실 선택">%s</nav></div></div></section>'
                     '<section class="sec g"><div class="in"><p class="lab">PRODUCT INFO · 객실 정보</p><h2 class="h2" style="margin-bottom:24px">%s</h2>'
                     '<div class="pi"><dl><dt>정원</dt><dd>%s</dd><dt>구성</dt><dd>%s</dd><dt>특징</dt><dd>%s</dd><dt>객실 구성</dt><dd>%s</dd>'
                     '<dt>체크인 · 체크아웃</dt><dd>%s · %s</dd><dt>부대시설</dt><dd>%s</dd></dl>'
                     '<div class="price"><p class="lab">PRICE · 가격</p><b>%s원</b><small>1박 · 비수기 주중 기준</small><a class="btn amb" href="index.html#reserve">예약하기 →</a></div></div></div></section>'
                     '<section class="sec g" style="padding-top:0"><div class="in two"><div><p class="lab">01 — RANOK</p><h2 class="h2">\'아침\'이라는 뜻.<br>바다 위로 해가 뜨는 순간을 위해 지은 집.</h2></div>'
                     '<p class="muted">노출 콘크리트와 우드, 통창 하나.<br>꾸밈은 덜어내고, 빛과 바다가 인테리어를 대신합니다.</p></div></section>'
                     '<section class="sec g" style="padding-top:0"><div class="in"><p class="lab">02 — INSIDE THE VILLA</p><h2 class="h2">바다를 들인 네 개의 공간</h2><div class="inside">%s</div></div></section>'
                     '<section class="sec g" style="padding-top:0"><div class="in"><p class="lab">03 — OTHER VILLAS</p><h2 class="h2" style="margin-bottom:20px">다른 독채도 보기</h2>'
                     '<div style="display:flex;gap:10px;flex-wrap:wrap">%s</div></div></section></article>') % (
            r['key'], '' if r is ROOMS[0] else ' hidden', img('ranok', r['ph'], r['name'] + ' 외관', eager=r is ROOMS[0]),
            r['name'], r['size'], r['cap'], RF['checkin'], RF['checkout'],
            ''.join('<a href="#%s" aria-current="%s">%s</a>' % (o['key'], 'true' if o is r else 'false', o['name']) for o in ROOMS),
            r['name'], r['cap'], r['size'], r['feat'], r['parts'], RF['checkin'], RF['checkout'], RF['pool'], '{:,}'.format(r['rate']),
            inside, others))
    infos = [('sea', '전망', '전 객실 오션뷰'), ('clock', '체크인 · 체크아웃', '%s · %s' % (RF['checkin'], RF['checkout'])),
             ('basket', '조식', RF['breakfast']), ('pool', '풀 · 자쿠지', RF['pool']),
             ('pet', '반려동물', '불가'), ('parking', '주차', RF['parking'])]
    body = (header(False) + '<main id="top">' + ''.join(secs) +
            '<section class="sec g cream"><div class="in"><p class="lab">INFORMATION</p><h2 class="h2">숙소 정보</h2><div class="info">%s</div>'
            '<p class="muted" style="font:13px \'Noto Sans KR\',sans-serif;margin-top:16px">%s</p></div></section>'
            '<section class="closing">%s<div><p class="b">Let your days<br>flow with the sea.</p><p style="margin-top:12px">당신의 하루가 바다와 함께 흐르도록.</p>'
            '<p style="margin-top:26px"><a class="btn amb" href="index.html#reserve">예약하기 →</a></p></div></section></main>' + footer()) % (
        ''.join('<div>%s<p><b>%s</b><span>%s</span></p></div>' % (icon(k), a, b) for k, a, b in infos), NOTICE_RANOK,
        img('ranok', 'r03_1700_bluehour', '블루아워의 바다'))
    js = """
const rooms = [...document.querySelectorAll('.room')];
const show = () => { const m = location.hash.match(/^#(horizon|tide|salt)$/); const k = m ? m[1] : 'horizon';
  rooms.forEach(r => { r.hidden = r.dataset.room !== k; }); };
addEventListener('hashchange', () => { show(); scrollTo(0, 0); });
show();
"""
    doc('ranok/villa.html', '객실 — RANOK 라녹', 'Horizon Room · Tide Suite · Salt House, 라녹의 오션뷰 독채 세 동 (포트폴리오용 가상 숙소).',
        FONTS, CSS + VCSS + '.scroll{overflow-x:auto}', body, js, scheme='dark', theme='#0E1A26', icon='logo.svg')


def build():
    svg_file('ranok/logo.svg', LOGO)
    home(); villa()


if __name__ == '__main__':
    build()
