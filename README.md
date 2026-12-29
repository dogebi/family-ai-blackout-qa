# family-ai-blackout-qa

「가족 행동명령서」 24문항 객관식 점검 사이트 — ko / en / zh / ja 4개 언어 + 공개 리더보드 + 관리자 페이지.

- 라이브: https://dogebi.github.io/family-ai-blackout-qa/ (ko) · `/en/` `/zh/` `/ja/` · 관리자 `/admin/`
- 원문 지침서: https://dogebi.github.io/family-ai-blackout-plan/
- 백엔드(응답 저장): https://family.cijyun.com (Cloudflare Tunnel → 로컬 FastAPI 127.0.0.1:8470)
  - `server/app.py` (FastAPI + SQLite). DB: `~/.local/share/family-qa/results.db`
  - systemd user unit: `family-qa.service`
  - 관리자 계정: `~/.config/family-qa/admin.env` 의 `FAMILY_QA_ADMIN_ID` / `FAMILY_QA_ADMIN_PASSWORD` (레포에 없음, 절대 커밋 금지). `/admin/` 에서 ID·비밀번호로 로그인 → 세션 토큰(12h)
- 기능
  - (v6) 재미 요소: 정전 시나리오 분기(`scenario.html`, 엔딩 3종), 배지 컬렉션(`badges.html`, 12종), 오늘의 도전 5문항+연속일수(`daily.html`, `family-qa.daily`), 칭호 표시(만전 수호자·근접 만전·물·식량 달인·라디오 장인·시나리오 탐험가·준비 만전·가족 대원), 가족 대결 비교(가족 평균 vs 전체 평균 + `?group=` 초대 링크), 오답 복습(복구 배지, `family-qa.practice.done`)
  - 빌드: `python3 scripts/build.py && python3 scripts/build_extras.py`
  - (v5) 채점은 각 문항 **처음 선택한 답** 기준(`family-qa.first`). 이후 변경은 연습용 표시(초록/빨강)일 뿐 점수·제출·순위에는 첫 선택만 반영. 변경한 문항에는 "채점(첫 선택): 정답/오답" 표시. 오답만 보기는 채점(첫 선택) 기준으로 필터
  - (v4) 점수 분포 히스토그램, 결과 카드 PNG 저장(canvas), 첫 기록→현재 점수 성장 표시(`first_score`), 지침서 09절 자가점검(`family-plan.v2`) 합산 판정(48점), 인쇄용 문제지 4개 언어(`worksheet.html`), 핵심 요약 4개 언어(`quick.html`)
  - (v3) 답안 키 공통(`family-qa.answers` — 언어 전환해도 유지), 언어 자동 감지(root에서 navigator.language→en/zh/ja 이동, 스위처 클릭 시 `family-qa.lang` 고정)
  - (v3) PWA: `manifest.webmanifest` + `sw.js` + `icons/` — 오프라인에서도 4개 언어 페이지 열림. 제출 실패 시 `family-qa.pending`에 대기 후 연결되면 자동 전송
  - (v3) 오답만 보기 토글, 문항별 정답률 TOP5 차트(공개·admin), 가족 코드(선택)별 순위표 필터·전체 토글
  - (v3) 등록 화면 개인정보 동의 문구, admin 전화번호 기본 마스킹(+보기 토글), admin 로그인 실패 5회→60초 잠금(429)
  - 운영: SQLite WAL, `~/.hermes/scripts/family_qa_backup.sh`(매일 04:15, `~/.local/share/family-qa/backups/` 7일 보관), `family_qa_health.sh`(10분, 이상 시 알림 · 회복 시 1회 알림, 헤르메스 cron f286c9cfe19b / efbf603d60f7)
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
- 관리자(헤더 `X-Admin-Token`): `POST /api/admin/login`(ID·PW→세션 토큰 12h), `GET /api/admin/results`, `DELETE /api/admin/results/{id}`, `POST /api/admin/reset`
- `GET /api/leaderboard?group=CODE` — 가족 코드별 순위표
