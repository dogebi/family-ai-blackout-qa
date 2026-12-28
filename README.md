# family-ai-blackout-qa

「가족 행동명령서」 24문항 Q&A 점검 사이트 — ko / en / zh / ja 4개 언어.

- 라이브: https://dogebi.github.io/family-ai-blackout-qa/ (원문 지침서: https://dogebi.github.io/family-ai-blackout-plan/)
- 구성: `scripts/build.py` 하나가 4개 페이지(`index.html` ko, `en/`, `zh/`, `ja/`)를 생성.
  외부 폰트·이미지·CDN 없음. 보기 선택 → 즉시 정답·해설, 절별 점수, 최종 숙달도 판정.
  답안은 브라우저 localStorage(`family-qa.v1.<lang>`)에 저장.
- 문항: 6개 절 × 4문항 = 24문항. 근거는 『가족 행동명령서』 11개 절(정전 5분 대응, KBS 1라디오 주파수,
  물 3.8L/일·2,000kcal, 브레이크 스톤 5단계, 가족 역할·7일 타임라인).
- 배포: 소스 저장소 `dogebi/family-ai-blackout-qa` + `dogebi.github.io` 허브 하위폴더.

빌드: `python3 scripts/build.py`
