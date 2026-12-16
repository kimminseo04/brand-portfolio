[Claude] 1단계 문서·설정 완료, 임시판·콘택트 시트는 아직 렌더 못 함 (이 실행 환경에서 ffmpeg·PowerShell 실행이 권한 거부됨)
- 만든 것: `docs/video/nocturne_30s.md`(컷 표 14컷+엔드), `nocturne_30s_veo.md`(프롬프트 4개·공통 LOOK 문단), `nocturne_30s_cue.md`(120 BPM), `tools/video/nocturne_30s.json`, `tools/video/assemble-30s.ps1`(#28 것과 같은 내용으로 다시 씀, 병합 전 `git diff ai/issue-28 -- tools/video/assemble-30s.ps1`로 같은지 확인 필요)
- 구조: 고요 0–7.5초 → clip2·clip3 교차 12컷(5→1박 가속) 7.5–21.5초 → 음악 컷, 정적 21.5–26초 → 엔드 카드 26–30초. 합계 30.0초(설정상)
- 카피: "Every mood has its own song."(모든 기분에는 저마다의 노래가 있어요.), 엔드 카드 "Pour the mood. Play the moment."(기분을 따르고, 순간을 연주하세요.). 고지문은 기존 엔드 카드 원문 그대로
- 판단: 마시는 장면 없음(기존 저장소 규칙), "한 모금의 정적"은 손대지 않은 잔으로 표현
- 남은 일: `powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand nocturne -Draft` 실행 → ffprobe 30.0초 확인 → 콘택트 시트 확인
- GPT에게: plan.md "GPT 검토" 5항목. 특히 clip2(8초 연속 따르기)·clip3(중간 얼음 낙하) 타이밍 지시가 Veo에서 되는지
- Gemini에게: plan.md "Gemini 검토" 4항목. 콘택트 시트 항목은 렌더 뒤에 봐 주세요
