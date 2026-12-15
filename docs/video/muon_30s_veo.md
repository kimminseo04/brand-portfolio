# MUON 30초 — Gemini 앱(Veo) 붙여넣기용 프롬프트 4개

쓰는 법
1. Gemini 앱 → 동영상(Veo) → 화면비 16:9, 길이 8초.
2. 아래 각 클립의 영어 블록을 **그대로** 붙여 넣습니다. 한국어 한 줄은 설명이라 붙여 넣지 않습니다.
3. 톤 참고 사진(`assets/muon/` 안의 파일명이 적혀 있음): Gemini 앱은 첨부 사진을 **첫 프레임**으로 쓰는 경우가 많습니다. 그러면 정사각 제품 사진이 그대로 움직여서 네 클립이 같은 방으로 보이지 않습니다. 그래서 **먼저 사진 없이** 생성하고, 색이 너무 차갑거나 채도가 높게 나올 때만 해당 사진을 첨부해 다시 만듭니다. 사진은 색과 질감만 참고합니다.
4. 저장 이름: `exports/video/clips/muon/clip1.mp4` … `clip4.mp4`. 그다음 `tools/video/assemble-30s.ps1 -Brand muon`을 실행합니다.
5. 원본에서 쓰는 구간: clip1 0–8초, clip2–4 1–7초. 램프가 켜지는 시점이 원본 2초에서 벗어나면 `tools/video/muon_30s.json`의 `clipIn`을 조정합니다.

네 프롬프트는 마지막 두 문장(STYLE / AVOID)이 글자 하나까지 같습니다. 같은 방·같은 색으로 나오게 하려는 장치이니 고치지 마세요.

---

## Clip 1 — 아침의 빈 방 (완성본 0:00–0:08)
톤 참고: `assets/muon/m00_main_still_life.jpg` (벽의 창 그림자와 미장 질감)
설명: 아침의 빈 방. 테이블 위에는 꺼진 램프 하나만 있고, 창 그림자가 벽을 천천히 지나갑니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 35 mm lens at table height, no camera movement at all. An empty, quiet room in early morning. A long low table with a pale travertine top runs across the lower third of the frame; a folded oatmeal linen runner lies at its left end; at its right end stands one unlit table lamp with a natural linen drum shade and an ivory textured ceramic base. Nothing else on the table. Behind it, a bare warm stone-greige lime plaster wall fills the upper two thirds. Soft, slightly cool morning daylight comes from a large window just outside frame left, through a sheer ivory linen curtain whose edge is barely visible at the far left. The soft diagonal shadow of the window frame drifts very slowly across the plaster wall; the curtain edge sways faintly once. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, natural light only, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 2 — STILL, 한낮의 캔들 (완성본 0:08–0:14)
톤 참고: `assets/muon/m02_still_candle.jpg` (브러시드 구리 캔들, 리넨, 트래버틴)
설명: 같은 테이블 왼쪽에 불 켜진 구리 캔들. 불꽃만 가볍게 흔들리고 뒤에는 꺼진 램프가 흐리게 보입니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 50 mm lens at table height, shallow depth of field, no camera movement. Late morning in the same quiet room. On the pale travertine table top, in the left third of the frame, stands one lit candle in a brushed copper tumbler with a cream wax surface, beside the folded oatmeal linen runner. Far behind it on the right, softly out of focus, the unlit linen-shaded lamp with its ivory ceramic base. Background: bare warm stone-greige lime plaster wall. Bright, diffused daylight from frame left through a sheer ivory linen curtain. The only motion: the small flame quivers gently and a thin thread of smoke rises and curls. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, natural light only, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 3 — SLOW SUPPER, 오후의 그릇 (완성본 0:14–0:20)
톤 참고: `assets/muon/m03_supper_banner.jpg` (셀라돈·아이보리 유약, 물레 자국, 따뜻한 오후빛)
설명: 셀라돈 접시 위에 손이 아이보리 볼을 내려놓고 빠집니다. 캔들은 왼쪽 뒤에서 흐린 빛망울로 남습니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 50 mm lens looking down at about 30 degrees, no camera movement. Late afternoon in the same quiet room. On the pale travertine table, center frame, one wide celadon-glazed stoneware plate with visible throwing rings. The lit brushed copper candle glows softly out of focus in the back left. Low, warm golden window light from frame left casts long soft shadows across the table. At about second two, a relaxed hand and forearm in an oatmeal linen sleeve enters from the right edge, slowly sets one small ivory-glazed stoneware bowl onto the plate, and withdraws out of frame by second five; the rest of the shot is perfectly still. Only the hand and forearm are visible, never a face or body. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, natural light only, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 4 — AFTERGLOW, 해질녘 램프 (완성본 0:20–0:26)
톤 참고: `assets/muon/m05_afterglow_lamp.jpg` (리넨 갓 램프의 호박빛, 어두운 벽의 그라데이션)
설명: 클립 1과 같은 구도의 해질녘. 원본 2초에 램프가 스스로 켜지고 따뜻한 빛이 벽에 번진 뒤 그대로 머뭅니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 35 mm lens at table height, exactly the same framing as an early-morning shot of this room, no camera movement. Dusk in the same quiet room: a long low pale travertine table across the lower third, a folded oatmeal linen runner at its left end, and now on the table a lit brushed copper candle, a celadon plate with a small ivory bowl on it, and at the right end the linen-shaded lamp with its ivory ceramic base. Behind, the bare warm stone-greige lime plaster wall. Dim blue-grey dusk light from a window just outside frame left. At second two the lamp switches on by itself, no hand: over about one second a soft amber glow rises inside the linen shade and spreads across the plaster wall around it, then holds steady to the end while the cool window light stays unchanged. Locked exposure, white balance and framing. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, natural light only, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

---

### 생성 후 확인할 것 (클립을 넣기 전)
- 네 클립의 벽 색, 트래버틴 상판, 램프 모양이 같은지. 다르면 그 클립만 다시 생성
- clip1과 clip4의 테이블 높이·램프 위치가 거의 같은지 (같은 방으로 돌아온 느낌이 반전의 핵심)
- clip3의 손가락 수와 모양, 그릇이 손에 녹아들지 않는지. 계속 실패하면 대안: 손 없이 "a thin wisp of steam rises from the bowl" 문장으로 바꾸기 (GPT 검토 후 결정)
- 화면 안에 글자·로고가 생기지 않았는지
