# MUON 30초 — Gemini 앱(Veo) 붙여넣기용 프롬프트 4개

쓰는 법
1. Gemini 앱 → 동영상(Veo) → 화면비 16:9, 길이 8초.
2. 아래 각 클립의 영어 블록을 **그대로** 붙여 넣습니다. 한국어 한 줄은 설명이라 붙여 넣지 않습니다.
3. 톤 참고 사진(`assets/muon/` 안의 파일명이 적혀 있음): Gemini 앱은 첨부 사진을 **첫 프레임**으로 쓰는 경우가 많습니다. 그러면 정사각 제품 사진이 그대로 움직여서 네 클립이 같은 방으로 보이지 않습니다. 그래서 **먼저 사진 없이** 생성하고, 색이 너무 차갑거나 채도가 높게 나올 때만 해당 사진을 첨부해 다시 만듭니다. 사진은 색과 질감만 참고합니다.
4. 저장 이름: `exports/video/clips/muon/clip1.mp4` … `clip4.mp4`. 그다음 `tools/video/assemble-30s.ps1 -Brand muon`을 실행합니다.
5. 원본에서 쓰는 구간은 clip1 0–8초, clip2–4 1–7초입니다. clip4의 점등 시작을 완성본 21초에 맞추려면 `tools/video/muon_30s.json`에서 clip4의 `clipIn`만 ‘원본 점등 시작 초 − 1’로 조정합니다. 8초 원본에서 6초를 확보하려면 이 값이 0–2초여야 합니다. 범위를 벗어나면 clip4만 다시 생성합니다.

네 프롬프트는 마지막 두 문장(STYLE / AVOID)이 글자 하나까지 같습니다. 같은 방·같은 색으로 나오게 하려는 장치이니 고치지 마세요.

---

## Clip 1 — 아침의 빈 방 (완성본 0:00–0:08)
톤 참고: `assets/muon/m00_main_still_life.jpg` (벽의 창 그림자와 미장 질감)
설명: 아침의 빈 방. 테이블 위에는 꺼진 램프 하나만 있고, 창 그림자가 벽을 천천히 지나갑니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 35 mm lens at table height, no camera movement at all. Straight-on wide view. The front edge of a pale travertine table runs horizontally across the lower third. A folded oatmeal linen runner rests at the far left. A single unlit lamp stands at the right end, centered four-fifths of the way across the frame, with a natural linen drum shade and an ivory textured ceramic base. A bare warm stone-greige lime plaster wall fills the upper two thirds. A sliver of sheer ivory linen curtain borders the far left. Early morning. Nothing else on the table. Soft, slightly cool daylight enters through the curtain from a window just outside frame left. The soft diagonal shadow of the window frame drifts very slowly across the plaster wall; the curtain edge sways faintly once. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, only window light and the practical light sources explicitly lit in this shot, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 2 — STILL, 한낮의 캔들 (완성본 0:08–0:14)
톤 참고: `assets/muon/m02_still_candle.jpg` (브러시드 구리 캔들, 리넨, 트래버틴)
설명: 같은 테이블 왼쪽에 불 켜진 구리 캔들. 불꽃만 가볍게 흔들리고 뒤에는 꺼진 램프가 흐리게 보입니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 50 mm lens at table height, shallow depth of field, no camera movement. Late morning in the same quiet room. On the pale travertine table top, in the left third of the frame, stands one lit candle in a brushed copper tumbler with a cream wax surface, beside the folded oatmeal linen runner. Far behind it on the right, softly out of focus, the unlit lamp with a natural linen drum shade and an ivory textured ceramic base. Background: bare warm stone-greige lime plaster wall. Bright, diffused daylight from frame left through a sheer ivory linen curtain. The only motion: the small flame quivers gently and a thin thread of smoke rises and curls. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, only window light and the practical light sources explicitly lit in this shot, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 3 — SLOW SUPPER, 오후의 그릇 (완성본 0:14–0:20)
톤 참고: `assets/muon/m03_supper_banner.jpg` (셀라돈·아이보리 유약, 물레 자국, 따뜻한 오후빛)
설명: 셀라돈 접시 위에 손이 아이보리 볼을 내려놓고 빠집니다. 캔들은 왼쪽 뒤에서 흐린 빛망울로 남습니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 50 mm lens looking down at about 30 degrees, no camera movement. Late afternoon in the same quiet room. On the pale travertine table, center frame, one wide celadon-glazed stoneware plate with visible throwing rings. The lit candle in a brushed copper tumbler glows softly out of focus in the back left. Low, warm golden window light from frame left casts long soft shadows across the table. 0–2 seconds: the plate is empty. 2–4 seconds: one hand in an oatmeal linen sleeve enters from frame right already holding a small ivory-glazed stoneware bowl, lowers it to the center of the plate and releases it. 4–5 seconds: the empty hand retreats to the right. 5–8 seconds: hold on the still bowl resting on the plate. Only the hand and forearm are visible, never a face or body. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, only window light and the practical light sources explicitly lit in this shot, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

## Clip 4 — AFTERGLOW, 해질녘 램프 (완성본 0:20–0:26)
톤 참고: `assets/muon/m05_afterglow_lamp.jpg` (리넨 갓 램프의 호박빛, 어두운 벽의 그라데이션)
설명: 클립 1과 같은 구도의 해질녘. 원본 2초에 램프가 스스로 켜지고 따뜻한 빛이 벽에 번진 뒤 그대로 머뭅니다.

```
16:9, 8 seconds, real-time speed. A single locked-off tripod shot, 35 mm lens at table height, no camera movement at all. Straight-on wide view. The front edge of a pale travertine table runs horizontally across the lower third. A folded oatmeal linen runner rests at the far left. A single unlit lamp stands at the right end, centered four-fifths of the way across the frame, with a natural linen drum shade and an ivory textured ceramic base. A bare warm stone-greige lime plaster wall fills the upper two thirds. A sliver of sheer ivory linen curtain borders the far left. Dusk. A lit candle in a brushed copper tumbler sits beside the runner in the left third, slightly behind a centered celadon plate holding one small ivory bowl. Dim blue-grey window light from frame left stays constant. 0–2 seconds: the lamp is off, its shade dark. 2–3 seconds: the lamp switches on once by itself, a soft amber glow building inside the shade and spreading onto the adjacent wall. 3–8 seconds: the lamp stays steadily lit. No people or hands enter. Locked exposure, white balance and framing. Keep the lower left quarter of the frame calm and plain. STYLE: calm minimalist interior film, only window light and the practical light sources explicitly lit in this shot, low contrast, warm neutral grade, fine film grain, generous empty space, one copper accent at most. AVOID: people's faces, any text, letters, logos or labels, camera shake, zoom, music, speech.
```

---

### 생성 후 확인할 것 (클립을 넣기 전)
- 네 클립의 벽 색, 트래버틴 상판, 램프 모양이 같은지. 다르면 그 클립만 다시 생성
- clip1과 clip4의 테이블 높이·램프 위치가 거의 같은지 (같은 방으로 돌아온 느낌이 반전의 핵심)
- clip3 원본 2초에 볼을 든 손이 들어와 5초까지 빠지는지, 손가락과 그릇이 분리되고 볼이 접시 중앙에 남는지 확인합니다. 동작이 잘리거나 물체가 변형되면 이 컷만 다시 생성합니다.
- 화면 안에 글자·로고가 생기지 않았는지
