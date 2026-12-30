# 실사 영상 프롬프트 — 35컷 (Sora · Veo · Gemini 앱용)

2026-12-23, 소유자 요청. 지금 광고영상은 사진에 카메라 움직임을 입힌 임시본이에요. 소유자가 원하는 것은 **실제로 촬영한 것처럼 보이는 실사 광고**예요(참고: 소유자가 보낸 실사 위스키 광고 영상의 촬영 느낌만 참고하고, 그 브랜드의 병·로고·문구·인물은 따라 하지 않아요).
스토리와 컷 순서는 `docs/video/STORYBOARD.md`, `storyboard.json` 그대로예요. 이 문서는 각 컷을 실사로 만들기 위한 프롬프트만 바꿔요.

## 0. 공통 규칙 (모든 컷)

- **인물**: 가상 인물의 얼굴 허용(소유자 2026-12-23). 영상 AI가 만든 가상 인물만 쓰고, **실존 배우·유명인과 닮으면 안 돼요**(닮아 보이면 다시 만들기). 모두 성인(25세 이상으로 보이게).
- **주류(NOCTURNE)**: 마시는 장면 없음. 잔은 놓여 있거나 손에 들려 있을 뿐, 입에 대지 않아요(국민건강증진법). 취한 모습·과음 분위기 없음.
- **글자·로고**: 영상 안에 글자, 간판 문구, 로고, 실존 브랜드 없음. 자막·브랜드명·고지는 편집에서 넣어요. 병 라벨은 영상 AI가 글자를 망가뜨리기 쉬우니 **제품이 크게 나오는 컷은 우리 제품 사진을 시작 프레임으로 넣는 이미지→영상** 방식으로 만들어요.
- **같은 인물 유지**: 브랜드마다 아래 '인물 설정'으로 **인물 참조 이미지를 먼저 한 장** 만들고, 그 인물이 나오는 컷마다 참조로 넣어요(Veo/Flow의 Ingredients, Sora의 이미지 참조).
- **길이**: 컷마다 8초로 만들고 편집에서 필요한 길이만 잘라 써요. 화면비는 16:9로 만들어요. 15초 세로판은 16:9에서 잘라 쓰되, `세로판` 표시가 있는 컷은 9:16으로 한 번 더 만들면 더 좋아요.
- **소리**: 영상 AI 소리는 쓰지 않아요(편집에서 저작권 무료 음원·효과음).
- **파일 이름**: `<컷 번호>.mp4` (예: `N01.mp4`). 작업 A가 `exports/video/clips/`에 넣으면 그 컷이 사진 컷 대신 들어가요.
- **모든 프롬프트 끝에 붙일 문장(부정 지시)**: `No on-screen text, no logos, no brand names, no real or famous people, no children.` (NOCTURNE은 `No one drinks; glasses never touch lips.`도 붙여요.)

---

## 1. NOCTURNE & CO. — One night, six songs. (60초)

**룩(모든 컷 앞에 붙이기)**
`Photorealistic live-action commercial footage, shot on ARRI Alexa 35 with anamorphic lenses, 2.39:1, Kodak Vision3 500T film grain, crimson and teal neon, wet reflections, shallow depth of field, natural human motion, 24 fps.`

**인물 설정 (소유자 확정 12-23)**
`A fictional Korean man in his early thirties, short tousled black hair, light stubble, dark charcoal wool overcoat over a black turtleneck, silver ring on his right hand, calm and quietly amused expression.`
참조 이미지 프롬프트: 위 문장 + `Waist-up portrait in a dim bar with warm amber and teal neon light, looking slightly off camera, photorealistic, 35mm film still.`

| 컷 | 시간 | 장면 | 촬영 |
|---|---|---|---|
| N01 | 0:00–0:04 | 비 내리는 밤 골목, 우산 쓴 남자가 네온 아래로 걸어감 | 드론이 높은 곳에서 골목으로 천천히 내려옴 |
| N02 | 0:04–0:07 | 남자가 바 문을 밀고 들어감, 따뜻한 빛이 쏟아짐 | 뒤에서 따라가다 문턱을 함께 넘는 스테디캠 |
| N03 | 0:07–0:10 | LP 상자를 넘기다 한 장에서 멈추고 살짝 웃음 | 핸드헬드 클로즈업, 손에서 얼굴로 초점 이동 |
| N04 | 0:10–0:12 | 바늘이 판에 내려앉음 | 매크로, 아주 느린 푸시인 |
| N05 | 0:12–0:17 | RED NOEL GIN 병과 얼음 잔, 바텐더 손이 병을 내려놓음 | 병을 돌아가는 빠른 오빗 (시작 프레임: `assets/nocturne/n02_gin`) |
| N06 | 0:17–0:22 | MIDNIGHT FIZZ 캔, 차가운 김과 탄산 | 스냅 줌 인 (시작 프레임: `assets/nocturne/n03_fizz`) |
| N07 | 0:22–0:27 | FELIZ NOCHE 병 뒤로 춤추는 사람들, 색종이 | 사람들 사이로 지나가는 핸드헬드 (시작 프레임: `assets/nocturne/n04_feliz`) |
| N08 | 0:27–0:30 | 남자가 판을 뒤집음, 조명이 푸른빛으로 바뀜 | 위에서 내려다보는 탑뷰, 색온도 변화 |
| N09 | 0:30–0:35 | SNOW RIOT 막걸리가 흰 사발로 따라짐 | 슬로모션 클로즈업 (시작 프레임: `assets/nocturne/n05_snow`) |
| N10 | 0:35–0:40 | 창가 자리의 남자, 빗물 너머 도시 불빛, GLOW WINE 잔에서 김 | 창밖에서 안쪽으로 아주 느린 돌리 인 |
| N11 | 0:40–0:46 | STACVORE 병, 바위 기둥에 파도 | 아주 느린 푸시인 (시작 프레임: `assets/nocturne/n07_stac`) |
| N12 | 0:46–0:52 | 손님이 떠난 바, 선반 위 여섯 병 위로 빛이 지나감 | 선반을 따라 옆으로 흐르는 슬라이더 (시작 프레임: `assets/nocturne/n01_lineup`) |
| N13 | 0:52–0:55 | 바늘이 들리고 판이 멈춤, 창밖 빗소리 | 매크로 고정, 초점이 판에서 창밖 비로 |

**N01** · 세로판
`Aerial drone shot slowly descending from above wet rooftops into a narrow Seoul alley at midnight in heavy rain, red and teal neon reflected in puddles, the fictional man with a black umbrella walks away from camera toward a small glowing doorway, rain streaks in the light, steam from a vent.`

**N02**
`Steadicam follows the fictional man from behind as he folds his umbrella and pushes open a heavy wooden door with a brass handle, warm amber light and haze spill out, the camera crosses the threshold with him into a small vinyl bar, rain still falling behind.`

**N03**
`Handheld close-up of the fictional man's fingers flipping through a crate of vinyl records in a dim bar, he pauses on one sleeve with no text, the focus racks from his hand to his face as he smiles slightly, warm practical lamps and neon in the background bokeh.`

**N04** · 세로판
`Extreme macro of a turntable needle lowering onto a spinning black vinyl record, dust particles glowing in a warm side light, the stylus touches the groove, very slow push-in, shallow depth of field.`

**N05** · 세로판 · 시작 프레임 `assets/nocturne/n02_gin`
`Starting from this exact bottle, a fast smooth orbit around the crimson gin bottle on a dark marble bar as a bartender's hand sets down a crystal glass with a large clear ice cube beside it, crimson light sweeps across the glass, ice glints, the bottle and its label stay unchanged.`

**N06** · 세로판 · 시작 프레임 `assets/nocturne/n03_fizz`
`Starting from this exact can, a snap zoom toward the black can as cold vapour rolls over its top and droplets slide down, a hand cracks it open just out of focus, fizz sprays up in amber and gold bar light, the can design stays unchanged.`

**N07** · 세로판 · 시작 프레임 `assets/nocturne/n04_feliz`
`Starting from this exact pink bottle on the bar, handheld camera drifts past it into a crowd of fictional adults dancing and laughing under magenta light, confetti falling in slow motion, glasses held but nobody drinking, joyful energy.`

**N08**
`Top-down close-up of the fictional man's hand with a silver ring lifting the tonearm and flipping the vinyl record over, as he does the warm amber room light cools smoothly to deep blue, his face briefly visible at the edge of frame, calm.`

**N09** · 세로판 · 시작 프레임 `assets/nocturne/n05_snow`
`Starting from this exact white bottle, slow-motion close-up as milky white makgeolli is poured from it into a plain white ceramic bowl on a dark wooden table, soft swirl and tiny bubbles, cool blue night light from a window, the bottle stays unchanged.`

**N10** · 세로판
`Very slow dolly-in from outside a rain-streaked window toward the fictional man sitting alone at a window seat, a steaming glass of mulled red wine with an orange slice on the table in front of him, he watches the city lights blur through the rain, he does not drink, quiet, blue and amber light.`

**N11** · 세로판 · 시작 프레임 `assets/nocturne/n07_stac`
`Starting from this exact whisky bottle on a dark bar, a very slow push-in while, through the window behind it, huge waves crash against a tall black sea stack at night, spray catches the light, the bottle and its engraved label stay unchanged, majestic and quiet.`

**N12** · 세로판 · 시작 프레임 `assets/nocturne/n01_lineup`
`Late night in the empty vinyl bar after closing, a slow lateral slider move along the back shelf where six bottles stand in a row, a warm beam of light passes over them one by one, chairs turned up, the bartender's silhouette wiping the counter far behind, bottles stay unchanged.`

**N13**
`Extreme macro as the tonearm lifts and the record slows to a stop, the focus racks from the still needle to rain on the dark window behind, a single neon reflection, silence and stillness.`

---

## 2. MUON 無溫 — Table for one. (60초)

**룩**
`Photorealistic live-action lifestyle film, shot on ARRI Alexa Mini with spherical prime lenses, 1.85:1, soft natural window light then warm lamp light, Kodak Portra tones of stone, oatmeal and warm white, fine grain, calm and unhurried, natural human motion, 24 fps.`

**제품 고정 문장 (그릇·조명·캔들이 나오는 컷에 붙이기)**
`The tableware is rough matte speckled white stoneware with visible throwing rings. The lamp is a linen drum shade on a speckled oatmeal stone base. The candle is in a brushed copper-plated steel vessel.`

**인물 설정 (소유자 확정 12-23)**
`A fictional Korean woman in her late twenties, shoulder-length straight black hair tucked behind one ear, no makeup look, oatmeal knit sweater and wide linen trousers, a canvas tote bag, tired but softening expression as the evening goes on.`
참조 이미지 프롬프트: 위 문장 + `Waist-up portrait by a window at dusk in a small minimal apartment, soft warm light, photorealistic, 35mm film still.`

| 컷 | 시간 | 장면 | 촬영 |
|---|---|---|---|
| M01 | 0:00–0:04 | 퇴근한 여자가 현관문을 열고 들어옴, 어두운 집 | 현관 안쪽 고정, 문이 열리며 저녁 빛 |
| M02 | 0:04–0:09 | 노을빛이 정물 뒤 벽을 따라 미끄러짐 | 아주 느린 슬라이더 (시작 프레임: `assets/muon/m01_hero_still_life`) |
| M03 | 0:09–0:15 | 가방을 내려놓고 창가에 서서 하늘을 봄 | 뒤에서 옆으로 천천히 돌아 옆얼굴이 보임 |
| M04 | 0:15–0:21 | 스위치를 켜자 AFTERGLOW 조명이 방을 채우고 표정이 풀림 | 고정, 조명이 켜지며 얼굴에 빛 |
| M05 | 0:21–0:26 | (회상) 물레 위 흰 점박이 흙을 빚는 손 | 핸드헬드 클로즈업, 얕은 초점 |
| M06 | 0:26–0:35 | 여자가 흰 무광 볼을 접시 위에 내려놓음 | 고정 롱테이크, 테이블 높이 |
| M07 | 0:35–0:39 | 그릇 표면 매크로, 물레 자국 위로 빛 | 매크로 슬라이드 |
| M08 | 0:39–0:45 | 성냥을 그어 STILL 캔들에 불을 붙임 | 클로즈업 고정, 불빛이 얼굴을 비춤 |
| M09 | 0:45–0:50 | 위에서 본 1인 식탁, 밥에서 김, 냅킨을 접어 놓음 | 탑뷰 고정 |
| M10 | 0:50–0:55 | 식탁에 앉아 첫 숟갈 앞에서 조용히 미소 | 천천히 뒤로 빠지는 돌리 아웃, 방 전체가 보임 |

**M01** · 세로판 없음
`Static wide shot from inside a dark small apartment entrance at dusk, a key turns and the door opens, the fictional woman steps in with a canvas tote bag, warm evening light from the hallway falls across the floor, the room is dim and still, she exhales quietly.`

**M02** · 시작 프레임 `assets/muon/m01_hero_still_life`
`Starting from this exact still life, a very slow lateral slider move as golden sunset light slides across the wall behind the ceramics and candle, dust floating in the beam, no people, everything else unchanged.`

**M03**
`The fictional woman sets her tote bag on a wooden bench and stands at a large window looking at the fading amber and blue sky; the camera slowly arcs from behind her to a three-quarter profile, city lights beginning to appear, quiet.`

**M04** · 세로판 · 시작 프레임 `assets/muon/m05_afterglow_lamp`
`Starting from this exact lamp in a dim corner, the fictional woman's hand reaches in and switches it on, warm light blooms through the linen shade and fills the room, the camera tilts slightly to her face as her expression softens, static tripod.`

**M05** · 세로판
`Handheld close-up of clay-covered hands shaping speckled white clay on a spinning potter's wheel in a sunlit studio, water glistening, the throwing rings forming, shallow depth of field, warm afternoon light, hands only.`

**M06** · 세로판
`Static table-height long take as the fictional woman's hands slowly and carefully place a rough matte speckled white stoneware bowl onto stacked matching plates with a soft clink, then she withdraws, lamp light on the table, calm.`

**M07**
`Extreme macro slider gliding slowly across the rough matte speckled white stoneware surface and its throwing rings, warm candlelight grazing the texture, tiny dark speckles in the clay, no glaze shine.`

**M08** · 세로판 · 시작 프레임 `assets/muon/m02_still_candle`
`Starting from this exact copper candle, the fictional woman strikes a match at the edge of frame and lights the wick, the flame grows and gently lights her face from below as she watches it, a thin ribbon of smoke rises, the vessel stays unchanged.`

**M09**
`Top-down static shot of a small wooden table set for one with rough matte speckled white stoneware, steam rising from a bowl of rice and a bowl of soup, the fictional woman's hands fold a linen napkin and set a spoon beside the bowl, warm lamp and candlelight.`

**M10** · 시작 프레임 `assets/muon/m00_main_still_life`
`The fictional woman sits down at the small candlelit table in her warm apartment, she pauses before her first spoonful and smiles quietly to herself; the camera slowly dollies back to reveal the whole room glowing with one lamp and one candle, the city dark outside the window.`

---

## 3. RANOK 라녹 — Nowhere to be. (60초)

**룩**
`Photorealistic live-action travel film, shot on ARRI Alexa 35 with anamorphic lenses, 2.39:1, Fuji Eterna tones, natural golden-hour and blue-hour light, wide lenses, smooth steadicam and drone movement, Jeju island coast with black basalt stone walls, 24 fps.`

**인물 설정 (소유자 확정 12-23)**
`A fictional Korean couple in their early thirties: a woman with a low bun in a cream linen dress, and a man with short hair in a loose white linen shirt; relaxed, unhurried, quietly happy.`
참조 이미지 프롬프트: 위 문장 + `Full-body photo on a terrace by the sea at golden hour, natural light, photorealistic, 35mm film still.`

| 컷 | 시간 | 장면 | 촬영 |
|---|---|---|---|
| R01 | 0:00–0:05 | 새벽 바다에서 돌담 안 독채 세 동으로 | 드론이 바다 위를 날다 하강 (시작 프레임: `assets/ranok/r14_exterior_aerial`) |
| R02 | 0:05–0:10 | 두 사람이 돌담 사이 나무 문을 열고 들어감 | 뒤따라가는 스테디캠 |
| R03 | 0:10–0:14 | 거실로 흘러들며 통창 너머 바다가 드러남 | 스테디캠 전진 (시작 프레임: `assets/ranok/r16_living_poolview`) |
| R04 | 0:14–0:19 | 06:00 수평선 위로 해가 뜸 | 고정 타임랩스 (시작 프레임: `assets/ranok/r01_0600_sunrise`) |
| R05 | 0:19–0:23 | 여자가 얇은 커튼을 걷자 빛이 침대로 | 고정, 빛이 얼굴과 침대에 |
| R06 | 0:23–0:28 | 10:00 테라스에서 커피잔을 내려놓고 웃으며 바다를 봄 | 클로즈업에서 와이드로 옆 돌리 |
| R07 | 0:28–0:33 | 맨발이 온수풀에 들어가며 물결이 바다 쪽으로 | 로우 앵글 슬로모션 |
| R08 | 0:33–0:38 | 루프탑 데크에 나란히 앉은 두 사람, 해가 짐 | 천천히 빠지는 크레인/드론 |
| R09 | 0:38–0:43 | 17:00 블루아워, 실내 불이 하나씩 켜짐 | 고정 타임랩스 (시작 프레임: `assets/ranok/r03_1700_bluehour`) |
| R10 | 0:43–0:48 | 자쿠지 위로 김, 뒤로 어두워지는 바다 | 슬로모션, 아주 느린 푸시인 (시작 프레임: `assets/ranok/r11_jacuzzi`) |
| R11 | 0:48–0:53 | 밤의 라녹, 불 켜진 독채 세 동 | 드론이 천천히 뒤로 상승 (시작 프레임: `assets/ranok/r21_night_exterior`) |
| R12 | 0:53–0:57 | 달빛 아래 파도 | 고정 (시작 프레임: `assets/ranok/r09_night_waves`) |

**R01** · 세로판 · 시작 프레임 `assets/ranok/r14_exterior_aerial`
`Starting from this exact aerial view, a dawn drone flight low over the calm sea toward the Jeju coastline, then a smooth descent toward three low concrete villas inside black basalt stone walls, soft pink and blue dawn light, gentle waves, buildings stay unchanged.`

**R02**
`Steadicam follows the fictional couple from behind as the woman pushes open a wooden gate in a black basalt stone wall and they step onto a gravel path with tall silver grass moving in the wind, the man looks back and smiles, warm morning light.`

**R03** · 시작 프레임 `assets/ranok/r16_living_poolview`
`Starting from this exact living room, a smooth steadicam glide forward through the minimal concrete and wood living room toward floor-to-ceiling glass, the private pool and the open sea revealing beyond, sheer curtains moving, no people, interior unchanged.`

**R04** · 세로판 · 시작 프레임 `assets/ranok/r01_0600_sunrise`
`Starting from this exact view, a static timelapse as the sun rises over the sea horizon, the sky shifting from deep blue to gold, light spreading across the water and the villa terrace.`

**R05**
`Static medium shot as the fictional woman, just woken, draws back a sheer linen curtain and soft morning sea light spills across her face and the white bed sheets, she closes her eyes for a moment in the light, the sea visible through the glass.`

**R06**
`Close-up of the fictional man's hand setting a ceramic coffee cup on a terrace table, steam rising, then a slow lateral dolly widens to reveal the couple sitting side by side laughing quietly, the open sea horizon behind them, linen moving in the breeze, bright 10 am light.`

**R07** · 세로판
`Low-angle slow motion as two bare feet slip into a heated infinity pool, ripples spreading toward the sea horizon, light steam drifting on the water surface, morning sun sparkling, feet and legs only.`

**R08** · 세로판
`The fictional couple sit side by side on a rooftop deck at sunset, the man's linen shirt moving in the sea wind, she rests her head on his shoulder; the camera slowly cranes up and back to reveal the sun sinking into the sea and the coastline.`

**R09** · 시작 프레임 `assets/ranok/r03_1700_bluehour`
`Starting from this exact villa, a static timelapse into blue hour as interior lights switch on one by one, the sky deepening, the sea darkening, warm windows glowing.`

**R10** · 시작 프레임 `assets/ranok/r11_jacuzzi`
`Starting from this exact jacuzzi, slow-motion steam swirling over the warm water with the darkening sea behind, a very slow push-in, soft underwater light, no people.`

**R11** · 세로판 · 시작 프레임 `assets/ranok/r21_night_exterior`
`Starting from this exact night view, a drone slowly rising and pulling back from the three softly lit villas inside the stone walls, the dark sea and a starry sky opening up, calm.`

**R12** · 시작 프레임 `assets/ranok/r09_night_waves`
`Starting from this exact view, static shot of gentle waves breaking on black volcanic rocks under moonlight, silver light on the water, slow and quiet.`

---

## 4. 만든 뒤 확인할 것 (관리 세션이 검토)

- 실존 인물·유명인과 닮은 얼굴이 없는가 (닮으면 다시 만들기)
- 화면에 글자·로고·간판 문구가 없는가, 제품 병·캔·그릇·캔들 모양이 우리 제품과 같은가
- NOCTURNE: 마시는 장면이 없는가, 모두 성인으로 보이는가
- 같은 브랜드 안에서 인물이 같은 사람으로 보이는가
- MUON 그릇이 흰 무광 점박이, 캔들이 구리 도금 용기, 조명이 리넨 갓 + 점박이 오트밀 받침인가
