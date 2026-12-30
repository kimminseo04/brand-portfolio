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
NO_TEXT = ' No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.'

# id, start, end, frame (brand/asset or None), focal y (0-1), shot (KO), camera, caption EN, caption KO, sound, prompt
LOOK = {
 'nocturne': ' Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field.',
 'muon': ' Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried.',
 'ranok': ' Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative.',
}
PERSON = ' The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt.'
NOPERSON_DRINK = ' Nobody drinks on screen; glasses stay untouched.'

FILMS = [
 dict(key='nocturne', name='NOCTURNE & CO.', title='One night, six songs.',
      logline='자정 무렵 비 내리는 도시. 한 사람이 작은 LP 바에 들어와 판을 고르고, 바늘이 내려앉을 때마다 여섯 병이 각자의 곡이 된다. 판을 뒤집으면 밤은 고요해지고, 마지막 곡이 끝나면 빗소리만 남는다.',
      tone='네온 누아르 · 3막 · A면은 빠르게, B면은 느리게',
      look='35mm 아나모픽 렌즈, 2.39:1 레터박스, Kodak 500T 필름 그레인, 크림슨·틸 네온, 젖은 반사광, 얕은 심도',
      sound='빗소리 → 문 열리는 소리 → 바늘 → 음악(A면 빠름) → 판 뒤집기 후 템포 다운(B면) → 바늘 들림, 빗소리만',
      notice='※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.',
      bgm='한 곡이 A면에서 빠르고 B면에서 느려지는 구성 (저작권 무료 음원, 소유자 선택)',
      acts=[('1막 · 도착', 0, 12), ('2막 · 여섯 곡', 12, 46), ('3막 · 마지막 곡', 46, 60)],
      refs=[('네온 누아르 영화 문법', '비에 젖은 거리, 네온 반사, 셔터를 끈 듯한 잔상, 인물보다 공간과 빛이 감정을 말함.'),
            ('Johnnie Walker × Damien Chazelle (2025)', '광고를 단편영화처럼: 인물의 하룻밤, 음악이 극을 끌고 감, 뻔한 잔 클로즈업을 피함.'),
            ('국민건강증진법 제8조의2', '사람은 나와도 마시는 장면은 없음. 잔은 놓여 있을 뿐, 경고 문구는 엔드 카드에.')],
      shots=[
  ('S01', 0, 4, None, .5, '비 내리는 밤 골목, 네온이 웅덩이에 번지고 우산 쓴 사람이 멀어짐', 'EWS · 24mm · 고정', '', '', '빗소리, 먼 차 소리', '1막', '페이드 인', True,
   'Extreme wide shot of a narrow city alley at midnight in the rain, red and teal neon signs reflected in puddles, a person with a black umbrella walks slowly away from camera toward a small glowing doorway.'),
  ('S02', 4, 7, None, .5, '손이 황동 손잡이를 밀자 바 안의 따뜻한 빛이 쏟아짐', 'CU · 50mm · 고정', '', '', '문 열리는 소리, 실내 잡음', '1막', '컷', True,
   'Close-up of a hand pushing open a heavy wooden door by its brass handle, warm amber light and soft haze spill out onto the wet street, raindrops in the light.'),
  ('S03', 7, 10, None, .5, '어깨 너머로, 손가락이 LP 상자를 넘기다 한 장에서 멈춤', 'MS · 어깨 너머 · 핸드헬드', 'Every mood has its own song.', '모든 기분에는 저마다의 노래가 있어요.', 'LP 넘기는 소리', '1막', '컷', True,
   'Over-the-shoulder medium shot from behind as fingers flip through a crate of vinyl records in a dim bar, they pause on one sleeve and pull it out, subtle handheld movement, warm lamp light.'),
  ('S04', 10, 12, None, .5, '바늘이 판에 내려앉음 — NOCTURNE & CO. 타이틀', 'ECU · 100mm 매크로', 'NOCTURNE & CO.', '', '바늘 닿는 소리 → 음악 시작', '1막', '스매시 컷', False,
   'Extreme macro of a brass tonearm needle touching down on a spinning black vinyl record, grooves catching amber light, shallow depth of field.'),
  ('S05', 12, 17, 'nocturne/n02_gin', .55, 'A1 RED NOEL GIN — 회전하는 판에서 잔 속 얼음으로 매치컷', 'CU · 빠른 푸시인', 'Not every gin plays it safe.', '모든 진이 무난할 필요는 없죠.', '얼음 딸깍 (다운비트)', '2막', '원형 매치컷 (판 → 얼음)', False,
   'An ice cube drops into the crimson gin and tonic glass with a crisp clink, then a quick push in toward the red bottle, neon reflections on the bar.'),
  ('S06', 17, 22, 'nocturne/n03_fizz', .5, 'A2 MIDNIGHT FIZZ — 캔 위로 차가운 미스트, 탄산이 치솟음', 'CU · 스냅 줌', 'Crack it open. The night just started.', '캔을 따세요. 밤은 이제 시작이에요.', '캔 소리 (다운비트)', '2막', '원형 매치컷 (얼음 → 캔 입구)', False,
   'A burst of fine cold mist rises from the top of the open black can, bubbles shoot up in the iced highball glass beside it, fast snap zoom, neon flicker.'),
  ('S07', 22, 27, 'nocturne/n04_feliz', .5, 'A3 FELIZ NOCHE — 색종이가 쏟아지고 뒤편 흐린 실루엣들이 춤춤', 'MS · 고정 · 빛 스윕', "Made for nights that don't end early.", '일찍 끝나지 않는 밤을 위해.', '색종이 펑, 웃음소리 멀리', '2막', '컷', False,
   'Pink and red confetti bursts down in front of the bottle while out-of-focus silhouettes dance in the magenta-lit background, a party light sweeps across the glass, static camera.'),
  ('S08', 27, 30, None, .5, '손이 톤암을 들고 판을 뒤집음 — 조명이 따뜻함에서 푸른빛으로 · SIDE B', 'CU · 탑뷰', 'SIDE B', '고요한 기분', '음악 멈춤, 판 뒤집는 소리', '2막', '컷 (색온도 전환)', True,
   'Top-down close-up of a hand lifting the tonearm and flipping the vinyl record over on the turntable, as it does the warm amber light in the room cools to a soft blue.'),
  ('S09', 30, 35, 'nocturne/n05_snow', .5, 'B1 SNOW RIOT — 하얀 막걸리가 흰 사발로 천천히', 'CU · 고정 · 슬로모션', 'Pure white. Then, a whisper.', '완전한 하양. 그리고, 속삭임.', '조용히 따르는 소리', '2막', '디졸브', False,
   'Milky white sparkling makgeolli pours slowly into the white ceramic bowl in slow motion, tiny bubbles rising, soft white light, very calm.'),
  ('S10', 35, 40, 'nocturne/n06_glow', .5, 'B2 GLOW WINE — 창밖 빗물 너머 도시 불빛, 잔에서 김이 오름', 'CU · 아주 느린 돌리 인', 'Hot wine for cold cities.', '차가운 도시를 위한 따뜻한 와인.', '창에 닿는 빗소리', '2막', '디졸브', False,
   'Steam curls slowly from the glass mug of hot mulled wine, rain streaks down the window behind it and the city lights blur into bokeh, very slow dolly in.'),
  ('S11', 40, 46, 'nocturne/n07_stac', .5, 'B3 STACVORE — 파도가 바위 기둥에 부서지며 클라이맥스', 'MCU · 아주 느린 푸시인', 'Pick a night. Any night.', '아무 밤이나 골라 보세요.', '파도 한 번 크게 (클라이맥스)', '2막', '컷', False,
   'Behind the whisky bottle a huge dark wave crashes against the tall sea stack and sea mist rolls across, the amber whisky glows, very slow push in, dramatic.'),
  ('S12', 46, 52, 'nocturne/n01_lineup', .5, '늦은 밤 텅 빈 바, 선반 위 여섯 병 위로 빛이 지나감', 'WS · 고정', 'SIX MOODS', '여섯 가지 기분', '곡의 마지막 소절', '3막', '컷', False,
   'A soft beam of warm light sweeps slowly from left to right across the six bottles on the black marble steps in an empty late-night bar, each bottle glows as it passes, static camera.'),
  ('S13', 52, 55, None, .5, '바늘이 들리고 판이 멈춤, 창밖 빗소리만', 'ECU · 고정', '', '', '음악 끝, 빗소리', '3막', '컷', False,
   'Extreme close-up of the tonearm lifting off the slowing vinyl record, the light dims, rain visible on the window in the soft background.'),
  ('S14', 55, 60, 'END', .5, '엔드 카드 · 영화 크레디트처럼 (Claude 제작) · 경고 문구', '—', 'Pour the mood. Play the moment.', '기분을 따르고, 순간을 연주하세요.', '빗소리 페이드 아웃', '3막', '페이드 아웃', False, ''),
 ], short=[('S04', 1), ('S05', 1.5), ('S06', 1.5), ('S07', 1.5), ('S09', 1.5), ('S10', 1.5), ('S11', 2), ('S12', 1.5), ('S14', 3)]),
 dict(key='muon', name='MUON 無溫', title='Table for one.',
      logline='해 질 녘, 혼자 사는 사람이 집에 돌아온다. 불 하나를 켜고, 손으로 빚은 그릇을 꺼내, 자신을 손님처럼 대접하는 저녁. 초가 조금 녹는 동안 집은 따뜻해진다.',
      tone='고요한 일상극 · 3막 · 낮은 고정 카메라와 빈 공간 컷',
      look='테이블 높이의 낮은 고정 카메라, 대칭 구도, 창가 자연광, Kodak Portra 톤(스톤·오트밀), 옅은 그레인, 1.85:1',
      sound='음악 없음. 열쇠, 문, 가방 내려놓는 소리, 스위치, 도자기, 성냥, 촛불 — 소리가 리듬',
      notice='※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.',
      bgm='음악 없음 (생활 소리만)',
      acts=[('1막 · 귀가', 0, 15), ('2막 · 차림', 15, 50), ('3막 · 한 끼', 50, 60)],
      refs=[('일본 일상 영화의 낮은 카메라와 빈 공간 컷', '인물이 없는 방·복도를 잠시 비추는 컷으로 시간의 흐름과 여운을 만듦. 카메라는 거의 움직이지 않음.'),
            ('MUJI “Pleasant, Somehow” · Diptyque “Light on, time off”', '사라는 말 대신 일상 동작과 실제에 가까운 시간. 로고는 끝에만.'),
            ('Aesop “The Guild of Artisans”', '흙 묻은 손으로 빚는 과정 → 만든 손과 쓰는 손을 매치컷으로 잇기.')],
      shots=[
  ('S01', 0, 4, None, .5, '빈 현관, 열쇠가 돌고 문이 열리며 저녁 빛이 들어옴', 'WS · 고정 · 빈 공간 컷', '', '', '열쇠 소리, 문 열림', '1막', '페이드 인', True,
   'Static wide shot of an empty minimal entrance hall at dusk, a key turns in the lock and the door opens, warm evening light falls across the stone floor, a person steps in seen only from behind.'),
  ('S02', 4, 9, 'muon/m01_hero_still_life', .55, '노을빛이 정물 뒤 벽을 따라 미끄러짐 (빈 공간 컷)', 'MS · 고정', '', '', '방 안의 고요', '1막', '컷', False,
   'Late afternoon sunlight slowly slides across the plaster wall behind the still life, dust motes float in the beam, completely static.'),
  ('S03', 9, 15, None, .5, '뒷모습, 가방을 내려놓고 창가에 서서 저무는 하늘을 봄', 'MS · 뒤에서 · 고정', '', '아무것도 없지만, 따뜻한.', '가방 내려놓는 소리, 먼 새소리', '1막', '컷', True,
   'Static medium shot from behind of a person setting a canvas bag down on a wooden bench and standing still at a large window, the sky fading from amber to dusk outside.'),
  ('S04', 15, 21, 'muon/m05_afterglow_lamp', .5, '손이 들어와 스위치를 켜고 리넨 갓 조명이 방을 채움', 'MS · 고정', 'AFTERGLOW', '', '스위치 딸깍', '2막', '컷', True,
   'A hand reaches into frame and switches on the linen shade lamp, its warm glow slowly fills the dim corner, static camera.'),
  ('S05', 21, 26, None, .5, '(회상) 물레 위 흰 점박이 흙을 빚는 흙 묻은 손', 'CU · 고정', 'SLOW SUPPER', '손으로 빚은 스톤웨어', '물레 도는 소리', '2막', '매치컷 (손 → 손)', False,
   'Close-up of clay-dusted hands shaping a speckled white matte stoneware bowl on a turning potter\'s wheel, wet clay glistening, throwing rings forming, soft studio window light.'),
  ('S06', 26, 35, 'muon/m03_supper_top', .5, '같은 모양의 손이 완성된 흰 무광 볼을 접시 위에 내려놓음 (롱테이크)', 'CU · 고정 · 9초', '', '', '도자기 닿는 소리', '2막', '매치컷 (빚는 손 → 놓는 손)', True,
   'A hand slowly and carefully places the speckled white matte stoneware bowl onto the stacked plates with a soft ceramic clink, then withdraws, the table rests in candlelight, static camera, unhurried long take.'),
  ('S07', 35, 39, 'muon/m04_plate_macro', .5, '유약 표면 매크로, 물레 자국 위로 빛이 흐름', 'ECU · 매크로 슬라이드', '', '', '아주 작은 실내음', '2막', '컷', False,
   'Macro shot gliding slowly across the matte speckled white clay and the throwing rings of the plate, soft candlelight grazes the rough unglazed surface.'),
  ('S08', 39, 45, 'muon/m02_still_candle', .55, '성냥을 긋고 심지에 불이 붙음', 'CU · 고정', 'STILL', '', '성냥 긋는 소리', '2막', '컷', True,
   'A hand strikes a match just at the edge of frame and lights the candle wick in the copper vessel, the flame grows and a thin ribbon of smoke rises, static camera.'),
  ('S09', 45, 50, None, .5, '위에서 본 1인 식탁, 밥공기에서 김이 오르고 손이 냅킨을 접어 놓음', '탑뷰 · 고정', '', '', '김 오르는 소리, 천 접는 소리', '2막', '컷', True,
   'Top-down static shot of a simple table set for one with speckled white matte stoneware, steam rising from a rice bowl, a hand folds a linen napkin beside the plate, candle and lamp glow.'),
  ('S10', 50, 55, 'muon/m00_main_still_life', .5, '뒷모습이 식탁에 앉고, 램프와 촛불 속에서 카메라가 그대로 머묾 · 초가 조금 녹음', 'WS · 고정 · 타임랩스 살짝', '', '', '촛불, 고요', '3막', '디졸브', True,
   'Static wide shot as a person, seen from behind, sits down at the small candlelit table, a gentle timelapse as the candle burns slightly lower and the room deepens into warm evening.'),
  ('S11', 55, 60, 'END', .5, '엔드 카드 · 여기서 처음 로고와 카피 (Claude 제작)', '—', 'Make room for warmth.', '온기가 머물 자리를 만들어요.', '정적', '3막', '페이드 아웃', False, ''),
 ], short=[('S04', 3), ('S05', 2.5), ('S06', 3), ('S08', 3), ('S11', 3.5)]),
 dict(key='ranok', name='RANOK 라녹', title='Nowhere to be.',
      logline='새벽, 한 사람이 돌담 문을 열고 바다 앞 독채에 들어선다. 06:00 일출부터 22:00 파도 소리까지, 아무 일정 없이 하루가 바다와 함께 흘러간다.',
      tone='자연광 시네마틱 · 3막 · 떠다니는 스테디캠과 와이드',
      look='35mm 아나모픽, 2.39:1, Fuji Eterna 톤, 골든·블루아워 자연광, 와이드 렌즈, 스테디캠으로 공간을 따라 흐름',
      sound='내레이션 없음. 파도와 바람이 바닥에 깔리고, 문·커피·물 소리가 장면을 잇고, 마지막에 파도만',
      notice='※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.',
      bgm='파도·바람 + 잔잔한 곡 1곡 (저작권 무료 음원, 소유자 선택)',
      acts=[('1막 · 도착', 0, 14), ('2막 · 하루', 14, 48), ('3막 · 밤', 48, 60)],
      refs=[('자연광 서정 영화의 카메라', '해 질 녘·새벽의 자연광, 낮은 각도의 와이드, 인물을 따라 떠다니는 스테디캠, 대사 대신 풍경과 소리.'),
            ('Aman 브랜드 필름', '말이 필요 없는 감각적 필름. 정물 같은 실내, 슬로모션, 극단적 클로즈업.'),
            ('제주 풀빌라 홍보영상 · Airbnb', '아침 → 수영장 → 저녁의 하루 흐름, 드론으로 배치, 얼굴 없는 투숙 장면과 음악.')],
      shots=[
  ('S01', 0, 5, 'ranok/r14_exterior_aerial', .5, '새벽 드론, 바다에서 돌담 안 독채 세 동으로 내려옴 — RANOK', 'EWS · 드론 하강', 'RANOK', '제주 서귀포 · 프라이빗 풀빌라', '파도, 바람', '1막', '페이드 인', False,
   'Aerial drone shot gliding in from the sea toward three low concrete villas inside basalt stone walls at first light, gentle descent, soft pink dawn.'),
  ('S02', 5, 10, 'ranok/r15_entrance_stonewall', .5, '손이 돌담 사이 나무 문을 밀고, 카메라가 뒤따라 들어감', 'MS · 스테디캠 팔로우', '', '', '나무 문 삐걱, 자갈 밟는 소리', '1막', '컷', True,
   'Steadicam follows a person from behind as their hand pushes open the wooden gate in the black basalt stone wall and they step through onto a gravel path, soft dawn light.'),
  ('S03', 10, 14, 'ranok/r16_living_poolview', .5, '스테디캠이 거실로 흘러들며 통창 너머 바다가 드러남', 'WS · 스테디캠 전진', '', '', '실내 정적 → 파도', '1막', '컷', False,
   'Smooth steadicam glide into the minimal living room, the wall of glass ahead reveals the pool and the sea horizon, morning light.'),
  ('S04', 14, 19, 'ranok/r01_0600_sunrise', .5, '06:00 수평선 위로 해가 뜸', 'EWS · 고정 · 타임랩스', 'Sea air.', '06:00 · 바다향.', '파도, 새벽 바람', '2막', '컷', False,
   'Sunrise over the sea horizon in front of the concrete villa, the sun lifts slowly, waves roll in, clouds drift in gentle timelapse, static camera.'),
  ('S05', 19, 23, 'ranok/r13_bedroom', .5, '손이 얇은 커튼을 걷자 빛이 침대로 쏟아짐', 'MS · 고정', '', '알람을 끄고, 파도에 눈뜨기', '커튼 스치는 소리', '2막', '컷', True,
   'A hand slowly draws back the sheer curtain and morning sea light spills across the bed sheets, the sea through the glass, static camera.'),
  ('S06', 23, 28, 'ranok/r02_1000_terrace', .5, '10:00 손이 커피잔을 내려놓고 김이 수평선 앞에서 오름', 'CU → WS · 천천히 돌리', 'Open horizon.', '10:00 · 탁 트인 수평선.', '컵 내려놓는 소리', '2막', '사운드 브리지', True,
   'A hand sets a cup of coffee on the terrace table and steam rises against the open sea horizon, a light breeze moves the linen, slow lateral dolly, bright late morning.'),
  ('S07', 28, 33, 'ranok/r10_private_pool', .55, '맨발이 온수풀에 천천히 들어가며 물결이 바다 쪽으로', 'CU · 로우 앵글 · 슬로모션', '', '사계절 온수풀', '물 찰랑임', '2막', '컷', True,
   'Low angle slow motion as two bare feet slip into the heated infinity pool, ripples spread toward the sea, light steam drifts.'),
  ('S08', 33, 38, 'ranok/r19_rooftop_sunset', .5, '루프탑 데크에 앉은 뒷모습, 바람에 셔츠가 흔들리고 해가 짐', 'WS · 고정', 'Rolling waves.', '일렁이는 파도.', '바람, 먼 파도', '2막', '컷', True,
   'Wide static shot of a person seen from behind sitting on the rooftop deck at sunset, the linen shirt moving in the sea wind, the sun lowering into the horizon.'),
  ('S09', 38, 43, 'ranok/r03_1700_bluehour', .5, '17:00 블루아워, 실내 불이 하나씩 켜짐', 'EWS · 고정 · 타임랩스', 'Nowhere to be.', '17:00 · 서둘러 갈 곳은 없어요.', '저녁 파도', '2막', '컷', False,
   'Timelapse as the sky turns to deep blue hour over the sea and the warm interior lights of the villa switch on one by one, static wide shot.'),
  ('S10', 43, 48, 'ranok/r11_jacuzzi', .5, '자쿠지 위로 김이 돌고 뒤로 어두워지는 바다', 'MS · 고정 · 슬로모션', '', '', '보글거림, 파도', '2막', '디졸브', False,
   'Slow motion steam swirls above the round stone jacuzzi in the fading light, waves break softly on the black rocks behind.'),
  ('S11', 48, 53, 'ranok/r21_night_exterior', .5, '밤의 라녹, 불 켜진 독채 세 동', 'WS · 고정', '', '22:00', '파도', '3막', '컷', False,
   'Static wide night shot of the three villas glowing warmly behind the basalt walls, the dark sea beside them, a few stars.'),
  ('S12', 53, 57, 'ranok/r09_night_waves', .5, '달빛 아래 파도 — 파도 소리만', 'EWS · 고정', '', '파도 소리', '파도 소리만', '3막', '컷', False,
   'Night waves roll onto the dark shore under soft moonlight, gentle foam, static camera, the only sound is the waves.'),
  ('S13', 57, 60, 'END', .5, '엔드 카드 (Claude 제작) · 독채 3동 · 예약하기', '—', 'Let your days flow with the sea.', '당신의 하루가 바다와 함께 흐르도록.', '파도 페이드 아웃', '3막', '페이드 아웃', False, ''),
 ], short=[('S01', 2), ('S04', 2), ('S07', 2.5), ('S08', 2.5), ('S09', 2), ('S11', 1.5), ('S13', 2.5)]),
]


REF_IMAGE = ('Photorealistic cinematic still of a person seen from behind, standing still, short dark hair, oversized cream linen shirt, '
             'relaxed posture, neutral grey background, soft natural light, full upper body, the face is not visible, 16:9.')

MUSIC = {
 'nocturne': ('60-second instrumental neo-noir jazz score for a cinematic ad, no vocals. 0:00-0:12 soft rain ambience, then a lone muted trumpet over brushed drums, slow and mysterious. '
              '0:12-0:27 upbeat swing at about 120 BPM: walking upright bass, punchy piano stabs and short saxophone riffs, a clear accent on every downbeat. '
              '0:27-0:30 the music stops with a short vinyl scratch. 0:30-0:46 slow intimate late-night ballad at about 70 BPM: soft piano and breathy tenor saxophone. '
              '0:46-0:55 gentle resolution on piano. 0:55-1:00 fade out into rain. Warm, smoky, analog, vinyl texture.'),
 'muon': ('60-second minimal solo felt piano for a quiet home-living ad, no vocals, no drums. About 60 BPM, sparse single notes and soft chords with long silences between them, '
          'warm and intimate like a room at dusk. Builds very slightly around 0:20-0:45, then thins out to a few notes and ends softly at 1:00. Close-miked, soft pedal noise, calm.'),
 'ranok': ('60-second cinematic ambient score for a seaside villa film, no vocals, no drums. 0:00-0:14 dawn: airy pads and a slow rising piano motif. '
           '0:14-0:48 a gentle flowing piece in a major key: soft piano arpeggios, warm low strings and a light nylon guitar, steady and unhurried. '
           '0:48-0:56 night: strings fall away, a few quiet piano notes. 0:56-1:00 fade out. Spacious, natural, calm, about 72 BPM.'),
}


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
        L = f['key'][0].upper()
        rid = lambda x: L + x[1:]
        shots = []
        for sid, a, b, fr, fy, what, cam, en, ko, snd, act, trans, person, pr in f['shots']:
            prompt = ''
            if pr:
                prompt = pr + LOOK[f['key']] + (PERSON if person else '') + (NOPERSON_DRINK if f['key'] == 'nocturne' else '') + NO_TEXT
            shots.append(dict(id=rid(sid), start=a, end=b, frame=fr, focal=fy, what=what, camera=cam, en=en, ko=ko, sound=snd,
                              act=act, trans=trans, person=person, prompt=prompt, flow=bool(pr)))
        films.append(dict(key=f['key'], name=f['name'], title=f['title'], logline=f['logline'], tone=f['tone'], look=f['look'],
                          sound=f['sound'], notice=f['notice'], bgm=f['bgm'], acts=f['acts'], refs=f['refs'],
                          shots=shots, short=[(rid(x), d) for x, d in f['short']]))
    return films


def tc(s):
    return '%d:%02d' % (s // 60, s % 60)


def markdown(films):
    L = ['# 광고영상 스토리보드 — 시네마틱 60초 3편 + 15초 숏컷 3편', '',
         '구글 Flow(Veo)로 컷을 만들고 Claude가 편집한다: 레터박스, 색 보정, 필름 그레인, 자막, 엔드 카드, 경고 문구, 15초 컷.',
         '시작 프레임: `exports/video/flow_frames/<컷>.jpg` (16:9). 인물 컷은 먼저 인물 참조 이미지를 만들어 Ingredients로 같은 사람을 유지.', '']
    for f in films:
        L += ['## %s — %s' % (f['name'], f['title']), '', '> ' + f['logline'], '',
              '- 톤: ' + f['tone'], '- 룩: ' + f['look'], '- 소리: ' + f['sound'], '- 음악: ' + f['bgm'], '',
              '### 참고한 영화·광고 문법', ''] + ['- **%s** — %s' % r for r in f['refs']] + ['',
              '| 컷 | 막 | 시간 | 장면 | 샷·카메라 | 전환 | 자막 EN | 자막 KO | 소리 |', '|---|---|---|---|---|---|---|---|---|']
        for s in f['shots']:
            L.append('| %s | %s | %s–%s | %s | %s | %s | %s | %s | %s |' % (s['id'], s['act'], tc(s['start']), tc(s['end']), s['what'], s['camera'], s['trans'], s['en'] or '—', s['ko'] or '—', s['sound']))
        L += ['', '15초: ' + ' → '.join('%s(%ss)' % c for c in f['short']), '', '### Flow 프롬프트', '']
        for s in f['shots']:
            if s['flow']:
                head = ('**%s** · 시작 프레임 `%s.jpg`' % (s['id'], s['id'])) if s['frame'] else ('**%s** · 텍스트로 생성' % s['id'])
                L += [head + (' · 인물 참조 사용' if s['person'] else ''), '', '```', s['prompt'], '```', '']
        L += ['엔드 카드 아래: ' + f['notice'], '']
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
                ai = os.path.join(ROOT, 'exports', 'video', 'frames', s['id'] + '.jpg')   # AI-team start frame (#45, #52) wins
                if os.path.exists(ai):
                    Image.open(ai).convert('RGB').resize((1920, 1080), Image.LANCZOS).save(out, quality=90)
                else:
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
    import paste
    paste.write(films, REF_IMAGE, MUSIC, os.path.join(ROOT, 'web', 'paste', 'index.html'), os.path.join(ROOT, 'docs', 'video', 'FLOW_PASTE.txt'))
    print('storyboard:', sum(len([s for s in f['shots'] if s['flow']]) for f in films), 'Flow shots,', sum(len([s for s in f['shots'] if s['frame'] and s['frame'] != 'END']) for f in films), 'frames')


if __name__ == '__main__':
    build()
