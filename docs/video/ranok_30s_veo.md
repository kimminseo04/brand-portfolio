# RANOK 30초 — Gemini 앱(Veo) 붙여넣기용 프롬프트

쓰는 법: Gemini 앱 → 동영상(Veo) → **참고 사진을 첨부**하고 아래 상자 안 영어를 그대로 붙여 넣기 → 16:9 · 8초로 생성.
받은 파일은 `exports/video/clips/ranok/clip1.mp4` … `clip4.mp4` 이름으로 저장. 마음에 들지 않으면 같은 프롬프트로 다시 생성(문장을 바꾸면 클립 간 일관성이 깨지기 쉬움).

모든 프롬프트에 같은 "세계 설명"과 "금지 사항" 문장을 넣어 4클립이 한 숙소처럼 보이게 했다.
- 세계: 판재 무늬 노출 콘크리트, 평지붕 캔틸레버, 세로 오크 루버, 검은 현무암 돌담, 은색 억새, 통창, 크림색 리넨, 바위 해안
- 금지: 화면 글자·자막·로고 없음, 얼굴 클로즈업 없음, 음악·대사 없음 (자연음만)

---

## C1 · 새벽 바다 (0:00–0:06.5)
참고 사진: `assets/ranok/r01_0600_sunrise.jpg`
한국어 설명: 일출 무렵 왼쪽 독채와 오른쪽 해를 유지하며 현무암 해안을 따라 천천히 전진한다.

```
One continuous 8-second 16:9 shot, 35mm lens. Match the attached fictional coastal villa photo, preserving its geometry, materials and muted palette. At sunrise, creep straight forward at eye level along the basalt shore. Keep the two-storey board-formed concrete villa at the left edge, its flat projecting roof and amber-lit glazing silhouetted against the pink and lavender sky. Keep the sun low on the right, reflected on gentle swells. Soft surf and light wind. No people. No visible faces, text, subtitles, signs, logos or recognizable real resorts. No cuts, zoom or shake. Natural sound only, no music or speech.
```

## C2 · 객실 아침 (0:06.5–0:13.0)
참고 사진: `assets/ranok/r13_bedroom.jpg`
한국어 설명: 크림색 리넨 침대 너머 통창으로 천천히 다가가며 화면 가장자리의 얇은 커튼만 살짝 흔들린다.

```
One continuous 8-second 16:9 shot, 35mm lens. Match the attached fictional coastal villa photo, preserving its geometry, materials and muted palette. Glide straight toward the oak-framed bedroom window at chest height. Keep the rumpled cream linen bed low on the left and the basalt pier on the right. Warm morning side light grazes the board-formed concrete. A sheer curtain barely stirs at the far edge, leaving the sea unobstructed. Distant waves and faint fabric rustle. No people. No visible faces, text, subtitles, signs, logos or recognizable real resorts. No cuts, zoom or shake. Natural sound only, no music or speech.
```

## C3 · 수영장, 낮 (0:13.0–0:19.5)
참고 사진: `assets/ranok/r16_living_poolview.jpg` (보조: `assets/ranok/r10_private_pool.jpg`)
한국어 설명: 오후 역광을 받는 거실에서 오른쪽으로 천천히 이동하며 수영장 멀리 한 사람의 뒷모습과 잔물결을 작게 담는다.

```
One continuous 8-second 16:9 shot, 35mm lens. Match the attached fictional coastal villa photo, preserving its geometry, materials and muted palette. Track very slowly to the right past the cream sofa and low oak table in the sunken lounge. Keep the basalt pier on the right and the infinity edge level against the sea. Warm afternoon backlight glints on the pool. One distant adult glides away in the middle of the pool, only a tiny back of the head and a narrow wake visible throughout. Gentle lapping water and distant surf. No other people. No visible faces, text, subtitles, signs, logos or recognizable real resorts. No cuts, zoom or shake. Natural sound only, no music or speech.
```

## C4 · 해 질 녘 → 밤 (0:19.5–0:26.0)
참고 사진: `assets/ranok/r03_1700_bluehour.jpg` (끝 색감은 같은 구도의 `assets/ranok/r04_2200_night.jpg`)
한국어 설명: 새벽과 같은 구도로 고정하고 창의 불빛을 유지한 채 원본 2~3초에 블루아워에서 달빛 비치는 밤으로 전환한다.

```
One continuous 8-second 16:9 shot, 35mm lens. Match the attached fictional coastal villa photo, preserving its geometry, materials and muted palette. Lock the tripod at eye level. Keep the two-storey board-formed concrete villa and projecting flat roof on the left, basalt shore below and open sea on the right. Hold blue hour for the first two seconds. Between seconds two and three, smoothly dim the orange horizon to navy, revealing a faint moon and silver reflection. Hold night for the rest of the shot. Amber window lights stay steady as the sky darkens. Soft waves continue at normal speed. No people. No visible faces, text, subtitles, signs, logos or recognizable real resorts. No cuts, zoom or shake. Natural sound only, no music or speech.
```

---
엔드 카드(0:26–0:30)는 Veo로 만들지 않는다: `exports/video/cards/ranok_end_16x9.png` (Let your days flow with the sea. — 당신의 하루가 바다와 함께 흐르도록.)
