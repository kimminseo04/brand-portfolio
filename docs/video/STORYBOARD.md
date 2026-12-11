# 광고영상 스토리보드 — 60초 3편 + 15초 숏컷 3편

구글 Flow(Veo) **Frames to Video**로 컷을 만들고, Claude가 편집(자막·엔드 카드·경고 문구·15초 컷)한다.
시작 프레임: `exports/video/flow_frames/<컷>.jpg` (16:9, 1920×1080). 설정: 16:9 · 8초 · 컷당 1~2개 생성.

## NOCTURNE & CO. — Every mood has its own song.

### 실제 광고 분석

- **Johnnie Walker “Keep Walking” (Anomaly, 2021)** — 걷기에 관한 명곡 세 곡을 매시업한 30초. 음악이 이야기의 뼈대이고 편집이 박자를 따라감. ([출처](https://lbbonline.com/news/johnnie-walker-keeps-on-walking-with-musical-mash-up-spot))
- **Johnnie Walker × Damien Chazelle (2025)** — 평론에서 “뻔한 슬로모션 따르기와 잔 클로즈업” 대신 다른 방향을 택했다고 평가. ([출처](https://www.creativeboom.com/news/this-french-new-wave-take-on-sabrina-carpenter-is-genius-in-a-bottle/))
- **Hendrick's “A Most Unusual Gin” (2000–2024)** — 제품 설명보다 브랜드만의 세계(빅토리아풍 초현실)를 일관되게 밀어 기억에 남김. ([출처](https://ipa.co.uk/knowledge/case-studies/a-most-unusual-way-to-advertise-hendrick-s-gin-2000-2024/))
- **국민건강증진법 제8조의2 (2021 개정)** — 광고에서 음주 행위 묘사·음주 권장·미성년자 등장 금지, 경고 문구 필수. ([출처](https://www.ytn.co.kr/_ln/0103_202106301246082766))
- **Google YouTube ABCD** — 첫 5초 안에 브랜드, 첫 5초에 컷 2개 이상, 소리 없이도 읽히는 자막 카드. ([출처](https://www.youtube.com/intl/en_ae/ads/abcds-of-effective-video-ads))

**이번 구성에 반영**

- 음악이 뼈대: “여섯 기분 = 여섯 곡” 콘셉트 그대로 LP 한 장의 A면·B면으로 구성
- A면(대담한 기분) 컷은 6초로 빠르게, 0:23에 판을 뒤집고 B면(고요한 기분)은 7~8초로 느리게 — 템포 자체가 두 기분
- 뻔한 슬로모션 따르기 대신 제품마다 “의식 소리”(얼음, 캔, 색종이, 따르기, 김, 파도)를 박자에 맞춤
- 0:02에 워드마크, 첫 5초에 컷 3개
- 트랙 번호·이름 자막 카드로 소리 없이도 읽히게
- 마시는 장면·사람 얼굴 없음, 엔드 카드에 경고 문구

톤: 뮤직비디오형 · A면은 빠르게, 판을 뒤집으면 B면은 느리게 · 음악: 한 곡이 A면에서 빠르고, 0:23 판을 뒤집는 순간 느려지는 구성 (저작권 무료 음원, 소유자 선택). 각 제품의 “의식 소리”를 다운비트에 맞춤

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| N01 | 0:00–0:02 | 검은 화면, 바늘이 LP에 내려앉음 | 매크로, 고정 | — | — | 바늘 닿는 소리 (첫 비트) |
| N02 | 0:02–0:05 | 위에서 본 회전하는 LP, 빛이 홈을 따라 돎 — NOCTURNE & CO. 워드마크 | 탑뷰, 고정 | Every mood has its own song. | 모든 기분에는 저마다의 노래가 있어. | 레코드 잡음 + 음악 시작 |
| N03 | 0:05–0:11 | A1 RED NOEL GIN — 얼음이 잔에 “딸깍” 떨어지는 순간이 비트 | 빠른 푸시인 | Not every gin plays it safe. | 모든 진이 무난할 필요는 없지. | 얼음 딸깍 (다운비트) |
| N04 | 0:11–0:17 | A2 MIDNIGHT FIZZ — 캔 따는 “칙” 소리와 함께 탄산이 치솟음 | 스냅 줌 | Crack it open. The night just started. | 캔을 따. 밤은 이제 시작이야. | 캔 따는 소리 (다운비트) |
| N05 | 0:17–0:23 | A3 FELIZ NOCHE — 색종이가 “펑” 쏟아지며 분홍 조명이 훑음 | 고정, 빛 스윕 | Made for nights that don't end early. | 일찍 끝나지 않는 밤을 위해. | 색종이 펑 (다운비트) |
| N06 | 0:23–0:26 | 판이 천천히 멈추고 빛이 차갑게 바뀜 — 템포가 느려지며 SIDE B로 | 탑뷰, 고정 | SIDE B | 고요한 기분 | 턴테이블 멈추는 소리, 템포 다운 |
| N07 | 0:26–0:33 | B1 SNOW RIOT — 하얀 막걸리가 흰 사발로 천천히 따라짐 | 고정 | Pure white. Then, a whisper. | 완전한 하양. 그리고, 속삭임. | 조용히 따르는 소리 |
| N08 | 0:33–0:40 | B2 GLOW WINE — 잔에서 김이 천천히 오르고 도시 불빛이 반짝임 | 아주 느린 돌리 인 | Hot wine for cold cities. | 차가운 도시를 위한 따뜻한 와인. | 김 오르는 소리, 먼 도시 소음 |
| N09 | 0:40–0:48 | B3 STACVORE — 뒤편 바위 기둥에 파도가 부서지고 안개가 흐름 | 아주 느린 푸시인 | Pick a night. Any night. | 아무 밤이나 골라봐. | 거친 파도 한 번 |
| N10 | 0:48–0:54 | 여섯 병 위로 빛이 왼쪽에서 오른쪽으로 지나감 — SIX MOODS | 고정 | SIX MOODS | 여섯 가지 기분 | 곡 마무리 |
| N11 | 0:54–1:00 | 엔드 카드 (Claude 제작) · 경고 문구 | — | Pour the mood. Play the moment. | 기분을 따르고, 순간을 연주해. | 마지막 음 |

15초: N01(1s) → N03(1.5s) → N04(1.5s) → N05(1.5s) → N07(1.5s) → N08(1.5s) → N09(1.5s) → N10(2s) → N11(3s)

### Flow 프롬프트

**N01** · 텍스트로 생성 (시작 프레임 없음)

```
Extreme macro of a brass tonearm needle touching down on a spinning black vinyl record in darkness, warm amber rim light catching the grooves, shallow depth of field, cinematic. Audio: needle drop and soft crackle. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N02** · 텍스트로 생성 (시작 프레임 없음)

```
Top-down view of a black vinyl record spinning on a dark turntable, a ring of warm brass light travels around the grooves, minimal and graphic, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N03** · 시작 프레임 `N03.jpg`

```
In the first second a clear ice cube drops into the crimson gin and tonic glass with a crisp clink, then a quick confident push in toward the red bottle, glossy bar reflections, punchy and bold. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N04** · 시작 프레임 `N04.jpg`

```
In the first second a burst of fine mist sprays from the top of the open black can as if just cracked, bubbles shoot up in the iced highball glass, a fast snap zoom in, neon bar light flickers, energetic. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N05** · 시작 프레임 `N05.jpg`

```
In the first second pink and red confetti bursts down in front of the bottle, a magenta party light sweeps across and the glass glints, playful and festive, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N06** · 텍스트로 생성 (시작 프레임 없음)

```
Top-down view of the black vinyl record on a dark turntable slowing to a stop, the warm light around it dims to a soft cool glow, calm transition, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N07** · 시작 프레임 `N07.jpg`

```
Milky white sparkling makgeolli pours slowly into the white ceramic bowl, tiny bubbles rising, soft pure white daylight, very calm, static camera, quiet whisper-like sound. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N08** · 시작 프레임 `N08.jpg`

```
Steam curls slowly up from the glass mug of hot mulled wine, city lights in the window bokeh softly twinkle, very slow dolly in, warm and quiet night. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N09** · 시작 프레임 `N09.jpg`

```
Behind the whisky bottle, a dark wave crashes against the tall sea stack and sea mist drifts across, the amber whisky in the glass catches the light, very slow push in, deep and smoky. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**N10** · 시작 프레임 `N10.jpg`

```
A soft beam of warm light sweeps slowly from left to right across the six bottles on the black marble steps, each bottle glows as it passes, static camera. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.

## MUON 無溫 — Make room for warmth.

### 실제 광고 분석

- **Diptyque “Light on, time off” (2026)** — 캔들이 타는 과정을 실제 시간에 가깝게 따라가는 명상적 필름. 잘게 쪼갠 디지털 콘텐츠를 일부러 거부. ([출처](https://marketech-apac.com/diptyque-spotlights-slow-living-with-new-global-campaign-centred-on-its-signature-candle/))
- **MUJI “Pleasant, Somehow” (Kenya Hara, 2020)** — 세계의 청소 장면을 모은 30초. 사라고 말하지 않고, 로고는 맨 마지막에만. ([출처](https://www.ndc.co.jp/en/works/muji-kimochi-2020/))
- **Aesop “The Guild of Artisans” (2014)** — 흙 묻은 손으로 그릇을 빚는 과정 필름. 만드는 손이 곧 품질의 증거. ([출처](https://hypebeast.com/2014/11/aesop-guild-of-artisans-film))

**이번 구성에 반영**

- “초 하나가 타는 동안의 저녁” 한 흐름으로, 컷을 6~10초로 길게
- 사라는 말 대신 일상의 동작(불 켜기, 그릇 놓기, 성냥 긋기)을 보여주기
- 물레 위 연청 흙을 빚는 손 컷을 새로 추가 (손으로 빚은 스톤웨어)
- 자막은 제품명만 왼쪽 아래에 작게, 카피와 로고는 마지막 엔드 카드에만
- 음악 없이 생활 소리만 (ASMR)
- 15초 세로 컷은 ABCD에 맞춰 첫 화면부터 MUON 표시

톤: 초 하나가 타는 동안의 저녁 · 긴 컷 · 로고는 마지막에만 · 음악: 음악 없음. 생활 소리(스위치, 도자기, 성냥, 촛불)만

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| M01 | 0:00–0:08 | 노을빛이 벽을 따라 천천히 움직이고 먼지가 떠다님 | 고정 | — | — | 방 안의 고요, 먼 새소리 |
| M02 | 0:08–0:16 | 물레 위에서 연청 흙을 빚는 손 — 손으로 빚은 스톤웨어 | 클로즈업, 고정 | SLOW SUPPER | 손으로 빚은 스톤웨어 | 물레 도는 소리, 물기 |
| M03 | 0:16–0:24 | 방이 저물고 리넨 갓 조명이 켜짐 | 고정 → 아주 느린 푸시인 | AFTERGLOW | — | 스위치 딸깍 |
| M04 | 0:24–0:34 | 나를 위한 한 끼 — 손이 연청 볼을 접시 위에 조용히 내려놓음 (긴 컷) | 고정, 10초 롱테이크 | SLOW SUPPER | — | 도자기 닿는 소리 |
| M05 | 0:34–0:40 | 유약 표면 매크로, 물레 자국을 따라 미끄러지듯 | 매크로 슬라이드 | — | — | 아주 작은 실내음 |
| M06 | 0:40–0:48 | 성냥을 긋고 심지에 불이 붙고 연기가 피어오름 | 고정 | STILL | — | 성냥 긋는 소리 |
| M07 | 0:48–0:54 | 타임랩스로 초가 조금 녹고 방 전체가 따뜻하게 남음 | 천천히 풀백 + 타임랩스 | — | — | 촛불 소리 |
| M08 | 0:54–1:00 | 엔드 카드 (Claude 제작) · 여기서 처음 로고와 카피 | — | Make room for warmth. | 온기가 머물 자리를 만들어. | 정적 |

15초: M03(4s) → M04(4s) → M06(4s) → M08(3s)

### Flow 프롬프트

**M01** · 시작 프레임 `M01.jpg`

```
Late afternoon sunlight slowly slides across the plaster wall behind the still life, dust motes float in the beam, completely static camera, calm, quiet, ASMR. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M02** · 텍스트로 생성 (시작 프레임 없음)

```
Close-up of two hands shaping a pale grey-green clay bowl on a turning potter's wheel, wet clay glistening, throwing rings forming, soft window light, warm neutral studio, no face visible, calm and tactile. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M03** · 시작 프레임 `M03.jpg`

```
The room dims into dusk, then the linen shade lamp switches on and its warm glow slowly fills the corner, very slow push in, cosy evening. Audio: a soft switch click. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**M04** · 시작 프레임 `M04.jpg`

```
A hand slowly and carefully places the pale celadon bowl onto the stacked plates, a soft ceramic clink, the hand withdraws and the table rests in candlelight, static camera, unhurried, intimate, ASMR. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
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
Gentle timelapse as the candle burns slightly lower and the evening light deepens, slow pull back revealing the whole still life, warm and quiet. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.

## RANOK 라녹 — Let your days flow with the sea.

### 실제 광고 분석

- **Aman 브랜드 필름 (Sveti Stefan, Tokyo)** — “말이 필요 없는” 감각적 필름. 정물 같은 인테리어 컷, 슬로모션, 극단적 클로즈업. ([출처](https://lbbonline.com/news/aman-hotel-group-launches-new-york-location-with-slick-spot))
- **Airbnb “Made Possible by Hosts” (2021)** — 실제 투숙 장면 같은 사진·영상에 음악만. 대본·내레이션이 없어 어디서나 통함. ([출처](https://news.airbnb.com/made-possible-by-hosts/))
- **제주 풀빌라 홍보영상 사례 (벵가스테이·흐레 등)** — 객실의 아침 → 정원·수영장 → 저녁의 하루 흐름, 드론으로 건물 배치와 주변 풍경, 28초~1분 40초. ([출처](https://match.dropshot.io/portfolio/aeQ1braFjjKIuOlJCvBd))
- **Google YouTube ABCD** — 첫 5초에 브랜드·장소, 소리 없이 읽히는 자막, 마지막에 행동 유도. ([출처](https://www.youtube.com/intl/en_ae/ads/abcds-of-effective-video-ads))

**이번 구성에 반영**

- 드론 컷으로 시작해 첫 5초 안에 RANOK·제주 서귀포와 돌담 안 독채 배치를 보여주기
- 06:00 / 10:00 / 17:00 / 22:00 시간 자막을 장 구분처럼 써서 소리 없이도 하루 흐름이 읽히게
- 얼굴 없이 손과 발만 나오는 투숙객 시점 (커튼 걷기, 커피, 풀에 발 담그기)
- 현무암 돌담·물결 같은 질감 클로즈업을 사이사이에
- 내레이션 없이 파도 소리와 음악
- 마지막 엔드 카드에 독채 3동과 예약 행동 유도

톤: 06:00 → 22:00 하루 · 얼굴 없는 투숙객 시점 · 질감 클로즈업 · 음악: 내레이션 없음. 파도·바람 소리 위에 잔잔한 곡 1곡 (저작권 무료 음원, 소유자 선택)

| 컷 | 시간 | 장면 | 카메라 | 자막 EN | 자막 KO | 소리 |
|---|---|---|---|---|---|---|
| R01 | 0:00–0:05 | 드론이 바다 쪽에서 돌담 안 독채 세 동으로 다가감 — RANOK · 제주 서귀포 | 드론 푸시인 하강 | RANOK | 제주 서귀포 · 프라이빗 풀빌라 | 파도, 바람 |
| R02 | 0:05–0:11 | 06:00 수평선 위로 해가 뜨고 파도가 밀려옴 | 고정, 구름 타임랩스 | Sea air. | 06:00 · 바다향. | 파도, 새벽 바람 |
| R03 | 0:11–0:16 | 손이 얇은 커튼을 걷고 바다 빛이 침대로 쏟아짐 (얼굴 없음) | 고정 | — | 알람을 끄고, 파도에 눈뜨기 | 커튼 스치는 소리 |
| R04 | 0:16–0:20 | 현무암 돌담 질감 극단적 클로즈업, 빛이 훑고 지나감 | 매크로 슬라이드 | — | — | 바람 |
| R05 | 0:20–0:27 | 10:00 테라스, 손이 커피잔을 내려놓고 김이 오름 | 천천히 돌리 | Open horizon. | 10:00 · 탁 트인 수평선. | 컵 내려놓는 소리, 바람 |
| R06 | 0:27–0:34 | 발이 온수풀에 천천히 들어가며 물결이 바다 쪽으로 퍼짐 | 로우 앵글, 고정 | — | 사계절 온수풀 | 물 찰랑임 |
| R07 | 0:34–0:40 | 자쿠지 위로 김이 돌고 뒤로 파도 | 고정, 슬로모션 | Rolling waves. | 일렁이는 파도. | 보글거림, 파도 |
| R08 | 0:40–0:47 | 17:00 하늘이 블루아워로 바뀌고 실내 불이 하나씩 켜짐 | 고정, 타임랩스 | Nowhere to be. | 17:00 · 서둘러 갈 곳은 없어. | 저녁 파도 |
| R09 | 0:47–0:53 | 22:00 달빛 아래 파도 — 파도 소리만 | 고정 | — | 22:00 · 파도 소리 | 파도 소리만 |
| R10 | 0:53–1:00 | 엔드 카드 (Claude 제작) · 독채 3동 + 예약하기 | — | Let your days flow with the sea. | 너의 하루가 바다와 함께 흐르게. | 파도 |

15초: R01(2s) → R02(2s) → R06(3s) → R08(3s) → R09(2s) → R10(3s)

### Flow 프롬프트

**R01** · 시작 프레임 `R01.jpg`

```
Aerial drone shot gliding in from the sea toward three low concrete villas inside basalt stone walls at early sunrise, gentle descent, soft pink light, cinematic. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R02** · 시작 프레임 `R02.jpg`

```
Sunrise over the sea horizon in front of the concrete villa, the sun lifts slowly, waves roll in, clouds drift in gentle timelapse, static camera. Audio: waves and morning wind. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R03** · 시작 프레임 `R03.jpg`

```
A hand slowly draws back the sheer curtain and morning sea light spills across the bed sheets, the sea visible through the glass, no face visible, static camera, peaceful. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R04** · 시작 프레임 `R04.jpg`

```
Extreme close-up sliding slowly along the porous black basalt stone wall, morning light grazing its texture, a blade of grass trembles, shallow depth of field. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R05** · 시작 프레임 `R05.jpg`

```
A hand sets a cup of coffee on the terrace table and steam rises, the open sea horizon behind, a light breeze moves the linen, slow lateral dolly, bright late morning, no face visible. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R06** · 시작 프레임 `R06.jpg`

```
Low angle as two bare feet slowly slip into the heated infinity pool, ripples spread across the surface toward the sea, light steam drifts, static camera, calm and luxurious. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R07** · 시작 프레임 `R07.jpg`

```
Slow motion steam swirls above the round stone jacuzzi, waves break softly on the black rocks behind, static camera, golden light. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R08** · 시작 프레임 `R08.jpg`

```
Timelapse as the sky turns to deep blue hour over the sea and the warm interior lights of the villa switch on one by one, static wide shot, cinematic. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

**R09** · 시작 프레임 `R09.jpg`

```
Night waves roll onto the dark shore under soft moonlight, gentle foam, static camera, calm, the only sound is the waves. No on-screen text, no subtitles, no added logos; keep every label and product shape exactly as in the start frame. No people drinking.
```

엔드 카드 문구 아래: ※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.
