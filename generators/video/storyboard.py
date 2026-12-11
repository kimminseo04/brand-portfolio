"""Ad film storyboards (NOCTURNE · MUON · RANOK, 60 s each + 15 s cuts) for Google Flow (Veo, Frames to Video).

Writes:
  exports/video/flow_frames/<shot>.jpg   16:9 start frames (1920×1080) cropped from assets/, to upload in Flow
  docs/video/STORYBOARD.md               the storyboard as text (shots, captions, prompts)
  docs/video/storyboard.json             same data, for the edit step
  web/storyboard/index.html              shared storyboard board (shot status kept in the artifact's db)

Copy: only confirmed lines (PROJECT_BRIEF / card news). Liquor: no drinking shown, warning on the end card.
"""
import json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
FR = os.path.join(ROOT, 'exports', 'video', 'flow_frames')
NO_TEXT = ' No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.'

# id, start, end, frame (brand/asset or None), focal y (0-1), shot (KO), camera, caption EN, caption KO, sound, prompt
FILMS = [
 dict(key='nocturne', name='NOCTURNE & CO.', title='Every mood has its own song.', tone='빠른 템포 · 비트에 맞춘 컷 · 6병을 차례로',
      notice='※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.',
      bgm='비트감 있는 재즈·로파이 1곡 (저작권 무료 음원, 소유자 선택)',
      shots=[
  ('N01', 0, 4, None, .5, '검은 화면에서 바늘이 LP에 내려앉는 순간', '매크로, 고정 → 아주 느린 푸시인', 'Every mood has its own song.', '모든 기분에는 저마다의 노래가 있어.', '바늘 닿는 소리, 레코드 잡음',
   'Extreme macro shot of a brass tonearm lowering its needle onto a spinning black vinyl record in a dark room, warm amber rim light, dust glinting, shallow depth of field, slow push in, cinematic, moody. Audio: soft needle drop and vinyl crackle.'),
  ('N02', 4, 8, 'nocturne/n00_main_hero', .5, '여섯 병이 선 바, 조명이 박자에 맞춰 켜짐', '천천히 푸시인', 'SIX MOODS', '여섯 가지 기분', '바 앰비언스',
   'The bottles stand still on the dark bar while the warm background bar lights pulse gently to a beat, subtle haze drifting, slow cinematic push in.'),
  ('N03', 8, 15, 'nocturne/n02_gin', .55, 'A1 RED NOEL GIN — 잔에 얼음이 떨어지며 붉은 물방울이 튐', '왼쪽으로 천천히 아크', 'Not every gin plays it safe.', '모든 진이 무난할 필요는 없지.', '얼음 떨어지는 소리',
   'A clear ice cube drops into the crimson gin and tonic glass beside the bottle, slow-motion crimson splash, petals tremble, camera slowly arcs to the left, glossy bar reflections.'),
  ('N04', 15, 22, 'nocturne/n03_fizz', .5, 'A2 MIDNIGHT FIZZ — 캔 표면에 물방울이 흐르고 탄산이 오름', '빠른 푸시인', 'Crack it open. The night just started.', '캔을 따. 밤은 이제 시작이야.', '캔 따는 소리, 탄산',
   'Cold condensation droplets run down the black can, bubbles rise fast in the iced highball glass next to it, a quick energetic push in, neon bar light flickers.'),
  ('N05', 22, 29, 'nocturne/n04_feliz', .5, 'A3 FELIZ NOCHE — 분홍 색종이가 쏟아지고 조명이 지나감', '고정, 빛 스윕', "Made for nights that don't end early.", '일찍 끝나지 않는 밤을 위해.', '파티 앰비언스',
   'Pink and red confetti falls slowly in front of the bottle, a beam of magenta party light sweeps across the glass and makes it glint, festive but elegant, static camera.'),
  ('N06', 29, 36, 'nocturne/n05_snow', .5, 'B1 SNOW RIOT — 하얀 막걸리가 흰 사발로 천천히 따라짐', '슬로모션, 고정', 'Pure white. Then, a whisper.', '완전한 하양. 그리고, 속삭임.', '조용히 따르는 소리',
   'Milky white sparkling makgeolli pours slowly into the white ceramic bowl in slow motion, tiny bubbles, soft pure white daylight, calm and quiet, static camera.'),
  ('N07', 36, 43, 'nocturne/n06_glow', .5, 'B2 GLOW WINE — 잔에서 김이 오르고 도시 불빛이 반짝임', '천천히 돌리 인', 'Hot wine for cold cities.', '차가운 도시를 위한 따뜻한 와인.', '잔잔한 바 소음',
   'Steam curls up from the glass mug of hot mulled wine, the city lights in the window bokeh twinkle, orange slice glistens, slow dolly in, warm cosy night.'),
  ('N08', 43, 51, 'nocturne/n07_stac', .5, 'B3 STACVORE — 뒤편 바위 기둥에 파도가 부서지고 안개가 흐름', '아주 느린 푸시인', 'Pick a night. Any night.', '아무 밤이나 골라봐.', '거친 파도',
   'Behind the whisky bottle, dark waves crash against the tall sea stack and sea mist drifts across, the amber whisky in the glass catches the light, very slow push in, dramatic and smoky.'),
  ('N09', 51, 56, 'nocturne/n01_lineup', .5, '여섯 병 위로 빛이 왼쪽에서 오른쪽으로 지나감', '고정', 'SIDE A + SIDE B', '여섯 가지 기분', '박자 마무리',
   'A soft beam of warm light sweeps slowly from left to right across the six bottles on the black marble steps, each bottle glows as it passes, static camera.'),
  ('N10', 56, 60, 'END', .5, '엔드 카드 (Claude 제작)', '—', 'Pour the mood. Play the moment.', '기분을 따르고, 순간을 연주해.', '음악 끝', ''),
 ], short=[('N03', 1.5), ('N04', 1.5), ('N05', 1.5), ('N06', 1.5), ('N07', 1.5), ('N08', 1.5), ('N09', 2), ('N10', 4)]),
 dict(key='muon', name='MUON 無溫', title='Make room for warmth.', tone='느린 ASMR · 노을 → 램프 → 식탁 → 캔들',
      notice='※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.',
      bgm='음악 없이 생활 소리만 (ASMR), 필요하면 아주 낮은 피아노 1곡',
      shots=[
  ('M01', 0, 8, 'muon/m01_hero_still_life', .55, '노을빛이 벽을 따라 천천히 움직이고 먼지가 떠다님', '고정', '', '아무것도 없지만, 따뜻한.', '방 안의 고요, 먼 새소리',
   'Late afternoon sunlight slowly slides across the plaster wall behind the still life, dust motes float in the beam, the candle flame barely moves, completely static camera, calm, quiet, ASMR.'),
  ('M02', 8, 15, 'muon/m06_vase', .45, '마른 가지 그림자가 벽에서 살짝 흔들림', '고정', '', '', '바람 소리 아주 작게',
   'The shadow of the dried branch sways gently on the wall as a soft breeze passes, warm low sun, static camera, slow and quiet.'),
  ('M03', 15, 23, 'muon/m05_afterglow_lamp', .5, '방이 저물고 리넨 갓 조명이 켜짐', '고정 → 아주 느린 푸시인', 'Just enough light to change everything.', '모든 걸 바꾸기에 딱 충분한 빛.', '스위치 딸깍',
   'The room dims into dusk, then the linen shade lamp switches on and its warm glow slowly fills the corner, very slow push in, cosy evening. Audio: a soft switch click.'),
  ('M04', 23, 31, 'muon/m03_supper_top', .5, '손이 연청 볼을 접시 위에 조용히 내려놓음', '고정', 'Every meal is a warm welcome. Nothing more.', '모든 식사는 따뜻한 환대야. 그 이상은 필요 없어.', '도자기 닿는 소리',
   'A hand gently places the pale celadon bowl onto the stacked plates, a soft ceramic clink, candlelight flickers in the background, static camera, slow and intimate, ASMR.'),
  ('M05', 31, 37, 'muon/m04_plate_macro', .5, '유약 표면 매크로, 물레 자국을 따라 미끄러지듯', '매크로 슬라이드', '', '', '아주 작은 실내음',
   'Macro shot gliding slowly across the glossy celadon glaze and the throwing rings of the plate, candlelight reflections slide over the surface, shallow depth of field.'),
  ('M06', 37, 45, 'muon/m02_still_candle', .55, '성냥을 켜고 심지에 불이 붙고 연기가 피어오름', '고정', 'Stillness, scented.', '향이 있는 고요함.', '성냥 긋는 소리',
   'A match is struck just out of frame and lights the candle wick in the copper vessel, the flame grows and a thin ribbon of smoke rises, static camera, calm, ASMR. Audio: match strike.'),
  ('M07', 45, 53, 'muon/m00_main_still_life', .5, '정물 전체가 보이도록 천천히 뒤로 빠짐', '천천히 풀백', '', '', '촛불 소리',
   'Slow pull back revealing the whole still life, candle flame flickering softly, warm stone tones, quiet and balanced.'),
  ('M08', 53, 60, 'END', .5, '엔드 카드 (Claude 제작)', '—', 'Make room for warmth.', '온기가 머물 자리를 만들어.', '정적', ''),
 ], short=[('M03', 4), ('M04', 4), ('M06', 4), ('M08', 3)]),
 dict(key='ranok', name='RANOK 라녹', title='Let your days flow with the sea.', tone='시네마틱 · 06:00 → 22:00 · 파도 소리와 빛의 변화',
      notice='※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.',
      bgm='음악 없이 파도·바람 소리, 마지막에 낮은 현악 한 줄 (선택)',
      shots=[
  ('R01', 0, 8, 'ranok/r01_0600_sunrise', .5, '06:00 수평선 위로 해가 뜨고 파도가 밀려옴', '고정, 구름 타임랩스', 'Sea air.', '바다향.', '파도, 새벽 바람',
   'Sunrise over the sea horizon in front of the concrete villa, the sun lifts slowly, waves roll in, clouds drift in gentle timelapse, static camera, cinematic. Audio: waves and morning wind.'),
  ('R02', 8, 14, 'ranok/r13_bedroom', .5, '얇은 커튼이 바닷바람에 숨쉬듯 움직이고 침대에 빛이 듦', '고정', '', '알람을 끄고, 파도에 눈뜨기', '커튼 스치는 소리',
   'A sheer curtain breathes softly in the sea breeze, early light moves across the bed sheets, the sea visible through the glass, static camera, peaceful morning.'),
  ('R03', 14, 22, 'ranok/r02_1000_terrace', .5, '10:00 테라스 커피잔에서 김이 오름', '천천히 돌리', 'Open horizon.', '탁 트인 수평선.', '바람, 컵 내려놓는 소리',
   'Steam rises from the coffee on the terrace table, the open sea horizon behind, a light breeze moves the linen, slow lateral dolly, bright late morning.'),
  ('R04', 22, 30, 'ranok/r10_private_pool', .55, '온수풀 수면이 잔잔히 일렁이고 김이 낮게 깔림', '느린 팬', '', '사계절 온수풀', '물 찰랑임',
   'The water surface of the heated infinity pool ripples gently, low steam drifts over it toward the sea, slow pan to the right, calm and luxurious.'),
  ('R05', 30, 36, 'ranok/r11_jacuzzi', .5, '자쿠지 위로 김이 돌고 뒤로 파도', '고정', 'Rolling waves.', '일렁이는 파도.', '보글거림, 파도',
   'Steam swirls above the round stone jacuzzi, waves break softly on the black rocks behind, static camera, golden light.'),
  ('R06', 36, 44, 'ranok/r03_1700_bluehour', .5, '17:00 하늘이 블루아워로 바뀌고 실내 불이 하나씩 켜짐', '고정, 타임랩스', 'Nowhere to be.', '서둘러 갈 곳은 없어.', '저녁 파도',
   'Timelapse as the sky turns to deep blue hour over the sea and the warm interior lights of the villa switch on one by one, static wide shot, cinematic.'),
  ('R07', 44, 52, 'ranok/r09_night_waves', .5, '22:00 달빛 아래 파도', '고정', '', '22:00 파도 소리', '파도 소리만',
   'Night waves roll onto the dark shore under soft moonlight, gentle foam, static camera, calm, the only sound is the waves.'),
  ('R08', 52, 56, 'ranok/r14_exterior_aerial', .5, '드론으로 돌담 안 독채 세 동에서 천천히 멀어짐', '드론 풀백 상승', '', '', '파도',
   'Slow aerial drone pull back and rise above the three low concrete villas inside the basalt stone walls by the sea, soft evening light.'),
  ('R09', 56, 60, 'END', .5, '엔드 카드 (Claude 제작)', '—', 'Let your days flow with the sea.', '너의 하루가 바다와 함께 흐르게.', '파도', ''),
 ], short=[('R01', 3), ('R03', 3), ('R06', 3), ('R07', 3), ('R09', 3)]),
]


def crop_frame(src, fy, out, w=1920, h=1080):
    im = Image.open(os.path.join(ROOT, 'assets', src + '.jpg')).convert('RGB')
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int(max(0, min(im.height - h, fy * im.height - h / 2)))
    im.crop((x, y, x + w, y + h)).save(out, quality=90)


def data():
    films = []
    for f in FILMS:
        shots = []
        for sid, a, b, fr, fy, what, cam, en, ko, snd, pr in f['shots']:
            shots.append(dict(id=sid, start=a, end=b, frame=fr, focal=fy, what=what, camera=cam, en=en, ko=ko, sound=snd,
                              prompt=(pr + NO_TEXT) if pr else '', flow=bool(pr)))
        films.append(dict(key=f['key'], name=f['name'], title=f['title'], tone=f['tone'], notice=f['notice'], bgm=f['bgm'],
                          shots=shots, short=f['short']))
    return films


def tc(s):
    return '%d:%02d' % (s // 60, s % 60)


def markdown(films):
    L = ['# 광고영상 스토리보드 — 60초 3편 + 15초 숏컷 3편', '',
         '구글 Flow(Veo) **Frames to Video**로 컷을 만들고, Claude가 편집(자막·엔드 카드·경고 문구·15초 컷)한다.',
         '시작 프레임: `exports/video/flow_frames/<컷>.jpg` (16:9, 1920×1080). 설정: 16:9 · 8초 · 컷당 1~2개 생성.', '']
    for f in films:
        L += ['## %s — %s' % (f['name'], f['title']), '', '톤: %s · 음악: %s' % (f['tone'], f['bgm']), '',
              '| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |', '|---|---|---|---|---|---|---|']
        for s in f['shots']:
            L.append('| %s | %s–%s | %s | %s | %s | %s | %s |' % (s['id'], tc(s['start']), tc(s['end']), s['what'], s['camera'], s['en'] or '—', s['ko'] or '—', s['sound']))
        L += ['', '15초: ' + ' → '.join('%s(%ss)' % c for c in f['short']), '', '### Flow 프롬프트', '']
        for s in f['shots']:
            if s['flow']:
                L += ['**%s** · 시작 프레임 `%s.jpg`' % (s['id'], s['id']) if s['frame'] else '**%s** · 텍스트로 생성 (시작 프레임 없음)' % s['id'], '', '```', s['prompt'], '```', '']
        L += ['엔드 카드 문구 아래: ' + f['notice'], '']
    return '\n'.join(L)


def build():
    os.makedirs(FR, exist_ok=True)
    films = data()
    thumbs = os.path.join(ROOT, 'web', 'storyboard', 'frames')
    os.makedirs(thumbs, exist_ok=True)
    for f in films:
        for s in f['shots']:
            if s['frame'] and s['frame'] != 'END':
                out = os.path.join(FR, s['id'] + '.jpg')
                crop_frame(s['frame'], s['focal'], out)
                Image.open(out).resize((960, 540), Image.LANCZOS).save(os.path.join(thumbs, s['id'] + '.jpg'), quality=80)
    os.makedirs(os.path.join(ROOT, 'docs', 'video'), exist_ok=True)
    with open(os.path.join(ROOT, 'docs', 'video', 'storyboard.json'), 'w', encoding='utf-8') as fh:
        json.dump(films, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, 'docs', 'video', 'STORYBOARD.md'), 'w', encoding='utf-8') as fh:
        fh.write(markdown(films))
    sys.path.insert(0, HERE)
    import board
    board.write(films, os.path.join(ROOT, 'web', 'storyboard', 'index.html'))
    print('storyboard:', sum(len([s for s in f['shots'] if s['flow']]) for f in films), 'Flow shots')


if __name__ == '__main__':
    build()
