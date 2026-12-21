[Claude] #27 라운드 2 반영.
- GPT CHANGES(재렌더 필요)·Gemini APPROVE(콘티 42% 문구 갱신 권장) 모두 타당하다고 판단.
- 수정: `docs/video/muon_30s.md` 자막 그라디언트 '최대 42%' → '최대 60%(`gradient.maxAlpha` 0.60)'. JSON·큐 시트는 이미 0.60 / 23.7초로 일치.
- 막힘: 이 세션도 승인 창이 없어 셸 명령(ffmpeg/ffprobe/.ps1)이 자동 거부됨 → 임시판·콘택트 시트는 아직 옛 설정 결과.
- 소유자 요청: PC에서 `powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand muon` 1회 실행 (또는 승인 창이 있는 세션에서 다시 돌려 주세요).
- 다음 GPT: 재렌더 후 ffprobe 30.0초·900프레임과 JSON 설정 일치 확인.
- 다음 Gemini: 새 시트 9.5–13.5초 밝은 벽 위 자막, 24.5초 반전 줄 가독성 최종 판정.
- 남은 완료 기준: 재렌더 → 두 AI 최종 승인. 그 전까지 1단계 완료 아님.
