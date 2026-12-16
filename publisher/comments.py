#!/usr/bin/env python3
"""Comment inbox + approved replies for @hojae_sweetrealty.

  python publisher/comments.py fetch [--days 30]
      Reads comments on recent posts and writes comments/inbox.json:
      every comment from someone else that @hojae_sweetrealty has not
      replied to yet. Read-only.

  python publisher/comments.py reply
      Posts the replies in comments/outbox/*.json that Andy approved.
      Each file:
        {"comment_id": "...", "message": "...",
         "approved_by": "Andy", "approved_at": "2026-12-16T09:00:00+11:00"}
      A file without approved_by is skipped. Before replying, the script
      checks that the comment is on one of our own posts. The result is
      written back into the same file ("result"), and a file that already
      has a successful result is never sent again.

Needs instagram_manage_comments (+ instagram_basic, pages_read_engagement).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publish import (EXPECTED_IG_USERNAME, GraphError, IG_USER_ID,  # noqa: E402
                     REPO_ROOT, get, log, now_iso, page_token, post,
                     verify_accounts)

BOX = REPO_ROOT / "comments"
MAX_REPLY = 2200


def parse_ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("+0000", "+00:00"))


def fetch(days: int) -> int:
    token, _ = page_token()
    verify_accounts(token)
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    media = get(f"{IG_USER_ID}/media", token, limit=30,
                fields="id,caption,permalink,timestamp,comments_count")
    pending, answered, errors = [], 0, []
    for m in media.get("data", []):
        if not m.get("comments_count"):
            continue
        try:
            res = get(f"{m['id']}/comments", token, limit=50,
                      fields="id,text,username,timestamp,like_count,"
                             "replies{id,text,username,timestamp}")
        except GraphError as e:
            errors.append(f"{m['id']}: {e}")
            continue
        for c in res.get("data", []):
            if c.get("username") == EXPECTED_IG_USERNAME:
                continue
            if parse_ts(c["timestamp"]) < cutoff:
                continue
            replies = (c.get("replies") or {}).get("data", [])
            if any(r.get("username") == EXPECTED_IG_USERNAME for r in replies):
                answered += 1
                continue
            pending.append({
                "comment_id": c["id"], "username": c.get("username"),
                "text": c.get("text"), "timestamp": c["timestamp"],
                "like_count": c.get("like_count"),
                "post_id": m["id"], "post_permalink": m.get("permalink"),
                "post_caption_start": (m.get("caption") or "").strip()[:80],
                "other_replies": [{"username": r.get("username"), "text": r.get("text")}
                                  for r in replies],
            })
    BOX.mkdir(exist_ok=True)
    pending.sort(key=lambda c: c["timestamp"])
    (BOX / "inbox.json").write_text(json.dumps({
        "fetched_at": now_iso(), "days": days, "unanswered": pending,
        "already_answered": answered, "errors": errors,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"inbox: {len(pending)} unanswered, {answered} answered, {len(errors)} errors")
    return 0


def own_media_ids(token: str) -> set[str]:
    media = get(f"{IG_USER_ID}/media", token, limit=100, fields="id")
    return {m["id"] for m in media.get("data", [])}


def reply() -> int:
    files = sorted((BOX / "outbox").glob("*.json"))
    todo = []
    for f in files:
        job = json.loads(f.read_text(encoding="utf-8"))
        if (job.get("result") or {}).get("ok"):
            continue
        todo.append((f, job))
    if not todo:
        log("outbox: nothing to send")
        return 0
    token, _ = page_token()
    verify_accounts(token)
    ours = own_media_ids(token)
    failed = 0
    for f, job in todo:
        res: dict = {"at": now_iso()}
        try:
            cid, msg = str(job.get("comment_id", "")), (job.get("message") or "").strip()
            if not job.get("approved_by"):
                raise ValueError("not approved (approved_by missing)")
            if not cid or not msg:
                raise ValueError("comment_id or message missing")
            if len(msg) > MAX_REPLY:
                raise ValueError(f"message too long ({len(msg)})")
            c = get(cid, token, fields="id,username,media{id}")
            if (c.get("media") or {}).get("id") not in ours:
                raise ValueError("safety stop: comment is not on one of our posts")
            r = post(f"{cid}/replies", token, message=msg)
            res.update(ok=True, reply_id=r.get("id"), to_username=c.get("username"))
            log(f"{f.name}: replied ({r.get('id')})")
        except (GraphError, ValueError) as e:
            failed += 1
            res.update(ok=False, error=str(e))
            log(f"{f.name}: FAILED {e}")
        job["result"] = res
        f.write_text(json.dumps(job, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["fetch", "reply"])
    ap.add_argument("--days", type=int, default=30)
    a = ap.parse_args()
    sys.exit(fetch(a.days) if a.action == "fetch" else reply())
