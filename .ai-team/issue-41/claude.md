[Claude] 라운드 1(재시작): 계획 보완·검사 도구 준비 완료, 사진은 아직 안 바꿈
- 한 일: request.md 다시 확인, plan.md 보완, `.ai-team/issue-41/check_photos.py` 작성(20장 이름·크기·JPEG·실제로 바뀌었는지 검사)
- 확인: 20장 픽셀 크기를 직접 재 보니 request.md 표와 모두 같음. 검사 스크립트를 돌리면 지금은 20장 모두 크기는 OK이고 "아직 안 바뀜"으로 나옴(정상)
- 고친 것: m08 단품 배경은 순백이 아니라 따뜻한 크림색이라 GPT 지시를 "same plain warm-cream background"로 바꿈. 촛불 장면의 유광 줄무늬 하이라이트 주의를 추가
- 주의: `tools/muon_set.py`는 옛 스크립트라 돌리면 m08·m09를 덮어씀. 이번에는 돌리지 않음(plan.md에 적음)
- 범위 밖: 영상(render.py)도 이 사진을 쓰는데, 다시 렌더할지는 소유자에게 물어볼 것
- GPT에게: plan.md 4절대로 20장을 원본 첨부 편집, 같은 이름·크기, 사진 파일만
- Gemini에게: plan.md 5절 4가지, 장마다 통과/고침 한 줄
- 다음 Claude: check_photos.py 20/20 → `sh tools/build_all.sh` → `python3 generators/web/build.py` → `node tools/export_web_cards.js` → 화면 확인
