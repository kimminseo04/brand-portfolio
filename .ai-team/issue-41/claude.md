[Claude] 1단계: 요청 확인·계획 작성 완료
- 한 일: request.md 확인, plan.md 작성(완료 기준·분담·GPT 공통/장별 프롬프트·Gemini 검토 항목)
- 확인: 바꿀 20장 모두 `assets/muon/`에 있음. 기준 m06_vase(무광)·m07_grid_c(점) 직접 봄
- 주의점: m07_grid_c 테두리는 유약이 고여 살짝 반짝임 → 점만 가져오고 마감은 m06_vase처럼 무광 (plan.md에 명시)
- 확인: MUON 사진은 photo_grade.py 대상이 아니라 빌드 때 다시 그레이딩되지 않음. "Speckled White"/"Raw Texture" 문구는 이미 코드에 있음
- 못 한 것: 이 세션에서 python 실행이 막혀 20장 픽셀 크기는 직접 재지 못함(request.md 표 기준). 빌드·내보내기는 사진이 와야 가능
- GPT에게: plan.md 4절대로 20장 원본 편집, 같은 이름·크기, 사진 파일만
- Gemini에게: plan.md 5절 4가지 항목, 장마다 통과/고침 한 줄
- 다음 Claude: 크기·이름 검사 → `sh tools/build_all.sh` → `python3 generators/web/build.py` → `node tools/export_web_cards.js` → 확인
