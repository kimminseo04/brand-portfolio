# 납품 매핑 (시안 → A 완성본 → B 사진)

- A: `preview/<brand>/<시안>.html` — 원본 시안과 같은 크기, 글자 포함 완성본
- B: `assets/<brand>/…` — 글자 없는 사진 원본(라벨 무지). 한 시안이 여러 장을 쓰면 모두 적음
- 원본 JPG: GPT에게 보낸 시안 내보내기(`GPT전달/<폴더>/<시안>.jpg`). 크기는 원본 JPG 픽셀 = 생성 보드 크기(`canvas.json`)로 일치 확인
총 28개 시안.

- B 사진: 장면 원본 사진(`assets/`). B 합성본: 시안과 같은 크기에서 글자만 뺀 이미지(`exports/B/`, `node tools/export_b.js . exports/B`)
- 생성: `python3 tools/manifest.py` (preview를 다시 만든 뒤 실행)

## NOCTURNE

| 원본 시안 | 원본 JPG | 크기 | A 완성본 | B 합성본 | B 사진 |
|---|---|---|---|---|---|
| `canvases/nocturne/Banner_FelizNoche.dc.html`<br>배너 · FELIZ NOCHE | `1_NOCTURNE/Banner_FelizNoche.jpg` | 1080×1080 | `preview/nocturne/Banner_FelizNoche.html` | `exports/B/nocturne/Banner_FelizNoche.jpg` | `assets/nocturne/n04_feliz.jpg` |
| `canvases/nocturne/Banner_GlowWine.dc.html`<br>배너 · GLOW WINE | `1_NOCTURNE/Banner_GlowWine.jpg` | 1080×1080 | `preview/nocturne/Banner_GlowWine.html` | `exports/B/nocturne/Banner_GlowWine.jpg` | `assets/nocturne/n06_glow.jpg` |
| `canvases/nocturne/Banner_MidnightFizz.dc.html`<br>배너 · MIDNIGHT FIZZ | `1_NOCTURNE/Banner_MidnightFizz.jpg` | 1080×1080 | `preview/nocturne/Banner_MidnightFizz.html` | `exports/B/nocturne/Banner_MidnightFizz.jpg` | `assets/nocturne/n03_fizz.jpg` |
| `canvases/nocturne/Banner_RedNoelGin.dc.html`<br>배너 · RED NOEL GIN | `1_NOCTURNE/Banner_RedNoelGin.jpg` | 1080×1080 | `preview/nocturne/Banner_RedNoelGin.html` | `exports/B/nocturne/Banner_RedNoelGin.jpg` | `assets/nocturne/n02_gin.jpg` |
| `canvases/nocturne/Banner_SnowRiot.dc.html`<br>배너 · SNOW RIOT | `1_NOCTURNE/Banner_SnowRiot.jpg` | 1080×1080 | `preview/nocturne/Banner_SnowRiot.html` | `exports/B/nocturne/Banner_SnowRiot.jpg` | `assets/nocturne/n05_snow.jpg` |
| `canvases/nocturne/Banner_Stacvore.dc.html`<br>배너 · STACVORE | `1_NOCTURNE/Banner_Stacvore.jpg` | 1080×1080 | `preview/nocturne/Banner_Stacvore.html` | `exports/B/nocturne/Banner_Stacvore.jpg` | `assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Card_01.dc.html`<br>카드뉴스 1/4 | `1_NOCTURNE/Card_01.jpg` | 1080×1350 | `preview/nocturne/Card_01.html` | `exports/B/nocturne/Card_01.jpg` | `assets/nocturne/n09_stac_glass.jpg` |
| `canvases/nocturne/Card_02.dc.html`<br>카드뉴스 2/4 | `1_NOCTURNE/Card_02.jpg` | 1080×1350 | `preview/nocturne/Card_02.html` | `exports/B/nocturne/Card_02.jpg` | `assets/nocturne/n02_gin.jpg`<br>`assets/nocturne/n03_fizz.jpg`<br>`assets/nocturne/n04_feliz.jpg` |
| `canvases/nocturne/Card_03.dc.html`<br>카드뉴스 3/4 | `1_NOCTURNE/Card_03.jpg` | 1080×1350 | `preview/nocturne/Card_03.html` | `exports/B/nocturne/Card_03.jpg` | `assets/nocturne/n05_snow.jpg`<br>`assets/nocturne/n06_glow.jpg`<br>`assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Card_04.dc.html`<br>카드뉴스 4/4 | `1_NOCTURNE/Card_04.jpg` | 1080×1350 | `preview/nocturne/Card_04.html` | `exports/B/nocturne/Card_04.jpg` | `assets/nocturne/n01_lineup.jpg` |
| `canvases/nocturne/Detail_Stacvore.dc.html`<br>상세페이지 · STACVORE | `1_NOCTURNE/Detail_Stacvore.jpg` | 860×4387 | `preview/nocturne/Detail_Stacvore.html` | `exports/B/nocturne/Detail_Stacvore.jpg` | `assets/nocturne/n07_stac.jpg`<br>`assets/nocturne/n08_stac_charcoal.jpg` |
| `canvases/nocturne/Landing.dc.html`<br>랜딩페이지 · NOCTURNE & CO. | `1_NOCTURNE/Landing.jpg` | 1440×4224 | `preview/nocturne/Landing.html` | `exports/B/nocturne/Landing.jpg` | `assets/nocturne/n01_lineup.jpg`<br>`assets/nocturne/n02_gin.jpg`<br>`assets/nocturne/n03_fizz.jpg`<br>`assets/nocturne/n04_feliz.jpg`<br>`assets/nocturne/n05_snow.jpg`<br>`assets/nocturne/n06_glow.jpg`<br>`assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Main.dc.html`<br>배너 · NOCTURNE & CO. | `1_NOCTURNE/Main.jpg` | 1080×1080 | `preview/nocturne/Main.html` | `exports/B/nocturne/Main.jpg` | `assets/nocturne/n01_lineup.jpg` |

## MUON

| 원본 시안 | 원본 JPG | 크기 | A 완성본 | B 합성본 | B 사진 |
|---|---|---|---|---|---|
| `canvases/muon/Banner_Afterglow.dc.html`<br>배너 · AFTERGLOW | `2_MUON/Banner_Afterglow.jpg` | 1080×1080 | `preview/muon/Banner_Afterglow.html` | `exports/B/muon/Banner_Afterglow.jpg` | `assets/muon/m05_afterglow_lamp.jpg` |
| `canvases/muon/Banner_SlowSupper.dc.html`<br>배너 · SLOW SUPPER | `2_MUON/Banner_SlowSupper.jpg` | 1080×1080 | `preview/muon/Banner_SlowSupper.html` | `exports/B/muon/Banner_SlowSupper.jpg` | `assets/muon/m03_supper_banner.jpg` |
| `canvases/muon/Banner_Still.dc.html`<br>배너 · STILL 캔들 | `2_MUON/Banner_Still.jpg` | 1080×1080 | `preview/muon/Banner_Still.html` | `exports/B/muon/Banner_Still.jpg` | `assets/muon/m02_still_candle.jpg` |
| `canvases/muon/Card_01.dc.html`<br>카드뉴스 1/3 | `2_MUON/Card_01.jpg` | 1080×1350 | `preview/muon/Card_01.html` | `exports/B/muon/Card_01.jpg` | `assets/muon/m03_supper_top.jpg` |
| `canvases/muon/Card_02.dc.html`<br>카드뉴스 2/3 | `2_MUON/Card_02.jpg` | 1080×1350 | `preview/muon/Card_02.html` | `exports/B/muon/Card_02.jpg` | `assets/muon/m02_still_candle.jpg`<br>`assets/muon/m04_supper_detail.jpg`<br>`assets/muon/m05_afterglow_lamp.jpg` |
| `canvases/muon/Card_03.dc.html`<br>카드뉴스 3/3 | `2_MUON/Card_03.jpg` | 1080×1350 | `preview/muon/Card_03.html` | `exports/B/muon/Card_03.jpg` | `assets/muon/m02_still_candle.jpg` |
| `canvases/muon/Detail_SlowSupper.dc.html`<br>상세페이지 · SLOW SUPPER | `2_MUON/Detail_SlowSupper.jpg` | 860×3967 | `preview/muon/Detail_SlowSupper.html` | `exports/B/muon/Detail_SlowSupper.jpg` | `assets/muon/m03_supper_top.jpg`<br>`assets/muon/m04_supper_detail.jpg` |
| `canvases/muon/Landing.dc.html`<br>랜딩페이지 · MUON | `2_MUON/Landing.jpg` | 1440×3358 | `preview/muon/Landing.html` | `exports/B/muon/Landing.jpg` | `assets/muon/m01_hero_still_life.jpg`<br>`assets/muon/m02_still_candle.jpg`<br>`assets/muon/m03_supper_top.jpg`<br>`assets/muon/m05_afterglow_lamp.jpg`<br>`assets/muon/m06_vase.jpg` |
| `canvases/muon/Main.dc.html`<br>배너 · MUON 브랜드 | `2_MUON/Main.jpg` | 1080×1080 | `preview/muon/Main.html` | `exports/B/muon/Main.jpg` | `assets/muon/m01_hero_still_life.jpg` |

## RANOK

| 원본 시안 | 원본 JPG | 크기 | A 완성본 | B 합성본 | B 사진 |
|---|---|---|---|---|---|
| `canvases/ranok/Card_01.dc.html`<br>카드뉴스 1/3 | `3_RANOK/Card_01.jpg` | 1080×1350 | `preview/ranok/Card_01.html` | `exports/B/ranok/Card_01.jpg` | `assets/ranok/r01_0600_sunrise.jpg` |
| `canvases/ranok/Card_02.dc.html`<br>카드뉴스 2/3 | `3_RANOK/Card_02.jpg` | 1080×1350 | `preview/ranok/Card_02.html` | `exports/B/ranok/Card_02.jpg` | `assets/ranok/r09_waves.jpg` |
| `canvases/ranok/Card_03.dc.html`<br>카드뉴스 3/3 | `3_RANOK/Card_03.jpg` | 1080×1350 | `preview/ranok/Card_03.html` | `exports/B/ranok/Card_03.jpg` | `assets/ranok/r04_2200_night.jpg` |
| `canvases/ranok/Detail_Ranok.dc.html`<br>상세페이지 · RANOK | `3_RANOK/Detail_Ranok.jpg` | 860×7532 | `preview/ranok/Detail_Ranok.html` | `exports/B/ranok/Detail_Ranok.jpg` | `assets/ranok/r01_0600_sunrise.jpg`<br>`assets/ranok/r02_1000_terrace.jpg`<br>`assets/ranok/r03_1700_bluehour.jpg`<br>`assets/ranok/r04_2200_night.jpg`<br>`assets/ranok/r05_horizon_room.jpg`<br>`assets/ranok/r06_tide_suite.jpg`<br>`assets/ranok/r07_salt_house.jpg`<br>`assets/ranok/r09_waves.jpg` |
| `canvases/ranok/Landing.dc.html`<br>랜딩페이지 · RANOK 예약 | `3_RANOK/Landing.jpg` | 1440×5126 | `preview/ranok/Landing.html` | `exports/B/ranok/Landing.jpg` | `assets/ranok/r01_0600_sunrise.jpg`<br>`assets/ranok/r02_1000_terrace.jpg`<br>`assets/ranok/r03_1700_bluehour.jpg`<br>`assets/ranok/r04_2200_night.jpg`<br>`assets/ranok/r05_horizon_room.jpg`<br>`assets/ranok/r06_tide_suite.jpg`<br>`assets/ranok/r07_salt_house.jpg` |
| `canvases/ranok/Main.dc.html`<br>배너 · RANOK | `3_RANOK/Main.jpg` | 1080×1080 | `preview/ranok/Main.html` | `exports/B/ranok/Main.jpg` | `assets/ranok/r03_1700_bluehour.jpg` |
