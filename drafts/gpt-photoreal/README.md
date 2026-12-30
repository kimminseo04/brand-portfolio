# GPT 실사 시안 비교

이 폴더의 네 화면은 `brief/photoreal-all`의 제작 브리프와 사용자가 보낸 기존 시안을 바탕으로 만든 비교안이다. 사진은 별도 API 키나 Figma AI 크레딧 없이 Codex 기본 이미지 생성 도구로 만들었다. 라벨·건물 간판은 비웠고, 화면 문구는 HTML로 조판했다.

| 화면 | 크기 | 사진 | 반영한 요소 |
|---|---:|---|---|
| `muon_main.html` | 1080×1080 | `assets/muon/m00_main_still_life.jpg` | 세로쓰기 無溫, 그레이지 천, 돌 좌대, 백토·구리·점박이 유약 |
| `muon_detail_top.html` | 860×1400 | `assets/muon/m03_supper_top.jpg` | 큰 세리프 워드마크, `catalog →`, `/01`, 제품 장면과 본문 |
| `ranok_hero.html` | 1440×900 | `assets/ranok/r00_main_bluehour.jpg` | 건축 사진 전체 화면, 가운데 두 줄 카피, 얇은 화살표 |
| `ranok_rooms.html` | 1440×900 | `assets/ranok/r05_horizon_room.jpg` | 큰 객실 장면, 객실명, `자세히 보기 →` |

NOCTURNE 첫 화면의 무지 병 사진은 `assets/nocturne/n00_main_hero.jpg`에 있다. 병 여섯 개를 같은 크기로 나열하는 카탈로그 구성을 버리고, 독자적인 붉은 유리병 한 개를 중심에 뒀다. 나머지 다섯 용기는 배경에 물렸다.

새 카피는 넣지 않았다. 사용자가 기존 영문 문구와 한국어 번역을 한 글자도 바꾸지 말라고 요청했다. 가격·용량·도수·숙성 연수 등 미확정 수치도 넣지 않았다. `06:00 — 22:00`과 `Horizon Room 2인`은 `docs/PROJECT_BRIEF.md`에 있는 기존 정보다.

현재 JPG 사진의 긴 변은 생성 도구의 기본 출력 크기인 1254~1672px다. 브리프의 2048px 목표에는 못 미친다. 최종 출력 시 원본 PNG를 쓸 수 있으나 업스케일만으로 새로운 디테일이 생기지는 않는다. 이 점은 최종 검토에 남긴다.

원본 시안 28장의 A/B 전수 교체, 세 브랜드 생성기 연결, 모바일 렌더 점검은 아직 완료되지 않았다. Claude의 `claude/photoreal` 브랜치에서 연결·렌더링을 진행한 뒤 서로 리뷰한다. 자동 병합하지 않는다.

