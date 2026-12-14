# RANOK 30초 — Gemini 앱(Veo) 붙여넣기용 프롬프트

쓰는 법: Gemini 앱 → 동영상(Veo) → **참고 사진을 첨부**하고 아래 상자 안 영어를 그대로 붙여 넣기 → 16:9 · 8초로 생성.
받은 파일은 `exports/video/clips/ranok/clip1.mp4` … `clip4.mp4` 이름으로 저장. 마음에 들지 않으면 같은 프롬프트로 다시 생성(문장을 바꾸면 클립 간 일관성이 깨지기 쉬움).

모든 프롬프트에 같은 "세계 설명"과 "금지 사항" 문장을 넣어 4클립이 한 숙소처럼 보이게 했다.
- 세계: 판재 무늬 노출 콘크리트, 평지붕 캔틸레버, 세로 오크 루버, 검은 현무암 돌담, 은색 억새, 통창, 크림색 리넨, 바위 해안
- 금지: 화면 글자·자막·로고 없음, 얼굴 클로즈업 없음, 음악·대사 없음 (자연음만)

---

## C1 · 새벽 바다 (0:00–0:06.5)
참고 사진: `assets/ranok/r01_0600_sunrise.jpg`
한국어 설명: 일출 직전 현무암 해안, 왼쪽 콘크리트 독채, 수평선 높이에서 아주 느리게 다가가는 롱테이크.

```
Slow cinematic push-in at horizon height along a black volcanic rocky coastline at dawn, the sun just touching the sea horizon, soft pink and lavender sky, gentle waves rolling onto the basalt rocks, silver pampas grass moving in a light breeze. On the left edge, a low board-formed concrete villa with a flat cantilevered roof and floor-to-ceiling glass, one warm amber lamp glowing inside. Camera: 35mm lens, eye-level, extremely slow steady dolly forward, no cuts, no shake. Lighting: natural first light, sun reflection path on the water, soft haze over the sea. Materials: raw concrete, basalt stone, wet rock, dry grass. Mood: still, quiet, contemplative, the motion comes only from water, grass and light. Match the colours and architecture of the attached reference photo. No people. No on-screen text, no subtitles, no logos, no signage. Audio: natural ambience only, soft waves and wind, no music, no voices.
```

## C2 · 객실 아침 (0:06.5–0:13.0)
참고 사진: `assets/ranok/r13_bedroom.jpg`
한국어 설명: 흐트러진 리넨 침대 너머 큰 통창과 바다, 얇은 커튼이 흔들리고 카메라는 창 쪽으로 천천히.

```
Slow dolly-in across a minimal bedroom toward a large oak-framed picture window facing the sea in the morning. In the foreground, a low oak platform bed with rumpled cream linen bedding; beyond the glass, black basalt stone walls, silver pampas grass and a calm blue sea with small white waves. A sheer white curtain at the side of the window drifts gently in the breeze. A small ceramic cup sits on the wooden window ledge. Camera: 35mm lens, chest height, very slow smooth forward movement, no cuts. Lighting: soft morning side light from the window, long window-frame shadows on the concrete wall, warm and airy. Materials: board-formed concrete walls and ceiling, oak, linen, basalt. Mood: calm, unhurried, the room just woke up. Match the colours and architecture of the attached reference photo. No people. No on-screen text, no subtitles, no logos. Audio: quiet room tone, distant waves, faint rustle of the curtain, no music, no voices.
```

## C3 · 수영장, 낮 (0:13.0–0:19.5)
참고 사진: `assets/ranok/r16_living_poolview.jpg` (보조: `assets/ranok/r10_private_pool.jpg`)
한국어 설명: 거실 통창 너머 인피니티 풀과 바다, 멀리 한 사람이 천천히 헤엄치고 카메라는 옆으로 느리게.

```
Slow lateral tracking shot from left to right inside a sunken concrete living room, looking through tall glass panels at an infinity pool that merges with the open sea. Far away in the pool, one small swimmer seen from behind glides slowly toward the sea edge, leaving soft ripples that spread across the water; the person stays tiny in the frame and their face is never visible. Black basalt stone wall on the right, a Jeju-style pine tree beyond the glass, cream linen sofa and an oak table in the foreground. Camera: 35mm lens, steady slider move, very slow, no cuts. Lighting: late afternoon sun low over the sea, golden backlight, sparkling reflections on the turquoise water. Materials: board-formed concrete, oak, basalt, linen. Mood: weightless, quiet, time slowing down. Match the colours and architecture of the attached reference photo. No on-screen text, no subtitles, no logos. Audio: gentle water lapping, soft waves beyond, no music, no voices.
```

## C4 · 해 질 녘 → 밤 (0:19.5–0:26.0)
참고 사진: `assets/ranok/r03_1700_bluehour.jpg` (끝 색감은 같은 구도의 `assets/ranok/r04_2200_night.jpg`)
한국어 설명: C1과 같은 자리·같은 구도의 고정 카메라. 블루아워에서 밤으로 바뀌며 창에 불이 켜지고 달이 바다에 비침(처음과 끝을 같은 화면으로 묶음).

```
Locked-off wide shot of a low board-formed concrete villa with a flat cantilevered roof and floor-to-ceiling glass on a grassy clifftop above a rocky shore, a gravel path and wooden deck in the foreground, the open sea filling the right side of the frame. Time-lapse feeling: the sky shifts from deep blue hour with a thin orange band on the horizon into a dark navy night, warm amber lights glow one by one behind the sheer curtains, a small full moon appears and lays a silver path on the water. Waves keep rolling slowly onto the rocks, grass sways slightly. Camera: 35mm lens, tripod, completely still, same eye-level framing as the reference, no cuts. Lighting: cool blue dusk turning to moonlight, warm amber interior lamps. Materials: raw concrete, glass, wood deck, wet rock, dry grass. Mood: peaceful, nowhere to be. Keep the same architecture, framing and colours as the attached reference photo. No people. No on-screen text, no subtitles, no logos, no signage. Audio: evening waves becoming slower night waves, faint wind, no music, no voices.
```

---
엔드 카드(0:26–0:30)는 Veo로 만들지 않는다: `exports/video/cards/ranok_end_16x9.png` (Let your days flow with the sea. — 당신의 하루가 바다와 함께 흐르도록.)
