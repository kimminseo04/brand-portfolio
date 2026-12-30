"""MUON 無溫 responsive website: web/muon/index.html (home, from the landing) and web/muon/slow-supper.html
(product page, from the SLOW SUPPER detail page, with a live set builder)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import doc, img, NOTICE_MUON, svg_file, ASSETS
from facts import MUON as MF

FONTS = 'family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Noto+Serif+KR:wght@300;400;600&family=Noto+Sans+KR:wght@400;500;700'

LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="32" fill="#8C4F2C"/>'
        '<text x="32" y="41" text-anchor="middle" font-family="serif" font-size="24" fill="#F3EDE3">無溫</text></svg>')

CSS = """
/* VOICE everyday-quiet: a ceramic studio's catalogue
   IDEA a wabi-sabi catalogue page: huge thin wordmark, still lifes, numbered /01 chapters
   PICTURE the still-life photographs, large and calm
   COLOUR stone #E7E3DB ground, ink #2A2825, one copper #8C4F2C; dark #1E1B18 only for evening bands
   TYPE Cormorant Garamond 300 + Noto Serif KR, Noto Sans KR for small info
   LAYOUT laptop: wordmark across, photo band, 3-up collection; phone: one column, photo first */
:root{--bg:#E7E3DB;--ink:#2A2825;--cop:#8C4F2C;--mute:#6E6860;--line:#CFC8BC;--card:#EFEBE4;--dark:#1E1B18;color-scheme:light}
body{background:var(--bg);color:var(--ink);font:16px/1.75 'Noto Serif KR',serif}
h1,h2,h3,p{margin:0;font-weight:400}
.bar{background:var(--cop);color:#F3EDE3;text-align:center;font:500 13px/1.4 'Noto Sans KR',sans-serif;letter-spacing:.12em;padding:10px 16px;padding-top:calc(10px + env(safe-area-inset-top,0px))}
.bar b{font-weight:700;margin-right:10px}
.hd{position:sticky;top:0;z-index:20;background:rgba(231,227,219,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hd .in{display:flex;justify-content:space-between;align-items:center;gap:10px 24px;min-height:58px;flex-wrap:wrap;padding-block:6px}
.logo{font-family:'Cormorant Garamond',serif;font-size:22px;letter-spacing:.3em;text-decoration:none}
.hd nav{display:flex;gap:4px 22px;flex-wrap:wrap;font:500 13px 'Noto Sans KR',sans-serif;letter-spacing:.14em}
.hd nav a{text-decoration:none;padding:8px 0}
.hd nav a:hover{color:var(--cop)}
.lab{font:500 13px 'Noto Sans KR',sans-serif;letter-spacing:.16em;color:var(--cop)}
.btn{display:inline-flex;align-items:center;gap:.5em;font:500 15px 'Noto Sans KR',sans-serif;border:1px solid var(--ink);background:none;color:var(--ink);padding:12px 22px;border-radius:999px;text-decoration:none;cursor:pointer;min-height:44px}
.btn.fill{background:var(--cop);border-color:var(--cop);color:#F3EDE3}
.btn:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.word{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(84px,21vw,320px);line-height:.85;letter-spacing:.04em;text-align:center;padding-block:clamp(24px,4vw,56px) 10px}
.tagrow{display:grid;grid-template-columns:1fr auto 1fr;gap:16px;align-items:center;border-block:1px solid var(--line);padding:14px 0;font:13px 'Noto Sans KR',sans-serif;letter-spacing:.1em}
.tagrow i{font-family:'Cormorant Garamond',serif;font-size:21px;letter-spacing:0;text-align:center}
.tagrow span:last-child{text-align:right}
.heroph{aspect-ratio:21/9;overflow:hidden;margin-top:28px}
.heroph img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.sec{padding-block:clamp(64px,9vw,128px)}
.center{text-align:center}
.h2{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(44px,6vw,84px);line-height:1;letter-spacing:.02em;margin-top:10px}
.lines{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:40px}
.line{background:var(--card);border:1px solid var(--line);padding:22px;display:flex;flex-direction:column;gap:8px;text-decoration:none}
.line .ph{aspect-ratio:4/5;overflow:hidden;margin-bottom:10px}
.line .ph img{width:100%;height:100%;object-fit:cover;transition:transform .7s}
.line:hover .ph img{transform:scale(1.04)}
.line h3{font-family:'Cormorant Garamond',serif;font-size:32px;letter-spacing:.04em;line-height:1}
.line h3 small{font-family:'Noto Serif KR',serif;font-size:15px;margin-left:8px;color:var(--mute);letter-spacing:0}
.line .en{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:20px;line-height:1.3}
.line .ko{color:var(--mute);font-size:15px}
.line .pill{align-self:flex-start;font:700 12px 'Noto Sans KR',sans-serif;background:var(--cop);color:#F3EDE3;padding:4px 10px;letter-spacing:.04em}
.line .sp{font:14px 'Noto Sans KR',sans-serif;color:var(--mute)}
.line .ft{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding-top:12px;border-top:1px solid var(--line);font-family:'Noto Sans KR',sans-serif}
.line .pr{font-weight:700;font-size:18px;white-space:nowrap}
.line .go{font-size:14px;letter-spacing:.1em;white-space:nowrap}
.note{font:13px 'Noto Sans KR',sans-serif;color:var(--mute);margin-top:12px}
.about{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,6vw,96px);align-items:center}
.about .ph{aspect-ratio:4/5;overflow:hidden}
.about .ph img{width:100%;height:100%;object-fit:cover}
.about h2{font-size:clamp(30px,3.6vw,46px);line-height:1.35;margin:14px 0 22px}
.about p{color:var(--mute);max-width:44ch}
.story{background:var(--dark);color:#F1E6D3}
.story h2{font-size:clamp(32px,4.4vw,58px);line-height:1.3;margin:16px 0 20px}
.story h2 b{color:#C98A5E;font-weight:600}
.story p{color:#BDB2A2;max-width:46ch;margin-inline:auto}
.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:44px}
.grid4 img{width:100%;aspect-ratio:1;object-fit:cover}
.ft-site{border-top:1px solid var(--line);padding-block:44px calc(32px + env(safe-area-inset-bottom,0px));font:14px 'Noto Sans KR',sans-serif;color:var(--mute)}
.ft-site .in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px 40px}
.ft-site .logo{color:var(--ink)}
.ft-site nav{display:flex;flex-direction:column;gap:4px}
.ft-site nav a{text-decoration:none}
.ft-site .n{grid-column:1/-1;border-top:1px solid var(--line);padding-top:16px;font-size:13px}
@media(max-width:900px){.lines{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.about{grid-template-columns:minmax(0,1fr)}.grid4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.bar{font-size:11.5px;letter-spacing:.03em}.bar b{margin-right:6px}.hd .in{flex-wrap:nowrap;flex-direction:column;align-items:flex-start;gap:0}.hd nav{flex-wrap:nowrap;overflow-x:auto;width:100%;scrollbar-width:none}.hd nav a{white-space:nowrap;margin-right:16px}.lines{grid-template-columns:minmax(0,1fr)}.tagrow{grid-template-columns:1fr;text-align:center}.tagrow span:last-child{text-align:center}.heroph{aspect-ratio:4/5}.ft-site .in{grid-template-columns:minmax(0,1fr)}}
/* intro: dark room, the lamp then the candle light it up as you scroll (owner 12-21) */
.intro{position:relative;height:420svh;background:#0B0907}
.intro .stage{position:sticky;top:0;height:100svh;overflow:hidden;background:#0B0907;--r1:0px;--r2:0px;--lx:75%;--ly:42%;--cx:28%;--cy:66%}
.intro .ly{position:absolute;inset:0}
.intro .ly img{width:100%;height:100%;object-fit:cover}
.intro .lamp img{object-position:72% 50%}
.intro .room img{object-position:28% 60%}
.intro .lamp{-webkit-mask-image:radial-gradient(circle at var(--lx) var(--ly),#000 calc(var(--r1) * .3),transparent var(--r1));mask-image:radial-gradient(circle at var(--lx) var(--ly),#000 calc(var(--r1) * .3),transparent var(--r1))}
.intro .room{-webkit-mask-image:radial-gradient(circle at var(--cx) var(--cy),#000 calc(var(--r2) * .3),transparent var(--r2));mask-image:radial-gradient(circle at var(--cx) var(--cy),#000 calc(var(--r2) * .3),transparent var(--r2))}
.intro .dim{position:absolute;inset:0;background:#0B0907;opacity:var(--d,0)}
.intro .spark{position:absolute;left:var(--px);top:var(--py);width:28vmax;height:28vmax;margin:-14vmax 0 0 -14vmax;border-radius:50%;background:radial-gradient(circle,rgba(255,214,150,.85) 0,rgba(255,178,96,.35) 18%,rgba(255,160,80,0) 60%);opacity:var(--sp,0);pointer-events:none}
.intro .word{position:absolute;inset:0;display:grid;place-content:center;text-align:center;color:#EDE3D2;opacity:var(--w,1);transform:scale(var(--ws,1))}
.intro .word h1{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(84px,19vw,300px);line-height:.85;letter-spacing:.06em;padding-left:.06em}
.intro .word p{font:500 13px 'Noto Sans KR',sans-serif;letter-spacing:.3em;color:#A89C8A;margin-top:22px}
.intro .cap{position:absolute;left:max(6vw,16px);bottom:max(9svh,72px);max-width:min(560px,88vw);color:#F3EBDD;opacity:0;display:flex;flex-direction:column;gap:6px;text-shadow:0 1px 18px rgba(0,0,0,.55)}
.intro .cap i{font-family:'Cormorant Garamond',serif;font-size:clamp(30px,3.6vw,54px);line-height:1.1}
.intro .cap span{font-size:clamp(15px,1.3vw,18px)}
.intro .c1{opacity:var(--c1,0)}
.intro .c2{opacity:var(--c2,0);color:#2A2825;text-shadow:0 1px 18px rgba(243,235,221,.8);left:auto;right:max(6vw,16px);text-align:right;align-items:flex-end}
.intro .fin{position:absolute;inset:0;display:flex;flex-direction:column;align-items:flex-end;justify-content:center;text-align:right;padding-inline:max(6vw,16px);color:#2A2825;opacity:var(--f,0)}
.intro .fin .mk{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(56px,9vw,150px);line-height:.9;letter-spacing:.06em}
.intro .fin .b{font-family:'Cormorant Garamond',serif;font-size:clamp(28px,3.2vw,48px);margin-top:18px}
.intro .fin .b i{color:var(--cop)}
.intro .fin .k{font-size:clamp(15px,1.3vw,18px);margin-top:6px;color:#4A443D}
.intro .hint{position:absolute;left:0;right:0;bottom:max(5svh,28px);text-align:center;font:13px 'Noto Sans KR',sans-serif;letter-spacing:.12em;color:#A89C8A;opacity:var(--h,1)}
.intro .hint span{display:block;font-size:18px;margin-top:6px;animation:mu-drop 1.8s ease-in-out infinite}
.intro .skip{position:absolute;top:calc(16px + env(safe-area-inset-top,0px));right:max(16px,env(safe-area-inset-right,0px));font:500 13px 'Noto Sans KR',sans-serif;letter-spacing:.1em;color:#A89C8A;text-decoration:none;padding:12px 4px;opacity:var(--h2,1)}
@keyframes mu-drop{0%,100%{transform:translateY(0);opacity:.5}50%{transform:translateY(6px);opacity:1}}
.intro.static{height:auto}
.intro.static .stage{position:relative;height:100svh;--r1:300vmax;--r2:300vmax;--w:0;--h:0;--h2:0;--f:1}
@media(max-width:600px){.intro .fin{align-items:center;text-align:center;justify-content:flex-start;padding-top:14svh}.intro .c2{left:max(6vw,16px);right:auto;text-align:left;align-items:flex-start;bottom:auto;top:14svh}}
@media(prefers-reduced-motion:reduce){.intro .hint span{animation:none}}
/* before/after: same room, ceiling light vs one lamp + candle (issue #33; photos m20-m22 from GPT) */
.ba-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:24px;margin-top:40px;text-align:left}
.ba{position:relative;aspect-ratio:4/5;overflow:hidden;background:var(--dark);--x:50%;touch-action:pan-y;user-select:none;-webkit-user-select:none}
.ba .im,.ba .wait{position:absolute;inset:0;width:100%;height:100%}
.ba .im img{width:100%;height:100%;object-fit:cover}
.ba .bf{clip-path:inset(0 calc(100% - var(--x)) 0 0)}
.ba .rule{position:absolute;top:0;bottom:0;left:var(--x);width:2px;margin-left:-1px;background:#F3EDE3;box-shadow:0 0 8px rgba(0,0,0,.35);pointer-events:none}
.ba .knob{position:absolute;top:50%;left:var(--x);width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#F3EDE3;color:var(--ink);display:grid;place-items:center;font:15px 'Noto Sans KR',sans-serif;pointer-events:none;box-shadow:0 2px 10px rgba(0,0,0,.3)}
.ba input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize}
.ba input:focus-visible~.knob{outline:2px solid var(--cop);outline-offset:3px}
.ba .tg{position:absolute;top:12px;font:500 12px 'Noto Sans KR',sans-serif;letter-spacing:.12em;background:rgba(30,27,24,.62);color:#F3EDE3;padding:4px 9px;pointer-events:none}
.ba .tg.l{left:12px}.ba .tg.r{right:12px}
.ba-cap{margin-top:12px;font:14px 'Noto Sans KR',sans-serif;color:var(--mute)}
.wait{display:grid;place-items:center;text-align:center;background:repeating-linear-gradient(135deg,#2A2622 0 14px,#24201D 14px 28px);color:#C9B79E;font:13px/1.6 'Noto Sans KR',sans-serif}
.wait.cold{background:repeating-linear-gradient(135deg,#D8DCDF 0 14px,#CFD4D8 14px 28px);color:#5E646A}
.line .ph{position:relative}
.line .ph .scn{position:absolute;inset:0;opacity:0;transition:opacity .6s}
.line:hover .ph .scn,.line:focus-visible .ph .scn{opacity:1}
@media(max-width:900px){.ba-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
@media(max-width:600px){.ba-grid{grid-template-columns:minmax(0,1fr)}}
/* issue #47: small ceramic pieces under the three lines; solo cut, use cut on hover (side by side on touch) */
.objs{margin-top:56px;text-align:left}
.objs .grp{display:grid;grid-template-columns:200px minmax(0,1fr);gap:16px clamp(24px,4vw,56px);border-top:1px solid var(--line);padding-block:28px}
.objs .grp>.lab{padding-top:6px}
.objs .row{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.obj{background:var(--card);border:1px solid var(--line);padding:18px;display:flex;flex-direction:column;gap:6px;text-decoration:none}
.obj .ph{position:relative;aspect-ratio:4/5;overflow:hidden;margin-bottom:8px;background:#F1EEE8}
.obj .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.obj .ph .use{opacity:0;transition:opacity .6s}
.obj:hover .ph .use,.obj:focus-visible .ph .use{opacity:1}
.obj h3{font-size:22px}
.obj .sp{font:14px 'Noto Sans KR',sans-serif;color:var(--mute)}
.obj .ft{display:flex;justify-content:space-between;gap:10px;margin-top:auto;padding-top:10px;border-top:1px solid var(--line);font-family:'Noto Sans KR',sans-serif;font-size:15px}
.obj .ft .go{font-size:14px;letter-spacing:.1em;white-space:nowrap}
@media(hover:none){.obj .ph{aspect-ratio:8/5;display:grid;grid-template-columns:1fr 1fr;gap:4px;background:none}.obj .ph img,.obj .ph .use{position:static;opacity:1}}
@media(max-width:900px){.objs .grp{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.objs .row{grid-template-columns:minmax(0,1fr)}}
"""


def header(home=True):
    p = '' if home else 'index.html'
    return ('<header class="hd g"><div class="in"><a class="logo" href="index.html">MUON</a><nav aria-label="메뉴">'
            '<a href="%s#about">ABOUT</a><a href="%s#collection">COLLECTION</a><a href="slow-supper.html">SLOW SUPPER</a><a href="%s#story">STORY</a>'
            '<a href="../cards/muon.html">카드뉴스</a></nav></div></header>') % (p, p, p)


def footer():
    return ('<footer class="ft-site g"><div class="in"><div><a class="logo" href="index.html">MUON · 無溫</a>'
            '<p style="margin-top:10px">Make room for warmth. — 온기가 머물 자리를 만들어요.</p></div>'
            '<nav aria-label="바닥 메뉴"><a href="index.html#collection">컬렉션</a><a href="slow-supper.html">SLOW SUPPER</a><a href="index.html#story">이야기</a><a href="../index.html">포트폴리오 홈</a></nav>'
            '<p class="n">%s</p></div></footer>') % NOTICE_MUON


LINES = [('STILL', '캔들', 'Stillness, scented.', '향이 있는 고요함.', 'CANDLE · 캔들', MF['still']['spec'], MF['still']['price'], 'm02_still_candle', '#collection'),
         ('SLOW SUPPER', '테이블웨어', 'Every meal is a warm welcome. Nothing more.', '모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.',
          'TABLE FOR ONE · 나를 위한 식탁', 'STONEWARE · 4 PIECES', MF['supper']['set_price'], 'm11_supper_bright', 'slow-supper.html'),
         ('AFTERGLOW', '조명', 'Just enough light to change everything.', '모든 걸 바꾸기에 딱 충분한 빛.', 'NEW LIGHT · 새 조명 출시',
          MF['glowlamp']['spec'], MF['glowlamp']['price'], 'm05_afterglow_lamp', '#collection')]


def intro():
    return ('<section class="intro" id="intro" aria-label="MUON 소개: 스크롤하면 조명과 촛불이 켜져요"><div class="stage">'
            '<div class="ly lamp">%s</div><div class="dim"></div><div class="spark" style="--px:var(--lx);--py:var(--ly);opacity:var(--sp1,0)"></div>'
            '<div class="ly room">%s</div><div class="spark" style="--px:var(--cx);--py:var(--cy);opacity:var(--sp2,0)"></div>'
            '<div class="word"><h1>MUON</h1><p>無溫 · HOME LIVING</p></div>'
            '<p class="cap c1"><i>Just enough light to change everything.</i><span>모든 걸 바꾸기에 딱 충분한 빛.</span></p>'
            '<p class="cap c2"><i>Stillness, scented.</i><span>향이 있는 고요함.</span></p>'
            '<div class="fin"><p class="mk">MUON</p><p class="b">Make room <i>for warmth.</i></p><p class="k">온기가 머물 자리를 만들어요.</p></div>'
            '<p class="hint" aria-hidden="true">스크롤해서 불을 켜 보세요<span>↓</span></p>'
            '<a class="skip" href="#light">건너뛰기</a></div></section>') % (
        img('muon', 'm05_afterglow_lamp', '어두운 방에 켜진 AFTERGLOW 조명', eager=True),
        img('muon', 'm01_hero_still_life', '구리 캔들과 돌, 흰 무광 접시가 놓인 정물', eager=True))


INTRO_JS = r"""
const io = document.getElementById('intro'), st = io.querySelector('.stage');
const still = matchMedia('(prefers-reduced-motion: reduce)');
const pts = {lamp: [.75, .42, .72, .5], room: [.276, .66, .28, .6]};   // point in the photo (x, y) and its object-position
const at = ([fx, fy, px, py]) => { const W = st.clientWidth, H = st.clientHeight, S = Math.max(W, H);
  return [fx * S - (S - W) * px, fy * S - (S - H) * py]; };
const ease = t => t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t);
const bump = (p, a, b, c, d) => p < a || p > d ? 0 : p < b ? ease((p - a) / (b - a)) : p > c ? 1 - ease((p - c) / (d - c)) : 1;
let R = 0, ticking = false;
const layout = () => { const [lx, ly] = at(pts.lamp), [cx, cy] = at(pts.room);
  st.style.setProperty('--lx', lx + 'px'); st.style.setProperty('--ly', ly + 'px');
  st.style.setProperty('--cx', cx + 'px'); st.style.setProperty('--cy', cy + 'px');
  R = Math.hypot(st.clientWidth, st.clientHeight) * 1.25; frame(); };
const set = (k, v) => st.style.setProperty(k, v);
const frame = () => { ticking = false; if (io.classList.contains('static')) return;
  const span = io.offsetHeight - innerHeight, p = Math.min(1, Math.max(0, -io.getBoundingClientRect().top / (span || 1)));
  set('--h', 1 - ease(p / .05)); set('--h2', 1 - ease((p - .75) / .1));
  set('--w', 1 - ease((p - .08) / .14)); set('--ws', 1 + ease((p - .08) / .14) * .06);
  set('--r1', ease((p - .1) / .3) * R + 'px'); set('--d', .55 * (1 - ease((p - .12) / .3)));
  set('--sp1', bump(p, .08, .12, .16, .3)); set('--c1', bump(p, .22, .28, .4, .46));
  set('--r2', ease((p - .48) / .3) * R + 'px'); set('--sp2', bump(p, .44, .49, .52, .66)); set('--c2', bump(p, .56, .62, .7, .76));
  set('--f', ease((p - .8) / .12)); };
const mode = () => { io.classList.toggle('static', still.matches); layout(); };
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, {passive: true});
addEventListener('resize', layout); still.addEventListener?.('change', mode); mode();
"""


def have(name):
    return os.path.exists(os.path.join(ASSETS, 'muon', name + '.jpg'))


def photo(name, alt, cold=False, sizes='(min-width:900px) 400px, (min-width:600px) 45vw, 92vw'):
    """The GPT lifestyle photo if it is in assets/muon/, else a striped placeholder naming the file it waits for."""
    if have(name):
        return img('muon', name, alt, sizes=sizes)
    return '<div class="wait%s" role="img" aria-label="%s (사진 준비 중)"><span>사진 준비 중<br>%s.jpg</span></div>' % (
        ' cold' if cold else '', alt, name)


# (file stem, scene label, after alt, before alt) — photos ordered in docs/briefs/gpt-muon-lifestyle.md
SCENES = [('m20_studio', 'A · 원룸, 저녁 9시', '조명과 캔들만 켠 원룸', '천장 형광등만 켠 같은 원룸'),
          ('m21_supper', 'B · 혼자 먹는 저녁', 'SLOW SUPPER 그릇에 담은 한 끼', '편의점 용기에 담긴 같은 한 끼'),
          ('m22_entry', 'C · 퇴근 후 현관에서', '조명 하나만 켜진 방', '불이 꺼진 같은 방')]
# owner 12-23: not only the one-room — show several living spaces. New pairs come from the AI team (issue #41);
# a pair is used once both its photos are in assets/muon, otherwise the one-room set above stays.
SCENES_NEW = [('m20_studio', '원룸 · 저녁 9시', '조명과 캔들만 켠 원룸', '천장 형광등만 켠 같은 원룸'),
              ('m25_living', '거실 · 소파 옆', 'AFTERGLOW 조명과 STILL 캔들만 켠 거실', '천장 형광등만 켠 같은 거실'),
              ('m26_dining', '식탁 · 둘이 먹는 저녁', 'SLOW SUPPER 그릇과 캔들을 올린 식탁', '배달 용기가 놓인 같은 식탁'),
              ('m27_bedroom', '침실 · 잠들기 전', 'AFTERGLOW 조명만 켠 침실', '천장등만 켠 같은 침실')]
if all(have(st + suf) for st, *_ in SCENES_NEW[1:] for suf in ('_after', '_before')):
    SCENES = SCENES_NEW
LINE_SCENE = {'m02_still_candle': ('m23_living', '사이드테이블의 STILL 캔들과 AFTERGLOW 조명'),
              'm11_supper_bright': ('m26_dining_after' if have('m26_dining_after') else 'm21_supper_after', 'SLOW SUPPER 그릇에 담은 저녁'),
              'm05_afterglow_lamp': ('m27_bedroom_after' if have('m27_bedroom_after') else 'm20_studio_after', 'AFTERGLOW 조명을 켠 방')}


# issue #47 (owner-approved in PR #46): three new ceramic pieces. Names are the Korean working names; price, size and
# A card appears only once both its photos are in assets/muon.
OBJECTS = [('HOME OBJECT · 홈 오브제', [
               ('m28_tray', '다용도 트레이', 'Stoneware Catchall Tray', '18×10×2cm', '29,000원', '낮고 길쭉한 무광 백토 트레이', '현관 선반 위 트레이에 놓인 열쇠', None),
               ('m29_incense', '인센스 홀더', 'Stoneware Incense Holder', '20×6×2cm', '24,000원', '스틱 구멍과 재받이가 있는 무광 백토 인센스 홀더', '거실 낮은 선반에서 피운 인센스', None)]),
           ('SLOW SUPPER · 테이블 소품', [
               ('m30_rest', '수저받침', 'Stoneware Cutlery Rest', '8.5×2.5×1.2cm', '8,900원 / 1개', '손으로 빚은 작은 무광 백토 수저받침', '1인 식탁 SLOW SUPPER 그릇 옆 수저받침', 'slow-supper.html')])]


def objects():
    grps = []
    for lab, items in OBJECTS:
        cards = ''.join(
            ('<%s class="obj"%s><div class="ph">%s%s</div><h3>%s</h3><p class="sp">%s</p><p class="sp">무광 백토 · %s</p>'
             '<div class="ft"><span>%s</span>%s</div></%s>') % (
                'a' if href else 'div', ' href="%s"' % href if href else '',
                img('muon', st + '_solo', solo, sizes='(min-width:900px) 360px, (min-width:600px) 45vw, 92vw'),
                img('muon', st + '_use', use, cls='use', sizes='(min-width:900px) 360px, (min-width:600px) 45vw, 92vw'),
                name, english, size, price, '<span class="go">SLOW SUPPER →</span>' if href else '', 'a' if href else 'div')
            for st, name, english, size, price, solo, use, href in items if have(st + '_solo') and have(st + '_use'))
        if cards:
            grps.append('<div class="grp"><p class="lab">%s</p><div class="row">%s</div></div>' % (lab, cards))
    return '<div class="objs">%s</div>' % ''.join(grps) if grps else ''


def before_after():
    cards = ''.join(
        '<figure style="margin:0"><div class="ba"><div class="im">%s</div><div class="im bf">%s</div>'
        '<span class="tg l">BEFORE · 전</span><span class="tg r">AFTER · 후</span><span class="rule"></span>'
        '<input type="range" min="0" max="100" value="50" aria-label="%s: 전후 비교, 왼쪽은 전 오른쪽은 후">'
        '<span class="knob" aria-hidden="true">↔</span></div><figcaption class="ba-cap">%s</figcaption></figure>' % (
            photo(st + '_after', aft), photo(st + '_before', bef, cold=True), lab, lab)
        for st, lab, aft, bef in SCENES)
    return ('<section class="sec g" id="light"><div class="in center"><p class="lab">BEFORE / AFTER · 전후 비교</p>'
            '<h2 class="h2" style="font-size:clamp(34px,4.6vw,64px)">Just enough light<br>to change everything.</h2>'
            '<p style="margin-top:12px">모든 걸 바꾸기에 딱 충분한 빛.</p>'
            '<div class="ba-grid">%s</div><p class="note">가운데 손잡이를 좌우로 끌어 보세요.</p></div></section>') % cards


BA_JS = r"""
document.querySelectorAll('.ba').forEach(b => { const r = b.querySelector('input');
  const f = () => b.style.setProperty('--x', r.value + '%'); r.addEventListener('input', f); f(); });
"""


def home():
    def ph(name, alt):
        s = LINE_SCENE.get(name)
        extra = img('muon', s[0], s[1], cls='scn', sizes='(min-width:900px) 400px, (min-width:600px) 45vw, 92vw') if s and have(s[0]) else ''
        return img('muon', name, alt, sizes='(min-width:900px) 400px, (min-width:600px) 45vw, 92vw') + extra
    lines = ''.join(('<a class="line" href="%s"><div class="ph">%s</div><h3>%s<small>%s</small></h3><span class="pill">%s</span>'
                     '<p class="en">%s</p><p class="ko">%s</p><span class="sp">%s</span><div class="ft"><span class="pr">%s</span>'
                     '<span class="go">%s</span></div></a>') % (
        href, ph(pic, a + ' ' + b), a, b, tag, en, ko, sp, pr,
        '자세히 →' if href.endswith('.html') else ('STILL' if 'still' in pic else 'AFTERGLOW'))
        for a, b, en, ko, tag, sp, pr, pic, href in LINES)
    body = (intro() + header() + '<main>' + before_after().replace('%', '%%') +
            '<section class="sec g" id="collection"><div class="in center"><p class="lab">/02 COLLECTION · 컬렉션</p><h2 class="h2">COLLECTION</h2>'
            '<p style="margin-top:12px">캔들 · 테이블웨어 · 조명, 세 가지 라인</p><div class="lines" style="text-align:left">%s</div>%s'
            '<p class="note">%s</p></div></section>'
            '<section class="sec g" id="about" style="padding-top:0"><div class="in about"><div class="ph">%s</div><div><p class="lab">/01 ABOUT</p>'
            '<h2>더하는 대신 덜어내서<br>남는 것.</h2><p>불빛 하나, 그릇 하나, 향 하나만으로 충분한 집을 위해 MUON을 만들었습니다. 아무것도 없지만, 따뜻한 자리.</p>'
            '<div style="margin-top:28px"><a class="btn" href="slow-supper.html">SLOW SUPPER 보기 →</a></div></div></div></section>'
            '<section class="sec g story" id="story"><div class="in center"><p class="lab" style="color:#C98A5E">/03 STORY</p>'
            '<h2><b>無</b> 비어 있음, <b>溫</b> 따뜻함.</h2><p>비워서 남는 것이 따뜻함이 된다는 믿음으로, 무온은 집 안의 작은 자리를 만듭니다.</p>'
            '<div class="grid4">%s</div></div></section>'
            '</main>' + footer()) % (
        lines, objects(), NOTICE_MUON.lstrip('※ '),
        img('muon', 'm06_vase', '마른 가지가 꽂힌 백토 화병', sizes='(min-width:900px) 560px, 92vw'),
        ''.join(img('muon', n, a, sizes='(min-width:900px) 300px, 45vw') for n, a in
                [('m07_grid_a', 'MUON 정물 1'), ('m07_grid_b', 'MUON 정물 2'), ('m07_grid_c', 'MUON 정물 3'), ('m07_grid_d', 'MUON 정물 4')]))
    doc('muon/index.html', 'MUON 無溫 — Make room for warmth.', '불빛 하나, 그릇 하나, 향 하나. 홈리빙 브랜드 MUON의 세 가지 라인 (포트폴리오용 가상 브랜드).',
        FONTS, CSS, body, INTRO_JS + BA_JS, scheme='light', theme='#0B0907', icon='logo.svg')


DCSS = """
.ptop{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(24px,4vw,64px);padding-block:clamp(28px,4vw,56px)}
.ptop .ph{position:relative;min-height:520px}
.ptop .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ptop h1{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(52px,6.4vw,96px);line-height:.95;letter-spacing:.02em}
.ptop .en{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:22px;margin-top:14px}
.ptop .ko{color:var(--mute)}
.chip{display:inline-block;font:700 12px 'Noto Sans KR',sans-serif;background:var(--cop);color:#F3EDE3;padding:5px 11px;letter-spacing:.04em;margin-top:18px}
.build{margin-top:22px;border-top:1px solid var(--line)}
.build label{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);font-family:'Noto Sans KR',sans-serif;font-size:15px;cursor:pointer}
.build input{width:20px;height:20px;accent-color:var(--cop);flex:none}
.build .nm{flex:1}
.build .nm small{display:block;color:var(--mute);font-size:13px}
.build .p{white-space:nowrap;font-variant-numeric:tabular-nums}
.build .fixed{cursor:default}
.tot{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px;margin-top:18px;font-family:'Noto Sans KR',sans-serif}
.tot b{font-size:30px;white-space:nowrap}
.tot small{display:block;color:var(--mute);font-size:13px}
.msg{font:14px 'Noto Sans KR',sans-serif;color:var(--cop);margin-top:10px;min-height:1.4em}
.chap{display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px clamp(24px,4vw,64px);border-top:1px solid var(--line);padding-block:clamp(48px,7vw,96px)}
.chap>.lab{padding-top:10px}
.chap h2{font-size:clamp(28px,3.4vw,42px);line-height:1.35}
.chap p.d{color:var(--mute);margin-top:16px;max-width:56ch}
.wide{aspect-ratio:16/9;overflow:hidden;margin-top:32px}
.wide img{width:100%;height:100%;object-fit:cover}
.set{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 22px}
.it .ph{aspect-ratio:7/6;overflow:hidden;background:#F1EEE8}
.it .ph img{width:100%;height:100%;object-fit:cover}
.it h3{font-size:22px;margin-top:14px}
.it p{font:14px 'Noto Sans KR',sans-serif;color:var(--mute)}
.it .tag{font:700 11px 'Noto Sans KR',sans-serif;border:1px solid var(--cop);color:var(--cop);padding:2px 7px;margin-left:8px;vertical-align:middle;letter-spacing:.04em}
.sw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.sw img{width:100%;aspect-ratio:1;object-fit:cover}
.sw p{display:flex;justify-content:space-between;margin-top:10px;font-family:'Noto Sans KR',sans-serif}
.sw b{font-weight:500}
.spec{width:100%;border-collapse:collapse;font:15px 'Noto Sans KR',sans-serif}
.spec th,.spec td{text-align:left;padding:15px 8px;border-bottom:1px solid var(--line);vertical-align:top}
.spec th{font-weight:400;color:var(--mute);width:34%}
.faq{margin-top:28px;border-top:1px solid var(--ink)}
.faq p{display:flex;justify-content:space-between;gap:12px;padding:18px 4px;border-bottom:1px solid var(--line);font-size:17px}
.close{background:var(--dark);color:#F1E6D3;text-align:center}
.close p.big{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(48px,7vw,104px);line-height:1}
.close p.big i{color:#C98A5E}
@media(max-width:900px){.ptop{grid-template-columns:minmax(0,1fr)}.ptop .ph{min-height:0;aspect-ratio:4/5}.chap{grid-template-columns:minmax(0,1fr)}.set{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.set{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 12px}.it h3{font-size:18px}.spec th{width:auto}}
"""


def won(n):
    return '{:,}원'.format(n)


def slow_supper():
    s = MF['supper']
    num = lambda p: int(p.replace(',', '').replace('원', ''))
    items = s['items'] + s['addons']
    pics = ['m08_set_dinner', 'm08_set_dessert', 'm08_set_bowl', 'm08_set_mug', 'm08_set_rice', 'm08_set_oval']
    grid = ''.join('<div class="it"><div class="ph">%s</div><h3>%s%s</h3><p>%s · %s</p></div>' % (
        img('muon', pics[i], it[0], sizes='(min-width:900px) 400px, 45vw'), it[0], '<span class="tag">단품</span>' if i >= 4 else '', it[1], it[2])
        for i, it in enumerate(items))
    base = sum(num(p) for _, _, p in s['items'])
    fixed = ''.join('<label class="fixed"><input type="checkbox" checked disabled><span class="nm">%s<small>%s · 세트 구성</small></span><span class="p">%s</span></label>' % it for it in s['items'])
    add = ''.join('<label><input type="checkbox" id="add%d" data-p="%d"><span class="nm">%s 추가<small>%s · 단품</small></span><span class="p">+%s</span></label>' % (
        i, num(p), n, sz, p) for i, (n, sz, p) in enumerate(s['addons']))
    body = (header(False) + '<main>'
            '<section class="g"><div class="in ptop"><div class="ph">%s</div><div>'
            '<p class="lab">SLOW SUPPER · N°02</p><h1 style="margin-top:12px">SLOW<br>SUPPER</h1>'
            '<p class="en">Every meal is a warm welcome. Nothing more.</p><p class="ko">모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.</p>'
            '<span class="chip">TABLE FOR ONE · 나를 위한 식탁</span>'
            '<div class="build" role="group" aria-label="세트 구성">%s%s</div>'
            '<div class="tot"><div><small>4P 세트 + 선택한 단품</small><b id="tot">%s</b></div><button class="btn fill" type="button" id="buy">구매하기 →</button></div>'
            '<p class="msg" id="msg" role="status"></p>'
            '<p style="font:13px \'Noto Sans KR\',sans-serif;color:var(--mute)">관리 · %s</p></div></div></section>'
            '<section class="g"><div class="in"><div class="chap"><p class="lab">/01 CONCEPT</p><div><h2>나를 위한 한 끼도,<br>대접입니다.</h2>'
            '<p class="d">손님이 올 때만 꺼내는 그릇이 아니라, 혼자 먹는 평범한 저녁에도 꺼내고 싶은 그릇. SLOW SUPPER는 장식을 덜어내고 흙의 질감과 여백만 남겼습니다.</p>'
            '<div class="wide">%s</div></div></div>'
            '<div class="chap"><p class="lab">/02 THE SET</p><div class="set">%s</div></div>'
            '<div class="chap"><p class="lab">/03 COLOR</p><div class="sw"><div>%s<p><b>Speckled White</b><span>점박이 백토 · 무광</span></p></div><div>%s<p><b>Raw Texture</b><span>거친 흙 질감 · 물레 자국</span></p></div></div></div>'
            '<div class="chap"><p class="lab">/04 SPEC &amp; CARE</p><div><div class="scroll"><table class="spec"><tbody>'
            '<tr><th>소재</th><td>스톤웨어 (점박이 백토 · 무광 마감)</td></tr><tr><th>식기세척기</th><td>사용 가능</td></tr><tr><th>전자레인지 · 오븐</th><td>전자레인지 가능 · 오븐 불가</td></tr>'
            '<tr><th>세트 구성</th><td>디너 플레이트 · 디저트 플레이트 · 딥 볼 · 머그 (4P)</td></tr></tbody></table></div>'
            '<div class="faq"><p>배송은 얼마나 걸리나요?<span>→</span></p><p>선물 포장이 가능한가요?<span>→</span></p><p>사용 전에 길들여야 하나요?<span>→</span></p></div>'
            '<p class="note">%s</p></div></div></div></section>'
            '<section class="sec g close"><div class="in"><p class="big">Make room <i>for warmth.</i></p><p style="margin-top:14px">온기가 머물 자리를 만들어요.</p><p style="margin-top:6px;opacity:.75">MUON · 無溫</p>'
            '<div style="margin-top:28px"><a class="btn" style="color:#F1E6D3;border-color:#F1E6D3" href="index.html#collection">다른 라인 보기 →</a></div></div></section>'
            '</main>' + footer()) % (
        img('muon', 'm03_supper_top', '흰 무광 그릇 세트가 차려진 저녁 식탁', eager=True, sizes='(min-width:900px) 55vw, 100vw'),
        fixed, add, won(base), s['care'],
        img('muon', 'm08_set_group', 'SLOW SUPPER 세트 전체', sizes='(min-width:900px) 900px, 92vw'), grid,
        img('muon', 'm09_glaze_ivory', '점박이 백토 무광 표면', sizes='400px'), img('muon', 'm09_glaze_celadon', '거친 흙 질감과 물레 자국', sizes='400px'),
        NOTICE_MUON)
    js = """
const base = %d, tot = document.getElementById('tot'), adds = [...document.querySelectorAll('[data-p]')];
const calc = () => base + adds.filter(a => a.checked).reduce((s, a) => s + +a.dataset.p, 0);
adds.forEach(a => a.addEventListener('change', () => { tot.textContent = calc().toLocaleString('ko-KR') + '원'; }));
document.getElementById('buy').onclick = () => { document.getElementById('msg').textContent = '합계 ' + calc().toLocaleString('ko-KR') + '원 — 포트폴리오용 가상 상품이라 실제 구매는 되지 않아요.'; };
""" % base
    doc('muon/slow-supper.html', 'SLOW SUPPER — MUON 無溫', '혼자 먹는 저녁에도 꺼내고 싶은 흰 무광 스톤웨어 4P 세트 (포트폴리오용 가상 브랜드).',
        FONTS, CSS + DCSS + '.scroll{overflow-x:auto}', body, js, scheme='light', theme='#E7E3DB', icon='logo.svg')


def build():
    svg_file('muon/logo.svg', LOGO)
    home(); slow_supper()


if __name__ == '__main__':
    build()
