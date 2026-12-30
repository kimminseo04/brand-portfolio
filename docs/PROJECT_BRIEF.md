# 브랜드 포트폴리오 — 프로젝트 브리프

포트폴리오용 **가상 브랜드** 3그룹. 글로벌 콘셉트. 배너·상세페이지·카드뉴스·랜딩페이지·광고영상을 만든다.
이 문서는 지금까지의 대화에서 확정된 내용과 진행 상황을 정리한 것이다.

## 제작 목표 (최소 수량)

| 형식 | 최소 | 현재 |
|---|---|---|
| 배너 | 8+ | 12 (주류 7 · 홈리빙 4 · 숙소 1) |
| 상세페이지 | 3+ | 3 (STACVORE · SLOW SUPPER · RANOK) |
| 카드뉴스 | 3+ 세트 | 3세트 (주류 4장 · 홈리빙 3장 · 숙소 3장) |
| 랜딩페이지 | 2+ | 3 (그룹별 1개씩) |
| 광고영상 | 1분 1개 | **아직 없음** — 1분 3편 + 15초 숏컷 3편 계획 |

규칙
- 영어 카피에는 항상 한국어 번역을 옆에 붙인다.
- 크리스마스 버전은 만들지 않는다 (일반 카피만).
- ~~모르는 제품 정보는 자리표시자로 둔다~~ → **2026-12-10 소유자 변경:** 비슷한 실제 판매 상품의 수치를 기준으로 채운다(`docs/FACTS.md`, `generators/common/facts.py`). 할인 표현은 쓰지 않는다(홍보용).
- 주류 상세·랜딩에는 가상 브랜드 고지와 음주 경고 문구를 넣는다.
- 실제 사진이 없으므로 이미지는 코드로 그린 일러스트·그라데이션으로 대신한다 (나중에 실제 이미지로 교체 가능).

---

## 1. NOCTURNE & CO. — 주류 모회사 (6개 브랜드)

- 모회사 카피: **Pour the mood. Play the moment.** — 기분을 따르고, 순간을 연주하세요.
- 보조: **Every mood has its own song.** — 모든 기분에는 저마다의 노래가 있어요.
- 콘셉트: NOCTURNE(야상곡). 술은 밤에만 마시는 게 아니라 기분마다 다른 곡을 한 잔에 담는 것.
- 공통 톤: 블랙 #0B0B0C, 아이보리 #EDE6DA, 브라스 골드 #B08D57, Playfair Display.

| 브랜드 | 주종 | 카피 (EN — KO) | 아이덴티티 |
|---|---|---|---|
| RED NOEL GIN | 진 | Not every gin plays it safe. — 모든 진이 무난할 필요는 없죠. | Anton, #FF1F3D |
| MIDNIGHT FIZZ | 하이볼 (캔) | Crack it open. The night just started. — 캔을 따세요. 밤은 이제 시작이에요. | Bebas Neue, #E0123F + #E3C27A |
| SNOW RIOT | 막걸리 | Pure white. Then, a whisper. — 완전한 하양. 그리고, 속삭임. | Noto Serif KR Light, 흰 바탕 + 빨간 도장 #C8102E |
| GLOW WINE | 뱅쇼 | Hot wine for cold cities. — 차가운 도시를 위한 따뜻한 와인. | Archivo Black, #5A0F1F + #E8743B |
| FELIZ NOCHE | 데킬라 | Made for nights that don't end early. — 일찍 끝나지 않는 밤을 위해. | Abril Fatface, #FF3E8A + #E1062C |
| STACVORE (스탁보어) | 피트 위스키 | Pick a night. Any night. Warm, slow, and deeply smoky. — 아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게. | Cinzel + Cormorant, #0D0B0A + #8C4A1C + #B08D57 |

STACVORE 이름: 게일어 *Stac*(바위 기둥) + *Mhòr*(거대한). 아드벡 같은 느낌을 원했지만 Ard-/-beg를 베끼지 않는 조건. 웹 검색으로 같은 이름의 위스키가 없는 것을 확인했다 (후보였던 RUVAIG도 확인함).

캔버스 구성: 브랜드 배너 1 + 브랜드별 배너 6, 카드뉴스 4장 (표지 → 대담한 기분 → 고요한 기분 → 슬로건), STACVORE 상세 (860×4700), 6종 라인업 랜딩 (1440 반응형).

## 2. MUON (무온 · 無溫) — 홈리빙 (3개 라인)

- 브랜드 카피: **Make room for warmth.** — 온기가 머물 자리를 만들어요. / 아무것도 없지만, 따뜻한.
- STILL (캔들): **Stillness, scented.** — 향이 있는 고요함.
- SLOW SUPPER (테이블웨어): **Every meal is a warm welcome. Nothing more.** — 모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.
- AFTERGLOW (조명): **Just enough light to change everything.** — 모든 걸 바꾸기에 딱 충분한 빛.
- 카드뉴스: "Every meal is a warm welcome." — 혼자 먹는 저녁도 손님처럼. 나를 위한 한 끼를 5분 만에 차리는 법 (세팅 3단계).

**디자인 방향 (레퍼런스 반영 후, 현재 버전)** — `references/muon/` 참고
- 스톤 그레이지 바탕 #E7E3DB, 먹색 #2A2825, 포인트는 구리빛 #8C4F2C 하나. 어두운 톤 #1E1B18은 AFTERGLOW와 마지막 카드에만.
- 얇은 세리프 크게 (Cormorant Garamond 300), 세로쓰기 한글·한자 (Noto Serif KR), 얇은 헤어라인, `/01 CONCEPT` 식 번호 라벨, `N°01` 표기.
- 일러스트로 직접 그린 오브젝트: 점박이 유약 접시, 사엽(꽃잎) 접시, 백토 화병, 구리 캔들, 돌탑, 리넨 갓 램프 (`generators/muon/objects.py`).
- 상세: WABI-SABI 레퍼런스 구조 (큰 워드마크, `catalog →` 버튼, 제품 그리드 + `more →`, FAQ 화살표 행).
- 랜딩: SOLO 레퍼런스처럼 큰 MUON 워드마크 → 정물 장면 → ABOUT → COLLECTION → STORY.

## 3. RANOK (라녹) — 바다 앞 모던 숙소

- 카피: **Sea air. Open horizon. Rolling waves. Nowhere to be.** — 바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.
- 마무리: **Let your days flow with the sea.** — 당신의 하루가 바다와 함께 흐르도록.
- RANOK = '아침'이라는 뜻. 하루 흐름: 06:00 일출 · 10:00 테라스 브런치 · 17:00 블루아워 · 22:00 파도 소리.
- 객실: Horizon Room (기준 2·최대 3인) · Tide Suite (기준·최대 4인) · Salt House (본채+별채, 기준 4·최대 6인). 인원은 `docs/FACTS.md` 기준(2026-12-21 소유자 확정).
- 카드뉴스: "바다 앞 숙소에서 아무것도 안 하는 법" 5가지.
- "slow"는 '느림보' 느낌이라 빼고 바다 특유의 감각 4요소로 카피를 확정했다.

**디자인 방향 (레퍼런스 반영 후, 현재 버전)** — 레퍼런스: https://www.youonejae.com/kor/main/index.html (`references/ranok-youonejae/`)
- 깊은 바다 네이비 바탕 #0E1A26, 텍스트 #ECE8DF, 보조 #9AA5AA, 포인트 모래 베이지 #D8C3A0 (2026-12-23 소유자 선택: 진초록·노랑 대신). 정보 섹션만 크림 #F1EDE4. 카카오 버튼은 아이보리 #F4F0E8 + 모래 테두리.
- Marcellus (영문) + Noto Serif KR (한글) — 레퍼런스 사이트와 같은 조합.
- 액자처럼 큰 장면, 가운데 정렬 두 줄 문장, 얇은 ‹ › 화살표, "자세히 보기 →", 아이콘 숙소 정보, 일러스트 주변 지도.
- 장면은 직접 그린 일러스트 (`generators/ranok/rscenes.py`): 바다 앞 콘크리트 건물 4개 시간대, 객실 3종.
- 랜딩은 인터랙티브: 시간대 전환(화살표·버튼, 크로스페이드), 객실 슬라이더, 예약 선택(객실·박수·인원 → 예약 요청 확인 문구).

---

## 남은 작업

1. **광고영상** (시작 전) — 스토리보드 먼저.
   - RANOK 1분: 시네마틱. 06:00 → 22:00, 파도 소리와 빛의 변화.
   - NOCTURNE & CO. 1분: 빠른 템포, 비트에 맞춘 컷으로 6개 브랜드 나열. "Every mood has its own song." 으로 시작, "Pour the mood. Play the moment." 로 끝.
   - MUON 1분: 느린 ASMR. 노을 진 거실 → AFTERGLOW 램프 → SLOW SUPPER 식탁 → STILL 캔들 → 로고 "Make room for warmth."
   - 각 편의 15초 숏컷.
2. **NOCTURNE & CO. 캔버스**는 아직 레퍼런스를 받지 않은 첫 버전 — 필요하면 MUON·RANOK처럼 다시 다듬기.
3. 실제 제품·장면 이미지로 교체 (현재는 일러스트).
4. 렌더링 점검 — 지금까지는 코드로 줄 수·높이를 계산해 확인만 했다. `tools/preview.py`로 열어서 겹침·잘림 확인.
5. 포트폴리오 최종 정리 (목업, 케이스 스터디, PDF 또는 사이트).
6. 배너 사이즈 변형 (가로형, 스토리 세로형)은 필요하면 추가.

## 대화에서 버린 것들 (다시 제안하지 않기)

- 크리스마스 버전 카피 전체.
- 위스키 이름 중 아드벡과 너무 비슷한 것들 ("짭" 같아 보임), 발음이 별로였던 '스케르'.
- 테이블웨어 카피의 "고요한".
- "Slow days, flowing with the sea." (느림보 느낌).
- 위스키 카피 "24잔" (너무 많음).

- 2026-12-10 소유자 확정: STACVORE 기준컷은 GPT 버전(`n_pack_stac`, PR #16). RANOK 랜딩 안내 값(수영장 07:00–22:00, 수온 약 30°C, 전 구역 금연, 제주공항에서 차로 약 1시간) 그대로 사용.
- 2026-12-23 소유자 결정(작업 C 세션): STILL 가격 2만원대 → 29,000원. SLOW SUPPER 그릇은 전부 흰색·거친 무광 점박이 도자기(기준 `m06_vase`·`m07_grid_c`), 색 이름 "Speckled White · 점박이 백토", 사진 20장은 이슈 #41. MUON 홈 전후는 원룸만이 아니라 거실·식탁·침실도(이슈 #42, 사진이 오면 자동 교체). STILL 상세 전후는 원룸 창가 책상 자리로(이슈 #40 수정). RANOK 포인트 색: 깊은 바다 네이비 #0E1A26 + 모래 #D8C3A0. 주류 카드뉴스는 작은 글씨 삭제(큰 주제·번역·브랜드명·도수·가격·음주 고지만). 주류 랜딩·상세 상단 띠는 핫핑크 대신 버건디 #7A1C2E.
