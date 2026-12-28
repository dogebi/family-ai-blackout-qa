# family-ai-blackout-qa

「가족 행동명령서」 24문항 객관식 점검 사이트 — ko / en / zh / ja 4개 언어 + 공개 리더보드 + 관리자 페이지.

- 라이브: https://dogebi.github.io/family-ai-blackout-qa/ (ko) · `/en/` `/zh/` `/ja/` · 관리자 `/admin/`
- 원문 지침서: https://dogebi.github.io/family-ai-blackout-plan/
- 백엔드(응답 저장): https://family.cijyun.com (Cloudflare Tunnel → 로컬 FastAPI 127.0.0.1:8470)
  - `server/app.py` (FastAPI + SQLite). DB: `~/.local/share/family-qa/results.db`
  - systemd user unit: `family-qa.service`
  - 관리자 계정: `~/.config/family-qa/admin.env` 의 `FAMILY_QA_ADMIN_ID` / `FAMILY_QA_ADMIN_PASSWORD` (레포에 없음, 절대 커밋 금지). `/admin/` 에서 ID·비밀번호로 로그인 → 세션 토큰(12h)
- 기능
  - 시작 전 이름·전화번호 등록(전화번호는 공개 시 `010-****-5678` 마스킹)
  - 보기는 언제든 다시 선택 가능(변경 시 즉시 재채점·서버 기록 갱신, 전화번호당 1건 유지)
  - 정답을 맞히면 소힌트: 이 문제 정답률 + 상위 %/앞선 비율(`/api/percentile`)
  - 완료 시 서버 자동 저장 → 순위/앞선 비율, 참가자 점수 막대그래프(SVG) + 공개 순위표
  - 국가별 재난 라디오: ko=KBS 1라디오(서울 FM 97.3 / AM 711), zh=中国之声(北京 FM 106.1 / AM 639),
    ja=NHKラジオ第1(東京 AM 594kHz), en=NOAA Weather Radio 162.4–162.55MHz / BBC Radio 4 LW 198kHz
  - `/admin/` — 토큰 입력 → 전체 기록(전화번호 포함)·삭제·전체 초기화·CSV 내보내기 (noindex)
- 배포: 소스 저장소 `dogebi/family-ai-blackout-qa` + `dogebi.github.io` 허브 하위폴더 `family-ai-blackout-qa/`
- 문항: 6개 절 × 4문항 = 24문항. `scripts/build.py`가 4개 페이지 + `admin/index.html` + `server/answer_key.json` 생성.
  외부 폰트·이미지·CDN 없음. 답안은 브라우저 localStorage(`family-qa.v1.<lang>`), 프로필 `family-qa.profile`.

빌드: `python3 scripts/build.py`

API 요약
- `GET /api/health`, `/api/stats`, `/api/leaderboard`, `/api/percentile?score=N`
- `POST /api/result` `{lang,name,phone,answers[24]}` → 서버가 정답키로 채점해 저장
- 관리자(헤더 `X-Admin-Token`): `GET /api/admin/results`, `DELETE /api/admin/results/{id}`, `POST /api/admin/reset`
