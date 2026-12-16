# hojae-instagram

Instagram @hojae_sweetrealty + Facebook page "Hojae Lee Property" 자동 업로드.
(Sweet Realty 공식 계정은 이 시스템이 절대 건드리지 않습니다. 계정 ID가 코드에 고정되어 있음.)

## 흐름
1. Claude가 `posts/<날짜-주제>/` 폴더에 슬라이드(01.jpg …)와 `caption.txt`를 만들어 올림
2. Andy가 미리보기를 보고 "올려줘"라고 확인
3. Claude가 그 폴더에 `APPROVED` 파일을 추가해 push → GitHub Action이 인스타 캐러셀 + 페북 다중사진 게시물을 동시에 올림
   - `APPROVED`에 `publish_at: 2026-12-17T19:30:00+11:00` 줄이 있으면 그 시각까지 대기 (15분마다 점검, 모든 브랜치 대상)
   - 기본 게시 시각: 월–금 19:30, 토 09:00 (시드니). 그 시각이 지난 뒤 승인되면 바로 게시
   - 실패한 플랫폼은 최대 3번까지 자동 재시도
4. 결과(링크/오류)는 `posts/<폴더>/result.json`에 자동 저장

## 이미지 호스팅 (공개 저장소 분리)
이 저장소는 비공개로 두고, 게시 이미지(JPEG)만 공개 저장소 `ghwo34-lgtm/hojae-instagram-media`의
`posts/<slug>/`에 올립니다. **APPROVED를 넣기 전에 반드시** `python tools/sync_media.py posts/<slug>` 실행 →
이미지가 media 저장소에 push되고 `posts/<slug>/MEDIA_REF`(media 커밋)가 생깁니다. 이 파일도 같이 커밋하세요.
게시 전에 publish.py가 media 이미지 크기를 로컬과 비교해서 다르면 멈춥니다.
시험: `status/DRYRUN_REQUEST`에 `posts/<slug>` 한 줄을 써서 push → 이미지·토큰만 확인(게시 안 함).
개인정보처리방침: https://github.com/ghwo34-lgtm/hojae-instagram-media/blob/main/PRIVACY.md

## 구성
- `tools/carousel.py` — Pillow 슬라이드 헬퍼(브랜드 팔레트, Pretendard, 1080×1350). PNG(보관) + JPG(게시용, 인스타는 JPEG만 허용) 동시 저장
- `posts/<slug>/build.py` — 게시물별 이미지 생성 스크립트
- `publisher/publish_due.py` — 모든 브랜치에서 승인·예약 시각이 된 게시물을 찾아 게시
- `publisher/publish.py` — Graph API v27.0 게시 스크립트 (표준 라이브러리만 사용)
- `.github/workflows/publish.yml` — `posts/*/APPROVED` 추가 시 게시, `status/CHECK_REQUEST` 변경 시 토큰 점검만
- 수동 실행: Actions 탭 → "Publish post" → Run workflow (dry run 기본값 켜짐)

## 토큰 (Settings → Secrets and variables → Actions)
- `META_PAGE_TOKEN` (권장): 만료되지 않는 페이지 토큰
- `META_USER_TOKEN`: 60일짜리 장기 사용자 토큰. 페이지 토큰이 없으면 여기서 매번 페이지 토큰을 만들어 씀
- 토큰 상태는 `status/token-check.json`에서 확인 (토큰 값 자체는 절대 기록·출력하지 않음)

## 주의
- Meta 앱이 개발 모드면 API로 올린 페이스북 게시물이 다른 사람에게 안 보이거나 이미지가 빠질 수 있음 → 앱을 Live 모드로 전환 필요
- 인스타 API 게시 한도: 24시간에 100개(캐러셀 1개 = 1개)

## 주간 리포트 · 댓글 관리 (`.github/workflows/insights.yml`)
- **주간 리포트**: 매주 일요일 저녁(시드니 7시 무렵) 자동 생성 → `reports/LATEST.md` (지난 것은 `reports/weekly/`).
  팔로워 증감, 게시물별 도달·저장·공유, 카테고리별 성과, 팔로워 접속 시간(팔로워 100명 이상부터).
  게시물 카테고리는 `reports/categories.json`에 IG 게시물 ID별로 적어 둠(새 게시물 올릴 때 Claude가 추가).
  바로 만들고 싶으면 `status/REPORT_REQUEST`를 바꿔서 push.
- **댓글**: 하루 두 번(아침 7시·저녁 6시) 새 댓글을 모아 `comments/inbox.json`에 저장(아직 답글 안 단 것만).
  Claude가 답글 초안을 Andy에게 보여주고, Andy가 확인한 것만 `comments/outbox/<날짜-번호>.json`
  (`comment_id`, `message`, `approved_by`, `approved_at`)으로 push → 답글 게시, 결과는 같은 파일의 `result`에 기록.
  우리 게시물에 달린 댓글이 아니면 자동으로 멈춤. 바로 모으려면 `status/COMMENTS_REQUEST` 변경 후 push.
- 필요한 권한: `instagram_manage_insights`, `instagram_manage_comments` (토큰에 추가 후 `META_USER_TOKEN` 교체).
- 자동 일정(cron)은 main 브랜치에 합쳐진 뒤부터 돌아감. 리포트·댓글은 이 (비공개) 저장소에만 저장됨.
