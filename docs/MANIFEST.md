# 납품 매핑 (시안 → A 완성본 → B 사진)

- A: `preview/<brand>/<시안>.html` — 원본 시안과 같은 크기, 글자 포함 완성본
- B: `assets/<brand>/…` — 글자 없는 사진 원본(라벨 무지). 한 시안이 여러 장을 쓰면 모두 적음
- 생성: `python3 tools/manifest.py` (preview를 다시 만든 뒤 실행)
총 28개 시안.


## NOCTURNE

| 원본 시안 | 크기 | A 완성본 | B 사진 |
|---|---|---|---|
| `canvases/nocturne/Banner_FelizNoche.dc.html`<br>배너 · FELIZ NOCHE | 1080×1080 | `preview/nocturne/Banner_FelizNoche.html` | `assets/nocturne/n04_feliz.jpg` |
| `canvases/nocturne/Banner_GlowWine.dc.html`<br>배너 · GLOW WINE | 1080×1080 | `preview/nocturne/Banner_GlowWine.html` | `assets/nocturne/n06_glow.jpg` |
| `canvases/nocturne/Banner_MidnightFizz.dc.html`<br>배너 · MIDNIGHT FIZZ | 1080×1080 | `preview/nocturne/Banner_MidnightFizz.html` | `assets/nocturne/n03_fizz.jpg` |
| `canvases/nocturne/Banner_RedNoelGin.dc.html`<br>배너 · RED NOEL GIN | 1080×1080 | `preview/nocturne/Banner_RedNoelGin.html` | `assets/nocturne/n02_gin.jpg` |
| `canvases/nocturne/Banner_SnowRiot.dc.html`<br>배너 · SNOW RIOT | 1080×1080 | `preview/nocturne/Banner_SnowRiot.html` | `assets/nocturne/n05_snow.jpg` |
| `canvases/nocturne/Banner_Stacvore.dc.html`<br>배너 · STACVORE | 1080×1080 | `preview/nocturne/Banner_Stacvore.html` | `assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Card_01.dc.html`<br>카드뉴스 1/4 | 1080×1350 | `preview/nocturne/Card_01.html` | `assets/nocturne/n09_stac_glass.jpg` |
| `canvases/nocturne/Card_02.dc.html`<br>카드뉴스 2/4 | 1080×1350 | `preview/nocturne/Card_02.html` | `assets/nocturne/n02_gin.jpg`<br>`assets/nocturne/n03_fizz.jpg`<br>`assets/nocturne/n04_feliz.jpg` |
| `canvases/nocturne/Card_03.dc.html`<br>카드뉴스 3/4 | 1080×1350 | `preview/nocturne/Card_03.html` | `assets/nocturne/n05_snow.jpg`<br>`assets/nocturne/n06_glow.jpg`<br>`assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Card_04.dc.html`<br>카드뉴스 4/4 | 1080×1350 | `preview/nocturne/Card_04.html` | `assets/nocturne/n01_lineup.jpg` |
| `canvases/nocturne/Detail_Stacvore.dc.html`<br>상세페이지 · STACVORE | 860×4387 | `preview/nocturne/Detail_Stacvore.html` | `assets/nocturne/n07_stac.jpg`<br>`assets/nocturne/n08_stac_charcoal.jpg` |
| `canvases/nocturne/Landing.dc.html`<br>랜딩페이지 · NOCTURNE & CO. | 1440×4224 | `preview/nocturne/Landing.html` | `assets/nocturne/n01_lineup.jpg`<br>`assets/nocturne/n02_gin.jpg`<br>`assets/nocturne/n03_fizz.jpg`<br>`assets/nocturne/n04_feliz.jpg`<br>`assets/nocturne/n05_snow.jpg`<br>`assets/nocturne/n06_glow.jpg`<br>`assets/nocturne/n07_stac.jpg` |
| `canvases/nocturne/Main.dc.html`<br>배너 · NOCTURNE & CO. | 1080×1080 | `preview/nocturne/Main.html` | `assets/nocturne/n01_lineup.jpg` |

## MUON

| 원본 시안 | 크기 | A 완성본 | B 사진 |
|---|---|---|---|
| `canvases/muon/Banner_Afterglow.dc.html`<br>배너 · AFTERGLOW | 1080×1080 | `preview/muon/Banner_Afterglow.html` | `assets/muon/m05_afterglow_lamp.jpg` |
| `canvases/muon/Banner_SlowSupper.dc.html`<br>배너 · SLOW SUPPER | 1080×1080 | `preview/muon/Banner_SlowSupper.html` | `assets/muon/m03_supper_banner.jpg` |
| `canvases/muon/Banner_Still.dc.html`<br>배너 · STILL 캔들 | 1080×1080 | `preview/muon/Banner_Still.html` | `assets/muon/m02_still_candle.jpg` |
| `canvases/muon/Card_01.dc.html`<br>카드뉴스 1/3 | 1080×1350 | `preview/muon/Card_01.html` | `assets/muon/m03_supper_top.jpg` |
| `canvases/muon/Card_02.dc.html`<br>카드뉴스 2/3 | 1080×1350 | `preview/muon/Card_02.html` | `assets/muon/m02_still_candle.jpg`<br>`assets/muon/m04_supper_detail.jpg`<br>`assets/muon/m05_afterglow_lamp.jpg` |
| `canvases/muon/Card_03.dc.html`<br>카드뉴스 3/3 | 1080×1350 | `preview/muon/Card_03.html` | `assets/muon/m05_afterglow_lamp.jpg` |
| `canvases/muon/Detail_SlowSupper.dc.html`<br>상세페이지 · SLOW SUPPER | 860×4300 | `preview/muon/Detail_SlowSupper.html` | `assets/muon/m03_supper_top.jpg`<br>`assets/muon/m04_supper_detail.jpg` |
| `canvases/muon/Landing.dc.html`<br>랜딩페이지 · MUON | 1440×3500 | `preview/muon/Landing.html` | `assets/muon/m01_hero_still_life.jpg`<br>`assets/muon/m02_still_candle.jpg`<br>`assets/muon/m03_supper_top.jpg`<br>`assets/muon/m05_afterglow_lamp.jpg`<br>`assets/muon/m06_vase.jpg` |
| `canvases/muon/Main.dc.html`<br>배너 · MUON 브랜드 | 1080×1080 | `preview/muon/Main.html` | `assets/muon/m01_hero_still_life.jpg` |

## RANOK

| 원본 시안 | 크기 | A 완성본 | B 사진 |
|---|---|---|---|
| `canvases/ranok/Card_01.dc.html`<br>카드뉴스 1/3 | 1080×1350 | `preview/ranok/Card_01.html` | `assets/ranok/r01_0600_sunrise.jpg` |
| `canvases/ranok/Card_02.dc.html`<br>카드뉴스 2/3 | 1080×1350 | `preview/ranok/Card_02.html` | `assets/ranok/r09_waves.jpg` |
| `canvases/ranok/Card_03.dc.html`<br>카드뉴스 3/3 | 1080×1350 | `preview/ranok/Card_03.html` | `assets/ranok/r04_2200_night.jpg` |
| `canvases/ranok/Detail_Ranok.dc.html`<br>상세페이지 · RANOK | 860×7600 | `preview/ranok/Detail_Ranok.html` | `assets/ranok/r01_0600_sunrise.jpg`<br>`assets/ranok/r02_1000_terrace.jpg`<br>`assets/ranok/r03_1700_bluehour.jpg`<br>`assets/ranok/r04_2200_night.jpg`<br>`assets/ranok/r05_horizon_room.jpg`<br>`assets/ranok/r06_tide_suite.jpg`<br>`assets/ranok/r07_salt_house.jpg`<br>`assets/ranok/r09_waves.jpg` |
| `canvases/ranok/Landing.dc.html`<br>랜딩페이지 · RANOK 예약 | 1440×5300 | `preview/ranok/Landing.html` | `assets/ranok/r01_0600_sunrise.jpg`<br>`assets/ranok/r02_1000_terrace.jpg`<br>`assets/ranok/r03_1700_bluehour.jpg`<br>`assets/ranok/r04_2200_night.jpg`<br>`assets/ranok/r05_horizon_room.jpg`<br>`assets/ranok/r06_tide_suite.jpg`<br>`assets/ranok/r07_salt_house.jpg` |
| `canvases/ranok/Main.dc.html`<br>배너 · RANOK | 1080×1080 | `preview/ranok/Main.html` | `assets/ranok/r03_1700_bluehour.jpg` |
