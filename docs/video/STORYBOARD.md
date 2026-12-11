# 광고영상 스토리보드 — 60초 3편 + 15초 숏컷 3편

구글 Flow(Veo) **Frames to Video**로 컷을 만들고, Claude가 편집(자막·엔드 카드·경고 문구·15초 컷)한다.
시작 프레임: `exports/video/flow_frames/<컷>.jpg` (16:9, 1920×1080). 설정: 16:9 · 8초 · 컷당 1~2개 생성.

## NOCTURNE & CO. — Every mood has its own song.

톤: 빠른 템포 · 비트에 맞춘 컷 · 6병을 차례로 · 음악: 비트감 있는 재즈·로파이 1곡 (저작권 무료 음원, 소유자 선택)

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| N01 | 0:00–0:04 | 검은 화면에서 바늘이 LP에 내려앉는 순간 | 매크로, 고정 → 아주 느린 푸시인 | Every mood has its own song. | 모든 기분에는 저마다의 노래가 있어. | 바늘 닿는 소리, 레코드 잡음 |
| N02 | 0:04–0:08 | 여섯 병이 선 바, 조명이 박자에 맞춰 켜짐 | 천천히 푸시인 | SIX MOODS | 여섯 가지 기분 | 바 앰비언스 |
| N03 | 0:08–0:15 | A1 RED NOEL GIN — 잔에 얼음이 떨어지며 붉은 물방울이 튐 | 왼쪽으로 천천히 아크 | Not every gin plays it safe. | 모든 진이 무난할 필요는 없지. | 얼음 떨어지는 소리 |
| N04 | 0:15–0:22 | A2 MIDNIGHT FIZZ — 캔 표면에 물방울이 흐르고 탄산이 오름 | 빠른 푸시인 | Crack it open. The night just started. | 캔을 따. 밤은 이제 시작이야. | 캔 따는 소리, 탄산 |
| N05 | 0:22–0:29 | A3 FELIZ NOCHE — 분홍 색종이가 쏟아지고 조명이 지나감 | 고정, 빛 스윕 | Made for nights that don't end early. | 일찍 끝나지 않는 밤을 위해. | 파티 앰비언스 |
| N06 | 0:29–0:36 | B1 SNOW RIOT — 하얀 막걸리가 흰 사발로 천천히 따라짐 | 슬로모션, 고정 | Pure white. Then, a whisper. | 완전한 하양. 그리고, 속삭임. | 조용히 따르는 소리 |
| N07 | 0:36–0:43 | B2 GLOW WINE — 잔에서 김이 오르고 도시 불빛이 반짝임 | 천천히 돌리 인 | Hot wine for cold cities. | 차가운 도시를 위한 따뜻한 와인. | 잔잔한 바 소음 |
| N08 | 0:43–0:51 | B3 STACVORE — 뒤편 바위 기둥에 파도가 부서지고 안개가 흐름 | 아주 느린 푸시인 | Pick a night. Any night. | 아무 밤이나 골라봐. | 거친 파도 |
| N09 | 0:51–0:56 | 여섯 병 위로 빛이 왼쪽에서 오른쪽으로 지나감 | 고정 | SIDE A + SIDE B | 여섯 가지 기분 | 박자 마무리 |
| N10 | 0:56–1:00 | 엔드 카드 (Claude 제작) | — | Pour the mood. Play the moment. | 기분을 따르고, 순간을 연주해. | 음악 끝 |

15초: N03(1.5s) → N04(1.5s) → N05(1.5s) → N06(1.5s) → N07(1.5s) → N08(1.5s) → N09(2s) → N10(4s)

### Flow 프롬프트

**N01** · 텍스트로 생성 (시작 프레임 없음)

```
Extreme macro shot of a brass tonearm lowering its needle onto a spinning black vinyl record in a dark room, warm amber rim light, dust glinting, shallow depth of field, slow push in, cinematic, moody. Audio: soft needle drop and vinyl crackle. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N02** · 시작 프레임 `N02.jpg`

```
The bottles stand still on the dark bar while the warm background bar lights pulse gently to a beat, subtle haze drifting, slow cinematic push in. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N03** · 시작 프레임 `N03.jpg`

```
A clear ice cube drops into the crimson gin and tonic glass beside the bottle, slow-motion crimson splash, petals tremble, camera slowly arcs to the left, glossy bar reflections. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N04** · 시작 프레임 `N04.jpg`

```
Cold condensation droplets run down the black can, bubbles rise fast in the iced highball glass next to it, a quick energetic push in, neon bar light flickers. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N05** · 시작 프레임 `N05.jpg`

```
Pink and red confetti falls slowly in front of the bottle, a beam of magenta party light sweeps across the glass and makes it glint, festive but elegant, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N06** · 시작 프레임 `N06.jpg`

```
Milky white sparkling makgeolli pours slowly into the white ceramic bowl in slow motion, tiny bubbles, soft pure white daylight, calm and quiet, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N07** · 시작 프레임 `N07.jpg`

```
Steam curls up from the glass mug of hot mulled wine, the city lights in the window bokeh twinkle, orange slice glistens, slow dolly in, warm cosy night. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N08** · 시작 프레임 `N08.jpg`

```
Behind the whisky bottle, dark waves crash against the tall sea stack and sea mist drifts across, the amber whisky in the glass catches the light, very slow push in, dramatic and smoky. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N09** · 시작 프레임 `N09.jpg`

```
A soft beam of warm light sweeps slowly from left to right across the six bottles on the black marble steps, each bottle glows as it passes, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.

## MUON 無溫 — Make room for warmth.

톤: 느린 ASMR · 노을 → 램프 → 식탁 → 캔들 · 음악: 음악 없이 생활 소리만 (ASMR), 필요하면 아주 낮은 피아노 1곡

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| M01 | 0:00–0:08 | 노을빛이 벽을 따라 천천히 움직이고 먼지가 떠다님 | 고정 | — | 아무것도 없지만, 따뜻한. | 방 안의 고요, 먼 새소리 |
| M02 | 0:08–0:15 | 마른 가지 그림자가 벽에서 살짝 흔들림 | 고정 | — | — | 바람 소리 아주 작게 |
| M03 | 0:15–0:23 | 방이 저물고 리넨 갓 조명이 켜짐 | 고정 → 아주 느린 푸시인 | Just enough light to change everything. | 모든 걸 바꾸기에 딱 충분한 빛. | 스위치 딸깍 |
| M04 | 0:23–0:31 | 손이 연청 볼을 접시 위에 조용히 내려놓음 | 고정 | Every meal is a warm welcome. Nothing more. | 모든 식사는 따뜻한 환대야. 그 이상은 필요 없어. | 도자기 닿는 소리 |
| M05 | 0:31–0:37 | 유약 표면 매크로, 물레 자국을 따라 미끄러지듯 | 매크로 슬라이드 | — | — | 아주 작은 실내음 |
| M06 | 0:37–0:45 | 성냥을 켜고 심지에 불이 붙고 연기가 피어오름 | 고정 | Stillness, scented. | 향이 있는 고요함. | 성냥 긋는 소리 |
| M07 | 0:45–0:53 | 정물 전체가 보이도록 천천히 뒤로 빠짐 | 천천히 풀백 | — | — | 촛불 소리 |
| M08 | 0:53–1:00 | 엔드 카드 (Claude 제작) | — | Make room for warmth. | 온기가 머물 자리를 만들어. | 정적 |

15초: M03(4s) → M04(4s) → M06(4s) → M08(3s)

### Flow 프롬프트

**M01** · 시작 프레임 `M01.jpg`

```
Late afternoon sunlight slowly slides across the plaster wall behind the still life, dust motes float in the beam, the candle flame barely moves, completely static camera, calm, quiet, ASMR. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M02** · 시작 프레임 `M02.jpg`

```
The shadow of the dried branch sways gently on the wall as a soft breeze passes, warm low sun, static camera, slow and quiet. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M03** · 시작 프레임 `M03.jpg`

```
The room dims into dusk, then the linen shade lamp switches on and its warm glow slowly fills the corner, very slow push in, cosy evening. Audio: a soft switch click. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M04** · 시작 프레임 `M04.jpg`

```
A hand gently places the pale celadon bowl onto the stacked plates, a soft ceramic clink, candlelight flickers in the background, static camera, slow and intimate, ASMR. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M05** · 시작 프레임 `M05.jpg`

```
Macro shot gliding slowly across the glossy celadon glaze and the throwing rings of the plate, candlelight reflections slide over the surface, shallow depth of field. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M06** · 시작 프레임 `M06.jpg`

```
A match is struck just out of frame and lights the candle wick in the copper vessel, the flame grows and a thin ribbon of smoke rises, static camera, calm, ASMR. Audio: match strike. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M07** · 시작 프레임 `M07.jpg`

```
Slow pull back revealing the whole still life, candle flame flickering softly, warm stone tones, quiet and balanced. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.

## RANOK 라녹 — Let your days flow with the sea.

톤: 시네마틱 · 06:00 → 22:00 · 파도 소리와 빛의 변화 · 음악: 음악 없이 파도·바람 소리, 마지막에 낮은 현악 한 줄 (선택)

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| R01 | 0:00–0:08 | 06:00 수평선 위로 해가 뜨고 파도가 밀려옴 | 고정, 구름 타임랩스 | Sea air. | 바다향. | 파도, 새벽 바람 |
| R02 | 0:08–0:14 | 얇은 커튼이 바닷바람에 숨쉬듯 움직이고 침대에 빛이 듦 | 고정 | — | 알람을 끄고, 파도에 눈뜨기 | 커튼 스치는 소리 |
| R03 | 0:14–0:22 | 10:00 테라스 커피잔에서 김이 오름 | 천천히 돌리 | Open horizon. | 탁 트인 수평선. | 바람, 컵 내려놓는 소리 |
| R04 | 0:22–0:30 | 온수풀 수면이 잔잔히 일렁이고 김이 낮게 깔림 | 느린 팬 | — | 사계절 온수풀 | 물 찰랑임 |
| R05 | 0:30–0:36 | 자쿠지 위로 김이 돌고 뒤로 파도 | 고정 | Rolling waves. | 일렁이는 파도. | 보글거림, 파도 |
| R06 | 0:36–0:44 | 17:00 하늘이 블루아워로 바뀌고 실내 불이 하나씩 켜짐 | 고정, 타임랩스 | Nowhere to be. | 서둘러 갈 곳은 없어. | 저녁 파도 |
| R07 | 0:44–0:52 | 22:00 달빛 아래 파도 | 고정 | — | 22:00 파도 소리 | 파도 소리만 |
| R08 | 0:52–0:56 | 드론으로 돌담 안 독채 세 동에서 천천히 멀어짐 | 드론 풀백 상승 | — | — | 파도 |
| R09 | 0:56–1:00 | 엔드 카드 (Claude 제작) | — | Let your days flow with the sea. | 너의 하루가 바다와 함께 흐르게. | 파도 |

15초: R01(3s) → R03(3s) → R06(3s) → R07(3s) → R09(3s)

### Flow 프롬프트

**R01** · 시작 프레임 `R01.jpg`

```
Sunrise over the sea horizon in front of the concrete villa, the sun lifts slowly, waves roll in, clouds drift in gentle timelapse, static camera, cinematic. Audio: waves and morning wind. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R02** · 시작 프레임 `R02.jpg`

```
A sheer curtain breathes softly in the sea breeze, early light moves across the bed sheets, the sea visible through the glass, static camera, peaceful morning. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R03** · 시작 프레임 `R03.jpg`

```
Steam rises from the coffee on the terrace table, the open sea horizon behind, a light breeze moves the linen, slow lateral dolly, bright late morning. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R04** · 시작 프레임 `R04.jpg`

```
The water surface of the heated infinity pool ripples gently, low steam drifts over it toward the sea, slow pan to the right, calm and luxurious. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R05** · 시작 프레임 `R05.jpg`

```
Steam swirls above the round stone jacuzzi, waves break softly on the black rocks behind, static camera, golden light. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R06** · 시작 프레임 `R06.jpg`

```
Timelapse as the sky turns to deep blue hour over the sea and the warm interior lights of the villa switch on one by one, static wide shot, cinematic. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R07** · 시작 프레임 `R07.jpg`

```
Night waves roll onto the dark shore under soft moonlight, gentle foam, static camera, calm, the only sound is the waves. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R08** · 시작 프레임 `R08.jpg`

```
Slow aerial drone pull back and rise above the three low concrete villas inside the basalt stone walls by the sea, soft evening light. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.
