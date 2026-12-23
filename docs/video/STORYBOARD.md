# 광고영상 스토리보드 — 시네마틱 60초 3편 + 15초 숏컷 3편

구글 Flow(Veo)로 컷을 만들고 Claude가 편집한다: 레터박스, 색 보정, 필름 그레인, 자막, 엔드 카드, 경고 문구, 15초 컷.
시작 프레임: `exports/video/flow_frames/<컷>.jpg` (16:9). 인물 컷은 먼저 인물 참조 이미지를 만들어 Ingredients로 같은 사람을 유지.

## NOCTURNE & CO. — One night, six songs.

> 자정 무렵 비 내리는 도시. 한 사람이 작은 LP 바에 들어와 판을 고르고, 바늘이 내려앉을 때마다 여섯 병이 각자의 곡이 된다. 판을 뒤집으면 밤은 고요해지고, 마지막 곡이 끝나면 빗소리만 남는다.

- 톤: 네온 누아르 · 3막 · A면은 빠르게, B면은 느리게
- 룩: 35mm 아나모픽 렌즈, 2.39:1 레터박스, Kodak 500T 필름 그레인, 크림슨·틸 네온, 젖은 반사광, 얕은 심도
- 소리: 빗소리 → 문 열리는 소리 → 바늘 → 음악(A면 빠름) → 판 뒤집기 후 템포 다운(B면) → 바늘 들림, 빗소리만
- 음악: 한 곡이 A면에서 빠르고 B면에서 느려지는 구성 (저작권 무료 음원, 소유자 선택)

### 참고한 영화·광고 문법

- **네온 누아르 영화 문법** — 비에 젖은 거리, 네온 반사, 셔터를 끈 듯한 잔상, 인물보다 공간과 빛이 감정을 말함.
- **Johnnie Walker × Damien Chazelle (2025)** — 광고를 단편영화처럼: 인물의 하룻밤, 음악이 극을 끌고 감, 뻔한 잔 클로즈업을 피함.
- **국민건강증진법 제8조의2** — 사람은 나와도 마시는 장면은 없음. 잔은 놓여 있을 뿐, 경고 문구는 엔드 카드에.

| 컷 | 막 | 시간 | 장면 | 샷·카메라 | 전환 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|---|---|
| N01 | 1막 | 0:00–0:04 | 비 내리는 밤 골목, 네온이 웅덩이에 번지고 우산 쓴 사람이 멀어짐 | EWS · 24mm · 고정 | 페이드 인 | — | — | 빗소리, 먼 차 소리 |
| N02 | 1막 | 0:04–0:07 | 손이 황동 손잡이를 밀자 바 안의 따뜻한 빛이 쏟아짐 | CU · 50mm · 고정 | 컷 | — | — | 문 열리는 소리, 실내 잡음 |
| N03 | 1막 | 0:07–0:10 | 어깨 너머로, 손가락이 LP 상자를 넘기다 한 장에서 멈춤 | MS · 어깨 너머 · 핸드헬드 | 컷 | Every mood has its own song. | 모든 기분에는 저마다의 노래가 있어요. | LP 넘기는 소리 |
| N04 | 1막 | 0:10–0:12 | 바늘이 판에 내려앉음 — NOCTURNE & CO. 타이틀 | ECU · 100mm 매크로 | 스매시 컷 | NOCTURNE & CO. | — | 바늘 닿는 소리 → 음악 시작 |
| N05 | 2막 | 0:12–0:17 | A1 RED NOEL GIN — 회전하는 판에서 잔 속 얼음으로 매치컷 | CU · 빠른 푸시인 | 원형 매치컷 (판 → 얼음) | Not every gin plays it safe. | 모든 진이 무난할 필요는 없죠. | 얼음 딸깍 (다운비트) |
| N06 | 2막 | 0:17–0:22 | A2 MIDNIGHT FIZZ — 캔 위로 차가운 미스트, 탄산이 치솟음 | CU · 스냅 줌 | 원형 매치컷 (얼음 → 캔 입구) | Crack it open. The night just started. | 캔을 따세요. 밤은 이제 시작이에요. | 캔 소리 (다운비트) |
| N07 | 2막 | 0:22–0:27 | A3 FELIZ NOCHE — 색종이가 쏟아지고 뒤편 흐린 실루엣들이 춤춤 | MS · 고정 · 빛 스윕 | 컷 | Made for nights that don't end early. | 일찍 끝나지 않는 밤을 위해. | 색종이 펑, 웃음소리 멀리 |
| N08 | 2막 | 0:27–0:30 | 손이 톤암을 들고 판을 뒤집음 — 조명이 따뜻함에서 푸른빛으로 · SIDE B | CU · 탑뷰 | 컷 (색온도 전환) | SIDE B | 고요한 기분 | 음악 멈춤, 판 뒤집는 소리 |
| N09 | 2막 | 0:30–0:35 | B1 SNOW RIOT — 하얀 막걸리가 흰 사발로 천천히 | CU · 고정 · 슬로모션 | 디졸브 | Pure white. Then, a whisper. | 완전한 하양. 그리고, 속삭임. | 조용히 따르는 소리 |
| N10 | 2막 | 0:35–0:40 | B2 GLOW WINE — 창밖 빗물 너머 도시 불빛, 잔에서 김이 오름 | CU · 아주 느린 돌리 인 | 디졸브 | Hot wine for cold cities. | 차가운 도시를 위한 따뜻한 와인. | 창에 닿는 빗소리 |
| N11 | 2막 | 0:40–0:46 | B3 STACVORE — 파도가 바위 기둥에 부서지며 클라이맥스 | MCU · 아주 느린 푸시인 | 컷 | Pick a night. Any night. | 아무 밤이나 골라 보세요. | 파도 한 번 크게 (클라이맥스) |
| N12 | 3막 | 0:46–0:52 | 늦은 밤 텅 빈 바, 선반 위 여섯 병 위로 빛이 지나감 | WS · 고정 | 컷 | SIX MOODS | 여섯 가지 기분 | 곡의 마지막 소절 |
| N13 | 3막 | 0:52–0:55 | 바늘이 들리고 판이 멈춤, 창밖 빗소리만 | ECU · 고정 | 컷 | — | — | 음악 끝, 빗소리 |
| N14 | 3막 | 0:55–1:00 | 엔드 카드 · 영화 크레디트처럼 (Claude 제작) · 경고 문구 | — | 페이드 아웃 | Pour the mood. Play the moment. | 기분을 따르고, 순간을 연주하세요. | 빗소리 페이드 아웃 |

15초: N04(1s) → N05(1.5s) → N06(1.5s) → N07(1.5s) → N09(1.5s) → N10(1.5s) → N11(2s) → N12(1.5s) → N14(3s)

### Flow 프롬프트

**N01** · 텍스트로 생성 · 인물 참조 사용

```
Extreme wide shot of a narrow city alley at midnight in the rain, red and teal neon signs reflected in puddles, a person with a black umbrella walks slowly away from camera toward a small glowing doorway. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N02** · 텍스트로 생성 · 인물 참조 사용

```
Close-up of a hand pushing open a heavy wooden door by its brass handle, warm amber light and soft haze spill out onto the wet street, raindrops in the light. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N03** · 텍스트로 생성 · 인물 참조 사용

```
Over-the-shoulder medium shot from behind as fingers flip through a crate of vinyl records in a dim bar, they pause on one sleeve and pull it out, subtle handheld movement, warm lamp light. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N04** · 텍스트로 생성

```
Extreme macro of a brass tonearm needle touching down on a spinning black vinyl record, grooves catching amber light, shallow depth of field. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N05** · 시작 프레임 `N05.jpg`

```
An ice cube drops into the crimson gin and tonic glass with a crisp clink, then a quick push in toward the red bottle, neon reflections on the bar. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N06** · 시작 프레임 `N06.jpg`

```
A burst of fine cold mist rises from the top of the open black can, bubbles shoot up in the iced highball glass beside it, fast snap zoom, neon flicker. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N07** · 시작 프레임 `N07.jpg`

```
Pink and red confetti bursts down in front of the bottle while out-of-focus silhouettes dance in the magenta-lit background, a party light sweeps across the glass, static camera. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N08** · 텍스트로 생성 · 인물 참조 사용

```
Top-down close-up of a hand lifting the tonearm and flipping the vinyl record over on the turntable, as it does the warm amber light in the room cools to a soft blue. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N09** · 시작 프레임 `N09.jpg`

```
Milky white sparkling makgeolli pours slowly into the white ceramic bowl in slow motion, tiny bubbles rising, soft white light, very calm. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N10** · 시작 프레임 `N10.jpg`

```
Steam curls slowly from the glass mug of hot mulled wine, rain streaks down the window behind it and the city lights blur into bokeh, very slow dolly in. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N11** · 시작 프레임 `N11.jpg`

```
Behind the whisky bottle a huge dark wave crashes against the tall sea stack and sea mist rolls across, the amber whisky glows, very slow push in, dramatic. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N12** · 시작 프레임 `N12.jpg`

```
A soft beam of warm light sweeps slowly from left to right across the six bottles on the black marble steps in an empty late-night bar, each bottle glows as it passes, static camera. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**N13** · 텍스트로 생성

```
Extreme close-up of the tonearm lifting off the slowing vinyl record, the light dims, rain visible on the window in the soft background. Cinematic neo-noir look: shot on 35mm anamorphic lens with soft horizontal flares, 2.39:1 framing with the subject centred, Kodak Vision3 500T film grain, deep shadows, crimson and teal neon practical lighting, wet reflections, shallow depth of field. Nobody drinks on screen; glasses stay untouched. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

엔드 카드 아래: ※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.

## MUON 無溫 — Table for one.

> 해 질 녘, 혼자 사는 사람이 집에 돌아온다. 불 하나를 켜고, 손으로 빚은 그릇을 꺼내, 자신을 손님처럼 대접하는 저녁. 초가 조금 녹는 동안 집은 따뜻해진다.

- 톤: 고요한 일상극 · 3막 · 낮은 고정 카메라와 빈 공간 컷
- 룩: 테이블 높이의 낮은 고정 카메라, 대칭 구도, 창가 자연광, Kodak Portra 톤(스톤·오트밀), 옅은 그레인, 1.85:1
- 소리: 음악 없음. 열쇠, 문, 가방 내려놓는 소리, 스위치, 도자기, 성냥, 촛불 — 소리가 리듬
- 음악: 음악 없음 (생활 소리만)

### 참고한 영화·광고 문법

- **일본 일상 영화의 낮은 카메라와 빈 공간 컷** — 인물이 없는 방·복도를 잠시 비추는 컷으로 시간의 흐름과 여운을 만듦. 카메라는 거의 움직이지 않음.
- **MUJI “Pleasant, Somehow” · Diptyque “Light on, time off”** — 사라는 말 대신 일상 동작과 실제에 가까운 시간. 로고는 끝에만.
- **Aesop “The Guild of Artisans”** — 흙 묻은 손으로 빚는 과정 → 만든 손과 쓰는 손을 매치컷으로 잇기.

| 컷 | 막 | 시간 | 장면 | 샷·카메라 | 전환 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|---|---|
| M01 | 1막 | 0:00–0:04 | 빈 현관, 열쇠가 돌고 문이 열리며 저녁 빛이 들어옴 | WS · 고정 · 빈 공간 컷 | 페이드 인 | — | — | 열쇠 소리, 문 열림 |
| M02 | 1막 | 0:04–0:09 | 노을빛이 정물 뒤 벽을 따라 미끄러짐 (빈 공간 컷) | MS · 고정 | 컷 | — | — | 방 안의 고요 |
| M03 | 1막 | 0:09–0:15 | 뒷모습, 가방을 내려놓고 창가에 서서 저무는 하늘을 봄 | MS · 뒤에서 · 고정 | 컷 | — | 아무것도 없지만, 따뜻한. | 가방 내려놓는 소리, 먼 새소리 |
| M04 | 2막 | 0:15–0:21 | 손이 들어와 스위치를 켜고 리넨 갓 조명이 방을 채움 | MS · 고정 | 컷 | AFTERGLOW | — | 스위치 딸깍 |
| M05 | 2막 | 0:21–0:26 | (회상) 물레 위 흰 점박이 흙을 빚는 흙 묻은 손 | CU · 고정 | 매치컷 (손 → 손) | SLOW SUPPER | 손으로 빚은 스톤웨어 | 물레 도는 소리 |
| M06 | 2막 | 0:26–0:35 | 같은 모양의 손이 완성된 흰 무광 볼을 접시 위에 내려놓음 (롱테이크) | CU · 고정 · 9초 | 매치컷 (빚는 손 → 놓는 손) | — | — | 도자기 닿는 소리 |
| M07 | 2막 | 0:35–0:39 | 유약 표면 매크로, 물레 자국 위로 빛이 흐름 | ECU · 매크로 슬라이드 | 컷 | — | — | 아주 작은 실내음 |
| M08 | 2막 | 0:39–0:45 | 성냥을 긋고 심지에 불이 붙음 | CU · 고정 | 컷 | STILL | — | 성냥 긋는 소리 |
| M09 | 2막 | 0:45–0:50 | 위에서 본 1인 식탁, 밥공기에서 김이 오르고 손이 냅킨을 접어 놓음 | 탑뷰 · 고정 | 컷 | — | — | 김 오르는 소리, 천 접는 소리 |
| M10 | 3막 | 0:50–0:55 | 뒷모습이 식탁에 앉고, 램프와 촛불 속에서 카메라가 그대로 머묾 · 초가 조금 녹음 | WS · 고정 · 타임랩스 살짝 | 디졸브 | — | — | 촛불, 고요 |
| M11 | 3막 | 0:55–1:00 | 엔드 카드 · 여기서 처음 로고와 카피 (Claude 제작) | — | 페이드 아웃 | Make room for warmth. | 온기가 머물 자리를 만들어요. | 정적 |

15초: M04(3s) → M05(2.5s) → M06(3s) → M08(3s) → M11(3.5s)

### Flow 프롬프트

**M01** · 텍스트로 생성 · 인물 참조 사용

```
Static wide shot of an empty minimal entrance hall at dusk, a key turns in the lock and the door opens, warm evening light falls across the stone floor, a person steps in seen only from behind. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M02** · 시작 프레임 `M02.jpg`

```
Late afternoon sunlight slowly slides across the plaster wall behind the still life, dust motes float in the beam, completely static. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M03** · 텍스트로 생성 · 인물 참조 사용

```
Static medium shot from behind of a person setting a canvas bag down on a wooden bench and standing still at a large window, the sky fading from amber to dusk outside. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M04** · 시작 프레임 `M04.jpg` · 인물 참조 사용

```
A hand reaches into frame and switches on the linen shade lamp, its warm glow slowly fills the dim corner, static camera. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M05** · 텍스트로 생성

```
Close-up of clay-dusted hands shaping a speckled white matte stoneware bowl on a turning potter's wheel, wet clay glistening, throwing rings forming, soft studio window light. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M06** · 시작 프레임 `M06.jpg` · 인물 참조 사용

```
A hand slowly and carefully places the speckled white matte stoneware bowl onto the stacked plates with a soft ceramic clink, then withdraws, the table rests in candlelight, static camera, unhurried long take. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M07** · 시작 프레임 `M07.jpg`

```
Macro shot gliding slowly across the matte speckled white clay and the throwing rings of the plate, soft candlelight grazes the rough unglazed surface. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M08** · 시작 프레임 `M08.jpg` · 인물 참조 사용

```
A hand strikes a match just at the edge of frame and lights the candle wick in the copper vessel, the flame grows and a thin ribbon of smoke rises, static camera. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M09** · 텍스트로 생성 · 인물 참조 사용

```
Top-down static shot of a simple table set for one with speckled white matte stoneware, steam rising from a rice bowl, a hand folds a linen napkin beside the plate, candle and lamp glow. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**M10** · 시작 프레임 `M10.jpg` · 인물 참조 사용

```
Static wide shot as a person, seen from behind, sits down at the small candlelit table, a gentle timelapse as the candle burns slightly lower and the room deepens into warm evening. Quiet cinematic look: low static camera at table height, symmetrical composition, soft natural window light, Kodak Portra film palette in warm stone and oatmeal tones, gentle film grain, 1.85:1 framing, unhurried. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

엔드 카드 아래: ※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.

## RANOK 라녹 — Nowhere to be.

> 새벽, 한 사람이 돌담 문을 열고 바다 앞 독채에 들어선다. 06:00 일출부터 22:00 파도 소리까지, 아무 일정 없이 하루가 바다와 함께 흘러간다.

- 톤: 자연광 시네마틱 · 3막 · 떠다니는 스테디캠과 와이드
- 룩: 35mm 아나모픽, 2.39:1, Fuji Eterna 톤, 골든·블루아워 자연광, 와이드 렌즈, 스테디캠으로 공간을 따라 흐름
- 소리: 내레이션 없음. 파도와 바람이 바닥에 깔리고, 문·커피·물 소리가 장면을 잇고, 마지막에 파도만
- 음악: 파도·바람 + 잔잔한 곡 1곡 (저작권 무료 음원, 소유자 선택)

### 참고한 영화·광고 문법

- **자연광 서정 영화의 카메라** — 해 질 녘·새벽의 자연광, 낮은 각도의 와이드, 인물을 따라 떠다니는 스테디캠, 대사 대신 풍경과 소리.
- **Aman 브랜드 필름** — 말이 필요 없는 감각적 필름. 정물 같은 실내, 슬로모션, 극단적 클로즈업.
- **제주 풀빌라 홍보영상 · Airbnb** — 아침 → 수영장 → 저녁의 하루 흐름, 드론으로 배치, 얼굴 없는 투숙 장면과 음악.

| 컷 | 막 | 시간 | 장면 | 샷·카메라 | 전환 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|---|---|
| R01 | 1막 | 0:00–0:05 | 새벽 드론, 바다에서 돌담 안 독채 세 동으로 내려옴 — RANOK | EWS · 드론 하강 | 페이드 인 | RANOK | 제주 서귀포 · 프라이빗 풀빌라 | 파도, 바람 |
| R02 | 1막 | 0:05–0:10 | 손이 돌담 사이 나무 문을 밀고, 카메라가 뒤따라 들어감 | MS · 스테디캠 팔로우 | 컷 | — | — | 나무 문 삐걱, 자갈 밟는 소리 |
| R03 | 1막 | 0:10–0:14 | 스테디캠이 거실로 흘러들며 통창 너머 바다가 드러남 | WS · 스테디캠 전진 | 컷 | — | — | 실내 정적 → 파도 |
| R04 | 2막 | 0:14–0:19 | 06:00 수평선 위로 해가 뜸 | EWS · 고정 · 타임랩스 | 컷 | Sea air. | 06:00 · 바다향. | 파도, 새벽 바람 |
| R05 | 2막 | 0:19–0:23 | 손이 얇은 커튼을 걷자 빛이 침대로 쏟아짐 | MS · 고정 | 컷 | — | 알람을 끄고, 파도에 눈뜨기 | 커튼 스치는 소리 |
| R06 | 2막 | 0:23–0:28 | 10:00 손이 커피잔을 내려놓고 김이 수평선 앞에서 오름 | CU → WS · 천천히 돌리 | 사운드 브리지 | Open horizon. | 10:00 · 탁 트인 수평선. | 컵 내려놓는 소리 |
| R07 | 2막 | 0:28–0:33 | 맨발이 온수풀에 천천히 들어가며 물결이 바다 쪽으로 | CU · 로우 앵글 · 슬로모션 | 컷 | — | 사계절 온수풀 | 물 찰랑임 |
| R08 | 2막 | 0:33–0:38 | 루프탑 데크에 앉은 뒷모습, 바람에 셔츠가 흔들리고 해가 짐 | WS · 고정 | 컷 | Rolling waves. | 일렁이는 파도. | 바람, 먼 파도 |
| R09 | 2막 | 0:38–0:43 | 17:00 블루아워, 실내 불이 하나씩 켜짐 | EWS · 고정 · 타임랩스 | 컷 | Nowhere to be. | 17:00 · 서둘러 갈 곳은 없어요. | 저녁 파도 |
| R10 | 2막 | 0:43–0:48 | 자쿠지 위로 김이 돌고 뒤로 어두워지는 바다 | MS · 고정 · 슬로모션 | 디졸브 | — | — | 보글거림, 파도 |
| R11 | 3막 | 0:48–0:53 | 밤의 라녹, 불 켜진 독채 세 동 | WS · 고정 | 컷 | — | 22:00 | 파도 |
| R12 | 3막 | 0:53–0:57 | 달빛 아래 파도 — 파도 소리만 | EWS · 고정 | 컷 | — | 파도 소리 | 파도 소리만 |
| R13 | 3막 | 0:57–1:00 | 엔드 카드 (Claude 제작) · 독채 3동 · 예약하기 | — | 페이드 아웃 | Let your days flow with the sea. | 당신의 하루가 바다와 함께 흐르도록. | 파도 페이드 아웃 |

15초: R01(2s) → R04(2s) → R07(2.5s) → R08(2.5s) → R09(2s) → R11(1.5s) → R13(2.5s)

### Flow 프롬프트

**R01** · 시작 프레임 `R01.jpg`

```
Aerial drone shot gliding in from the sea toward three low concrete villas inside basalt stone walls at first light, gentle descent, soft pink dawn. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R02** · 시작 프레임 `R02.jpg` · 인물 참조 사용

```
Steadicam follows a person from behind as their hand pushes open the wooden gate in the black basalt stone wall and they step through onto a gravel path, soft dawn light. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R03** · 시작 프레임 `R03.jpg`

```
Smooth steadicam glide into the minimal living room, the wall of glass ahead reveals the pool and the sea horizon, morning light. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R04** · 시작 프레임 `R04.jpg`

```
Sunrise over the sea horizon in front of the concrete villa, the sun lifts slowly, waves roll in, clouds drift in gentle timelapse, static camera. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R05** · 시작 프레임 `R05.jpg` · 인물 참조 사용

```
A hand slowly draws back the sheer curtain and morning sea light spills across the bed sheets, the sea through the glass, static camera. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R06** · 시작 프레임 `R06.jpg` · 인물 참조 사용

```
A hand sets a cup of coffee on the terrace table and steam rises against the open sea horizon, a light breeze moves the linen, slow lateral dolly, bright late morning. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R07** · 시작 프레임 `R07.jpg` · 인물 참조 사용

```
Low angle slow motion as two bare feet slip into the heated infinity pool, ripples spread toward the sea, light steam drifts. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R08** · 시작 프레임 `R08.jpg` · 인물 참조 사용

```
Wide static shot of a person seen from behind sitting on the rooftop deck at sunset, the linen shirt moving in the sea wind, the sun lowering into the horizon. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. The person is only ever seen from behind, as a silhouette, or as hands and feet; the face is never visible. Same person in every shot: dark short hair, oversized cream linen shirt. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R09** · 시작 프레임 `R09.jpg`

```
Timelapse as the sky turns to deep blue hour over the sea and the warm interior lights of the villa switch on one by one, static wide shot. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R10** · 시작 프레임 `R10.jpg`

```
Slow motion steam swirls above the round stone jacuzzi in the fading light, waves break softly on the black rocks behind. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R11** · 시작 프레임 `R11.jpg`

```
Static wide night shot of the three villas glowing warmly behind the basalt walls, the dark sea beside them, a few stars. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

**R12** · 시작 프레임 `R12.jpg`

```
Night waves roll onto the dark shore under soft moonlight, gentle foam, static camera, the only sound is the waves. Cinematic natural-light look: shot on 35mm anamorphic lens, 2.39:1 framing, Fuji Eterna film palette, golden and blue hour light, gentle film grain, wide lens, airy and contemplative. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. Audio: natural ambient sound effects only, no music, no dialogue.
```

엔드 카드 아래: ※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.
