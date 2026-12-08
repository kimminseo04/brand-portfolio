# 세 브랜드 광고영상 제작 시트 — 초안

목표는 NOCTURNE & CO., MUON, RANOK의 **60초 본편 각 1개와 15초 숏컷 각 1개**다. 이 문서는 장면·프롬프트 설계이며 영상 파일이 아니다. 시작 이미지는 아래 경로의 **예정 산출물**이고 현재 존재한다고 가정하지 않는다.

## 공통 제작 기준

- 60초 본편 16:9, 15초 숏컷 9:16. 화면 속 영문 카피는 확정 문구와 한국어 번역을 항상 함께 얹는다.
- Flow에는 장면 영상만 요청한다. 글자·로고·라벨은 영상 생성 뒤 기존 코드 원본에서 별도 합성해 오탈자와 허위 제품 정보를 막는다.
- 레퍼런스 사진은 분위기 참고만 한다. 결과물에는 복사·합성하지 않는다. 각 브랜드의 코드 일러스트 또는 새로 제작한 시작 이미지를 사용한다.
- 생성 전 구독 등급·남은 크레딧을 확인한다. 추가 API, 종량제 요금, 자동 결제를 사용하지 않는다. Flow와 Gemini 자동 제출은 현재 미검증이다.
- 장면당 생성물의 파일 경로·길이·버전·검토 결과를 기록한다. 파일이 없으면 완료로 표시하지 않는다.

## RANOK — 60초

빛이 06:00에서 22:00로 흐른다. 기존 `generators/ranok/rscenes.py`의 동일 건물·객실 장면을 시작 이미지의 기준으로 삼는다. 파도·바람·실내의 조용한 소리만 계획하며 음악은 확정 전이다.

| 시간 | 시작 이미지(예정) | 장면과 카메라 | Flow prompt (EN) | 한국어 번역 |
|---|---|---|---|---|
| 00–10 | `video/ranok/stills/01-sunrise.png` | 06:00, 바다 위 첫 빛. 수평선을 향해 아주 느리게 전진 | A fictional modern seaside stay at sunrise, the same concrete building facing an open horizon. Soft first light reaches the facade. Slow forward camera move, calm sea, no people, no signs, no text, cinematic natural light. | 가상의 바다 앞 현대식 숙소의 일출. 같은 콘크리트 건물이 열린 수평선을 마주한다. 첫 빛이 외벽에 닿는다. 카메라는 천천히 앞으로 이동하고 바다는 잔잔하다. 사람·간판·문자 없이 자연광으로 촬영한다. |
| 10–20 | `video/ranok/stills/02-brunch.png` | 10:00, 테라스에서 커튼과 그림자만 움직임. 왼쪽으로 짧은 슬라이드 | Morning terrace facing the sea, restrained place setting and moving linen shadow, gentle breeze. Slow lateral camera slide, consistent architecture and horizon, no people, no text, no invented amenities. | 바다를 향한 아침 테라스, 절제된 식탁과 움직이는 리넨 그림자, 부드러운 바람. 카메라는 천천히 옆으로 이동한다. 건물과 수평선을 일관되게 유지하고 사람·문자·임의 시설은 넣지 않는다. |
| 20–30 | `video/ranok/stills/03-room.png` | 객실 창에서 바다로 시선 전환. 창틀에서 수평선으로 초점 이동 | View from a minimal guest room toward the open sea. A window frame guides the eye; shift focus from the frame to the horizon. Quiet, deliberate movement, no people, no text, no added room features. | 미니멀한 객실에서 열린 바다를 본다. 창틀이 시선을 이끌고 초점을 창틀에서 수평선으로 옮긴다. 조용하고 의도적인 움직임, 사람·문자·추가 객실 시설 없음. |
| 30–40 | `video/ranok/stills/04-blue-hour.png` | 17:00 블루아워. 같은 외관의 빛만 변화, 고정 구도 | The same seaside building at blue hour, sky and sea approaching one color. Locked camera, gradual change of ambient light, subtle waves, no people, no text. | 같은 바다 앞 건물의 블루아워. 하늘과 바다가 비슷한 색이 된다. 고정 카메라에서 주변 빛이 점차 바뀌고 파도가 작게 움직인다. 사람과 문자는 없다. |
| 40–50 | `video/ranok/stills/05-night.png` | 22:00, 어둔 바다의 파도 소리와 창의 한 점 불빛. 천천히 뒤로 | Night at the same seaside stay, dark water and one restrained warm window glow. Slow pullback, waves audible in concept, no people, no signs, no text. | 같은 숙소의 밤, 어두운 바다와 절제된 창의 따뜻한 불빛 한 점. 카메라는 천천히 뒤로 이동한다. 파도 소리를 염두에 두고 사람·간판·문자는 넣지 않는다. |
| 50–60 | `video/ranok/stills/06-endcard.png` | 수평선 정지 화면 → 로고·확정 문구 합성 | A still open sea horizon at night with generous negative space for a later title overlay. Locked camera, soft wave motion only, no generated letters or logos. | 밤바다의 수평선을 정지 구도로 보여주고 나중에 문구를 합성할 여백을 둔다. 부드러운 파도만 움직이며 생성된 글자나 로고는 없다. |

마지막 자막: **Let your days flow with the sea. — 너의 하루가 바다와 함께 흐르게.** 시작 또는 중간 자막은 확정된 네 감각 문구 **Sea air. Open horizon. Rolling waves. Nowhere to be. — 바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어.**만 사용한다.

### RANOK 15초

| 시간 | 선택 컷 | 자막 |
|---|---|---|
| 00–03 | 일출 수평선 | Sea air. — 바다향. |
| 03–07 | 테라스와 객실 | Open horizon. — 탁 트인 수평선. |
| 07–11 | 블루아워에서 밤으로 | Rolling waves. — 일렁이는 파도. |
| 11–15 | 밤바다와 RANOK 로고 | Nowhere to be. — 서둘러 갈 곳은 없어. |

## NOCTURNE & CO. — 60초

여섯 브랜드가 각각 다른 빛을 갖되 공통의 어둠·잔·연기 촬영 문법으로 연결된다. `references/nocturne/`는 분위기만 참고하고 결과물에 넣지 않는다. 병과 라벨은 가상 디자인으로 새로 그린다. 비트에 맞춘 컷 편집을 계획하되 음원은 확정 전이다.

| 시간 | 시작 이미지(예정) | 장면과 카메라 | Flow prompt (EN) | 한국어 번역 |
|---|---|---|---|---|
| 00–04 | `video/nocturne/stills/01-intro.png` | 어둠에서 잔 가장자리로 앰버 빛 진입 | A single empty glass rim emerging from darkness under one warm amber light, cinematic macro, slow reveal, generous space for later title, no text or logos. | 따뜻한 앰버 빛 한 줄기 아래 어둠에서 빈 잔의 가장자리가 드러난다. 시네마틱 매크로로 천천히 보여 주고 나중에 제목을 얹을 여백을 둔다. 문자와 로고는 없다. |
| 04–12 | `video/nocturne/stills/02-red-gin.png` | RED NOEL GIN, 빨간 림 라이트와 빠른 컷 | Fictional red gin bottle and a clear glass, bold red rim light against black, quick controlled camera push, original simple label shape, no real brand likeness, no generated text. | 가상의 레드 진 병과 투명한 잔. 검은 바탕에 강한 빨간 림 라이트를 두고 카메라가 짧고 빠르게 전진한다. 독자적인 단순 라벨 형태를 쓰며 실존 브랜드와 생성 문자는 없다. |
| 12–20 | `video/nocturne/stills/03-fizz.png` | MIDNIGHT FIZZ, 캔을 따는 순간 기포와 체리빛 | Fictional canned highball opening, a few crisp bubbles catching cherry and brass light. Fast close-up with controlled splash, no legible can text, no people. | 가상의 캔 하이볼을 여는 순간, 체리빛과 브라스 빛을 받는 선명한 기포. 제어된 물보라를 가까이 빠르게 보여 주며 읽을 수 있는 캔 글자와 사람은 없다. |
| 20–28 | `video/nocturne/stills/04-feliz.png` | FELIZ NOCHE, 분홍 보케·잔의 반짝임 | Fictional tequila glass in a dark setting with pink bokeh and a sharp rim highlight. Short orbit around the glass, energetic but restrained, no party crowd, no text. | 어두운 공간의 가상 데킬라 잔, 분홍 보케와 날카로운 림 하이라이트. 잔을 짧게 회전 촬영하며 활기차지만 절제한다. 군중과 문자는 없다. |
| 28–36 | `video/nocturne/stills/05-snow.png` | SNOW RIOT, 흰 배경에 도장색 한 점, 정지 후 느린 이동 | High-key white scene for fictional makgeolli, soft white mist and one small deep red accent. Slow sideways move, generous clean space, no winter holiday symbols, no text. | 가상 막걸리를 위한 밝은 흰 장면, 부드러운 흰 안개와 짙은 빨강 한 점. 넓은 여백 속에서 천천히 옆으로 이동한다. 겨울 축제 상징과 문자는 없다. |
| 36–44 | `video/nocturne/stills/06-glow.png` | GLOW WINE, 주황 불빛이 잔을 데움 | A fictional warm wine glass under a soft orange city light, dark wine red background, gentle steam. Slow tilt toward the glass, no text, no invented ingredients. | 어두운 와인빛 바탕에서 부드러운 주황 도시 조명을 받는 가상의 따뜻한 와인 잔과 옅은 김. 카메라를 잔 쪽으로 천천히 기울인다. 문자와 임의 재료는 없다. |
| 44–52 | `video/nocturne/stills/07-stacvore.png` | STACVORE, 숯 위 병 클로즈업·구리빛 연기 | Original fictional peated whisky bottle beside charcoal texture, close crop on an original label, copper smoke and one narrow amber light. Slow macro track, no existing brand shape or lettering. | 숯 질감 옆의 독자적인 가상 피트 위스키 병. 독자적인 라벨을 가까이 자르고 구리빛 연기와 좁은 앰버 빛 한 줄기를 둔다. 천천히 매크로 이동하며 실존 브랜드의 형태와 문자는 쓰지 않는다. |
| 52–60 | `video/nocturne/stills/08-endcard.png` | 여섯 색의 빛이 중앙에 모여 로고 합성 | Six restrained colored lights fade into one dark frame with negative space for a later logo and slogan overlay. Locked camera, subtle smoke, no generated text. | 절제된 여섯 색의 빛이 어두운 한 화면으로 모이고 나중에 로고와 슬로건을 얹을 여백을 둔다. 고정 카메라, 옅은 연기, 생성 문자는 없다. |

처음 자막: **Every mood has its own song. — 모든 기분에는 저마다의 노래가 있어.** 마지막 자막: **Pour the mood. Play the moment. — 기분을 따르고, 순간을 연주해.** 각 제품 컷의 카피를 넣을 경우 `docs/PROJECT_BRIEF.md`의 해당 확정 문구와 번역만 사용한다. 가상 브랜드 고지·음주 경고를 엔드카드와 게시 설명에 유지한다.

### NOCTURNE 15초

| 시간 | 선택 컷 | 자막 |
|---|---|---|
| 00–03 | 앰버 빛과 잔 | NOCTURNE & CO. 브랜드명 |
| 03–10 | 여섯 브랜드 컷을 짧게 연결 | 브랜드명만 표시, 제품 정보 없음 |
| 10–15 | 여섯 빛의 엔드카드 | Pour the mood. Play the moment. — 기분을 따르고, 순간을 연주해. / 가상 브랜드·음주 경고 |

## MUON — 60초

느린 ASMR 박자로 조명, 식탁, 향을 한 공간에 놓는다. `generators/muon/objects.py`의 오브젝트 형태와 확정 색을 시작 이미지의 기준으로 삼는다. 리넨·도자기·스위치의 소리만 계획하며 실제 음원은 확정 전이다.

| 시간 | 시작 이미지(예정) | 장면과 카메라 | Flow prompt (EN) | 한국어 번역 |
|---|---|---|---|---|
| 00–10 | `video/muon/stills/01-room.png` | 노을의 빈 거실, 정물 쪽으로 천천히 | A quiet fictional living room at dusk, stone greige surfaces, linen and ceramic still life. Slow forward move, soft natural shadow, no people, no text, no added products. | 해 질 녘의 조용한 가상 거실. 돌빛 그레이지 표면, 리넨과 도자기 정물. 카메라가 천천히 전진하고 자연스러운 그림자가 부드럽게 드리운다. 사람·문자·추가 제품은 없다. |
| 10–22 | `video/muon/stills/02-lamp.png` | AFTERGLOW 램프 점등, 빛이 벽에 번짐 | A simple linen-shade lamp in the same greige room turns on; a warm pool of light gently expands across the wall. Locked close shot, quiet ASMR mood, no text. | 같은 그레이지 방의 단순한 리넨 갓 램프가 켜지고 따뜻한 빛이 벽으로 천천히 번진다. 고정된 근접 컷, 조용한 ASMR 분위기, 문자는 없다. |
| 22–34 | `video/muon/stills/03-table.png` | SLOW SUPPER 접시 한 장 놓기, 위에서 아래로 | A handmade speckled ceramic plate and a flower-shaped plate on a linen table, one deliberate place setting for one. Gentle overhead camera descend, no food claims, no people, no text. | 리넨 식탁 위 손으로 만든 듯한 점박이 도자 접시와 꽃잎 모양 접시, 한 사람을 위한 정성스러운 자리. 위에서 천천히 내려다본다. 음식에 대한 주장·사람·문자는 없다. |
| 34–46 | `video/muon/stills/04-candle.png` | STILL 캔들, 작은 불꽃·구리 용기 클로즈업 | A small candle in a copper vessel beside pale ceramic, a steady flame and subtle warm reflection. Slow macro slide, restrained composition, no invented scent notes, no text. | 옅은 도자기 옆 구리 용기의 작은 캔들, 흔들림이 적은 불꽃과 은은한 반사광. 절제된 구도로 천천히 매크로 이동한다. 임의 향 정보와 문자는 없다. |
| 46–54 | `video/muon/stills/05-still-life.png` | 세 라인의 정물을 한 프레임에, 카메라 정지 | Lamp, tableware and candle together in one balanced greige still life, copper accent only. Locked camera, slight light movement, no text or logos. | 램프·식기·캔들을 한 장의 균형 잡힌 그레이지 정물로 모으고 구리빛만 포인트로 쓴다. 고정 카메라와 작은 빛의 변화, 문자와 로고는 없다. |
| 54–60 | `video/muon/stills/06-endcard.png` | 여백 위 MUON 로고·확정 카피 합성 | Minimal stone greige background with a soft copper light edge and open negative space for a later brand title. Static frame, no generated text. | 부드러운 구리빛 가장자리를 가진 최소한의 돌빛 그레이지 바탕. 나중에 브랜드 제목을 얹을 여백을 두고 정지한다. 생성 문자는 없다. |

마지막 자막: **Make room for warmth. — 온기가 머물 자리를 만들어.** 개별 라인 자막을 넣을 경우 **Just enough light to change everything. — 모든 걸 바꾸기에 딱 충분한 빛.**, **Every meal is a warm welcome. Nothing more. — 모든 식사는 따뜻한 환대야. 그 이상은 필요 없어.**, **Stillness, scented. — 향이 있는 고요함.**을 그대로 쓴다.

### MUON 15초

| 시간 | 선택 컷 | 자막 |
|---|---|---|
| 00–03 | 노을 진 거실 | MUON · 무온 |
| 03–07 | AFTERGLOW 램프 | AFTERGLOW 라인명 |
| 07–11 | 식탁에서 캔들로 연결 | SLOW SUPPER · STILL 라인명 |
| 11–15 | 세 오브젝트와 엔드카드 | Make room for warmth. — 온기가 머물 자리를 만들어. |

## 제작 완료 판정

각 브랜드별로 시작 이미지 6–8개, 장면 영상, 60초/15초 편집 파일, 한영 자막, 음원 사용 근거, 모바일·데스크톱 검토 결과가 있어야 완료로 기록한다. 현재 이 파일은 **기획 초안**이며 위 미디어 산출물은 아직 없다.
