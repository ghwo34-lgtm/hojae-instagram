#!/usr/bin/env python3
"""Weekly Instagram report for @hojae_sweetrealty (read-only).

Collects, through the Graph API:
  * follower count (and the change since the last saved snapshot)
  * account reach / views / follows for the last 7 days
  * per-post reach, saves, shares, likes, comments, follows
  * which content categories do best (saves + shares per reach)
  * when followers are online (only once the account has 100+ followers)

Writes:
  reports/weekly/<YYYY-MM-DD>.md     Korean report for Andy
  reports/weekly/<YYYY-MM-DD>.json   raw numbers
  reports/history.json               follower snapshots (one per run)

Categories come from reports/categories.json ({ig_media_id: {"slug", "category"}});
unknown posts are listed as "미분류".

Needs instagram_manage_insights on the token. Nothing is ever posted.
Usage: python publisher/report.py [--days 7]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from collections import defaultdict
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publish import (GraphError, IG_USER_ID, REPO_ROOT, get, log,  # noqa: E402
                     now_iso, page_token, verify_accounts)

SYD = ZoneInfo("Australia/Sydney")
# Meta reports online_followers hours in Pacific time (not documented
# precisely; the report says so and suggests checking in the IG app once).
META_TZ = ZoneInfo("America/Los_Angeles")
REPORTS = REPO_ROOT / "reports"
MEDIA_METRICS = ["reach", "saved", "shares", "likes", "comments",
                 "total_interactions", "views", "follows", "profile_visits"]


def safe(fn, *a, **kw):
    try:
        return fn(*a, **kw), None
    except GraphError as e:
        return None, str(e)


def media_insights(mid: str, token: str) -> tuple[dict, list[str]]:
    """Ask for all metrics at once; if Meta rejects one, fall back to one by one."""
    out, errors = {}, []
    data, err = safe(get, f"{mid}/insights", token, metric=",".join(MEDIA_METRICS))
    if data is not None:
        for m in data.get("data", []):
            out[m["name"]] = (m.get("values") or [{}])[0].get("value", m.get("total_value", {}).get("value"))
        return out, errors
    for metric in MEDIA_METRICS:
        data, err = safe(get, f"{mid}/insights", token, metric=metric)
        if data is None:
            errors.append(f"{metric}: {err}")
            continue
        for m in data.get("data", []):
            out[m["name"]] = (m.get("values") or [{}])[0].get("value")
    return out, errors


def account_totals(token: str, since: int, until: int) -> tuple[dict, list[str]]:
    out, errors = {}, []
    for metric in ["reach", "views", "accounts_engaged", "total_interactions",
                   "profile_links_taps"]:
        data, err = safe(get, f"{IG_USER_ID}/insights", token, metric=metric,
                         period="day", metric_type="total_value",
                         since=since, until=until)
        if data is None:
            errors.append(f"{metric}: {err}")
            continue
        for m in data.get("data", []):
            out[m["name"]] = (m.get("total_value") or {}).get("value")
    data, err = safe(get, f"{IG_USER_ID}/insights", token,
                     metric="follows_and_unfollows", period="day",
                     metric_type="total_value", breakdown="follow_type",
                     since=since, until=until)
    if data is None:
        errors.append(f"follows_and_unfollows: {err}")
    else:
        for m in data.get("data", []):
            for b in (m.get("total_value") or {}).get("breakdowns", []):
                for r in b.get("results", []):
                    key = (r.get("dimension_values") or ["?"])[0].lower()
                    out[f"follow_type_{key}"] = r.get("value")
    return out, errors


def online_hours(token: str) -> tuple[dict | None, str | None]:
    """Average online followers per Sydney hour over the last available days."""
    data, err = safe(get, f"{IG_USER_ID}/insights", token,
                     metric="online_followers", period="lifetime")
    if data is None:
        return None, err
    sums, counts = defaultdict(float), defaultdict(int)
    for m in data.get("data", []):
        for v in m.get("values", []):
            day = dt.datetime.fromisoformat(v["end_time"].replace("+0000", "+00:00"))
            for hour, n in (v.get("value") or {}).items():
                meta_dt = dt.datetime(day.year, day.month, day.day, int(hour), tzinfo=META_TZ)
                syd_h = meta_dt.astimezone(SYD).hour
                sums[syd_h] += n
                counts[syd_h] += 1
    if not sums:
        return None, "no data (Meta gives this only for accounts with 100+ followers)"
    return {h: round(sums[h] / counts[h]) for h in sorted(sums)}, None


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def short(text: str, n: int = 28) -> str:
    line = (text or "").strip().splitlines()[0] if (text or "").strip() else "(캡션 없음)"
    return line if len(line) <= n else line[: n - 1] + "…"


def rate(m: dict) -> float:
    reach = m.get("reach") or 0
    return ((m.get("saved") or 0) + (m.get("shares") or 0)) / reach * 100 if reach else 0.0


def build(days: int) -> int:
    token, _ = page_token()
    verify_accounts(token)
    now = dt.datetime.now(dt.timezone.utc)
    start = now - dt.timedelta(days=days)
    today_syd = now.astimezone(SYD).date().isoformat()
    errors: list[str] = []

    profile = get(IG_USER_ID, token, fields="username,followers_count,follows_count,media_count")
    history = load_json(REPORTS / "history.json", [])
    prev = history[-1] if history else None
    history.append({"at": now_iso(), "followers": profile.get("followers_count"),
                    "media_count": profile.get("media_count")})

    acct, errs = account_totals(token, int(start.timestamp()), int(now.timestamp()))
    errors += [f"account {e}" for e in errs]
    hours, herr = online_hours(token)

    cats = load_json(REPORTS / "categories.json", {})
    media = get(f"{IG_USER_ID}/media", token, limit=50,
                fields="id,caption,timestamp,permalink,media_type,like_count,comments_count")
    posts = []
    for item in media.get("data", []):
        ts = dt.datetime.fromisoformat(item["timestamp"].replace("+0000", "+00:00"))
        ins, errs = media_insights(item["id"], token)
        errors += [f"media {item['id']} {e}" for e in errs]
        # likes/comments also come with the media itself (no insights permission needed)
        ins.setdefault("likes", item.get("like_count"))
        ins.setdefault("comments", item.get("comments_count"))
        info = cats.get(item["id"], {})
        posts.append({
            "id": item["id"], "permalink": item.get("permalink"),
            "date": ts.astimezone(SYD).date().isoformat(),
            "this_week": ts >= start,
            "title": info.get("slug") or short(item.get("caption", "")),
            "category": info.get("category", "미분류"),
            "metrics": ins,
        })

    week = [p for p in posts if p["this_week"]]
    no_perm = sum("permission" in e for e in errors)
    by_cat = defaultdict(list)
    for p in posts:
        by_cat[p["category"]].append(p)

    # ---------------- markdown ----------------
    f_now = profile.get("followers_count")
    L = [f"# 주간 인스타 리포트 · {today_syd}", "",
         f"@{profile.get('username')} · 기간: 최근 {days}일 "
         f"({start.astimezone(SYD).date()} ~ {today_syd}, 시드니 기준)", "",
         "## 1. 팔로워"]
    if prev and prev.get("followers") is not None and f_now is not None:
        diff = f_now - prev["followers"]
        L.append(f"- 현재 **{f_now}명** (지난 리포트 대비 {diff:+d}명)")
    else:
        L.append(f"- 현재 **{f_now}명** (첫 기록이라 다음 주부터 증감이 나옵니다)")
    if "follow_type_follower" in acct or "follow_type_non_follower" in acct:
        L.append(f"- 이번 기간 새 팔로우 {acct.get('follow_type_follower', 0)} · "
                 f"언팔로우 {acct.get('follow_type_non_follower', 0)}")
    L += ["", "## 2. 계정 전체 (최근 7일)",
          f"- 도달(본 사람 수): {acct.get('reach', '—')}",
          f"- 조회수: {acct.get('views', '—')}",
          f"- 반응한 계정: {acct.get('accounts_engaged', '—')} · 총 반응: {acct.get('total_interactions', '—')}",
          f"- 프로필 링크 탭: {acct.get('profile_links_taps', '—')}", "",
          "## 3. 이번 주 게시물"]
    if week:
        L += ["| 날짜 | 게시물 | 카테고리 | 도달 | 저장 | 공유 | 좋아요 | 댓글 | 팔로우 | 저장·공유율 |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for p in sorted(week, key=lambda p: p["date"]):
            m = p["metrics"]
            L.append(f"| {p['date']} | [{p['title']}]({p['permalink']}) | {p['category']} | "
                     f"{m.get('reach', '—')} | {m.get('saved', '—')} | {m.get('shares', '—')} | "
                     f"{m.get('likes', '—')} | {m.get('comments', '—')} | {m.get('follows', '—')} | "
                     f"{rate(m):.1f}% |")
    else:
        L.append("- 이번 기간에 올린 게시물이 없어요.")
    if no_perm:
        L += ["", "> ⚠️ 도달·저장·공유 숫자는 토큰에 `instagram_manage_insights` 권한이 없어서 비어 있어요. "
                  "권한을 추가하면 다음 리포트부터 채워집니다."]
    L += ["", "## 4. 잘 되는 주제 (전체 게시물 기준)",
          "저장·공유율 = (저장+공유) ÷ 도달. '나중에 다시 볼 만한 정보'일수록 높아요.", ""]
    ranked = sorted(by_cat.items(),
                    key=lambda kv: -sum(rate(p["metrics"]) for p in kv[1]) / len(kv[1]))
    for cat, ps in ranked:
        avg_reach = sum((p["metrics"].get("reach") or 0) for p in ps) / len(ps)
        avg_rate = sum(rate(p["metrics"]) for p in ps) / len(ps)
        L.append(f"- **{cat}** ({len(ps)}개): 평균 도달 {avg_reach:.0f} · 저장·공유율 {avg_rate:.1f}%")
    top = sorted(posts, key=lambda p: -rate(p["metrics"]))[:3]
    if top:
        L += ["", "Top 3 게시물:"]
        for i, p in enumerate(top, 1):
            L.append(f"{i}. [{p['title']}]({p['permalink']}) · {rate(p['metrics']):.1f}% "
                     f"(도달 {p['metrics'].get('reach', '—')})")
    L += ["", "## 5. 팔로워가 접속하는 시간 (시드니 시간)"]
    if hours:
        best = sorted(hours, key=lambda h: -hours[h])[:3]
        L.append("- 가장 많이 접속하는 시간: " + ", ".join(f"{h}시" for h in sorted(best)))
        L.append("- 시간대별 평균 접속 팔로워: " + " · ".join(f"{h}시 {hours[h]}" for h in hours))
        L.append("- 참고: Meta가 주는 시간 기준을 시드니 시간으로 바꾼 값이에요. "
                 "인스타 앱 '인사이트 → 팔로워 → 가장 활발한 시간'과 한 번 비교해 주세요.")
    else:
        L.append(f"- 아직 데이터가 없어요: {herr}")
    if errors:
        L += ["", "<details><summary>못 가져온 항목 (기술 메모)</summary>", ""]
        uniq = {}
        for e in errors:
            key = e.split(" -> ", 1)[-1]
            uniq[key] = uniq.get(key, 0) + 1
        L += [f"- {k} ({n}건)" for k, n in list(uniq.items())[:15]]
        L += ["", "</details>"]
    L.append("")

    out = REPORTS / "weekly"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{today_syd}.md").write_text("\n".join(L), encoding="utf-8")
    (out / f"{today_syd}.json").write_text(json.dumps({
        "generated_at": now_iso(), "days": days, "profile": profile, "account": acct,
        "online_followers_sydney": hours, "posts": posts, "errors": errors,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    (REPORTS / "history.json").write_text(json.dumps(history, ensure_ascii=False, indent=2),
                                          encoding="utf-8")
    (REPORTS / "LATEST.md").write_text("\n".join(L), encoding="utf-8")
    log(f"report written: reports/weekly/{today_syd}.md ({len(posts)} posts, {len(errors)} errors)")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    sys.exit(build(ap.parse_args().days))
