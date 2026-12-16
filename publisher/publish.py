#!/usr/bin/env python3
"""Publish one post folder to Instagram (@hojae_sweetrealty) and the
"Hojae Lee Property" Facebook page through the Meta Graph API.

Only the standard library is used, so the GitHub runner needs no installs.

Post folder layout (posts/<YYYY-MM-DD-slug>/):
    01.jpg, 02.jpg, ...   slides in order (JPEG only: Instagram rejects PNG)
    caption.txt           caption + hashtags (used on both IG and FB)
    APPROVED              written only after Andy confirms; triggers publishing
    result.json           written by this script (IDs, links, errors)

Usage:
    python publisher/publish.py posts/2026-12-16-intro          # publish
    python publisher/publish.py posts/2026-12-16-intro --dry-run
    python publisher/publish.py --check                         # token check

Tokens (GitHub Actions secrets), first one found wins:
    META_PAGE_TOKEN   page access token (does not expire, preferred)
    META_USER_TOKEN   long-lived user token (60 days); a page token is
                      derived from it at run time
Tokens are never printed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

GRAPH_VERSION = os.environ.get("GRAPH_VERSION", "v27.0")
GRAPH = f"https://graph.facebook.com/{GRAPH_VERSION}"

# The only accounts this tool may ever post to. The official Sweet Realty
# accounts are deliberately NOT here.
FB_PAGE_ID = "1529670193567632"         # Hojae Lee Property
IG_USER_ID = "17841438409024514"        # @hojae_sweetrealty
EXPECTED_IG_USERNAME = "hojae_sweetrealty"

REPO_ROOT = Path(__file__).resolve().parent.parent
MAX_CAPTION = 2200
MAX_HASHTAGS = 30


class GraphError(RuntimeError):
    pass


def log(msg: str) -> None:
    print(msg, flush=True)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


# --------------------------------------------------------------------------
# HTTP helpers (token goes in the body/query, URLs are never logged)
# --------------------------------------------------------------------------
def _call(method: str, path: str, token: str, params: dict | None = None) -> dict:
    params = dict(params or {})
    params["access_token"] = token
    url = f"{GRAPH}/{path.lstrip('/')}"
    data = None
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            err = json.loads(body).get("error", {})
            msg = (f"{err.get('type')} code={err.get('code')} "
                   f"sub={err.get('error_subcode')}: {err.get('message')}")
        except Exception:
            msg = body[:500]
        raise GraphError(f"{method} /{path.split('?')[0]} -> HTTP {e.code} {msg}") from None


def get(path, token, **params):
    return _call("GET", path, token, params)


def post(path, token, **params):
    return _call("POST", path, token, params)


def mask(secret: str) -> None:
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{secret}", flush=True)


# --------------------------------------------------------------------------
# Tokens
# --------------------------------------------------------------------------
def page_token() -> tuple[str, str]:
    """Return (page_token, source)."""
    tok = os.environ.get("META_PAGE_TOKEN", "").strip()
    if tok:
        mask(tok)
        return tok, "META_PAGE_TOKEN"
    user = os.environ.get("META_USER_TOKEN", "").strip()
    if not user:
        raise SystemExit("No token: add META_PAGE_TOKEN or META_USER_TOKEN "
                         "as a GitHub Actions secret.")
    mask(user)
    data = get(FB_PAGE_ID, user, fields="access_token,name")
    tok = data.get("access_token")
    if not tok:
        raise SystemExit("Could not get a page token from META_USER_TOKEN "
                         "(is the user an admin of the page?).")
    mask(tok)
    return tok, "derived from META_USER_TOKEN"


def verify_accounts(token: str) -> dict:
    page = get(FB_PAGE_ID, token, fields="id,name,instagram_business_account")
    linked = (page.get("instagram_business_account") or {}).get("id")
    ig = get(IG_USER_ID, token, fields="id,username")
    if ig.get("username") != EXPECTED_IG_USERNAME:
        raise SystemExit(f"Safety stop: IG account is @{ig.get('username')}, "
                         f"expected @{EXPECTED_IG_USERNAME}.")
    if linked and linked != IG_USER_ID:
        raise SystemExit("Safety stop: the page is linked to a different IG account.")
    return {"page_name": page.get("name"), "ig_username": ig.get("username")}


# --------------------------------------------------------------------------
# Post folder
# --------------------------------------------------------------------------
def load_post(folder: Path) -> tuple[list[Path], str]:
    slides = sorted(p for p in folder.iterdir()
                    if p.suffix.lower() in (".jpg", ".jpeg"))
    if not slides:
        raise SystemExit(f"{folder}: no .jpg slides (Instagram accepts JPEG only).")
    if len(slides) > 10:
        raise SystemExit(f"{folder}: {len(slides)} slides; Instagram allows max 10.")
    cap_file = folder / "caption.txt"
    if not cap_file.exists():
        raise SystemExit(f"{folder}: caption.txt missing.")
    caption = cap_file.read_text(encoding="utf-8").strip()
    if len(caption) > MAX_CAPTION:
        raise SystemExit(f"caption is {len(caption)} chars; max {MAX_CAPTION}.")
    tags = sum(1 for w in caption.split() if w.startswith("#"))
    if tags > MAX_HASHTAGS:
        raise SystemExit(f"caption has {tags} hashtags; max {MAX_HASHTAGS}.")
    return slides, caption


# Images are served from a separate PUBLIC repo that holds only post images
# (this repo can then be private). Path there: posts/<slug>/NN.jpg.
# posts/<slug>/MEDIA_REF pins the media-repo commit to use (written by
# tools/sync_media.py); without it the media repo's main branch is used.
MEDIA_REPO = os.environ.get("MEDIA_REPO", "ghwo34-lgtm/hojae-instagram-media")


def public_urls(slides: list[Path]) -> list[str]:
    folder = slides[0].resolve().parent
    ref_file = folder / "MEDIA_REF"
    ref = ref_file.read_text().strip() if ref_file.exists() else "main"
    return [f"https://raw.githubusercontent.com/{MEDIA_REPO}/{ref}/posts/"
            + urllib.parse.quote(f"{folder.name}/{p.name}") for p in slides]


def check_urls(urls: list[str], slides: list[Path] | None = None) -> None:
    """Each image must be reachable, JPEG, and (when known) the same size as
    the local slide, so a stale or wrong image is never published."""
    for i, u in enumerate(urls):
        want = slides[i].stat().st_size if slides else None
        for attempt in range(6):
            try:
                req = urllib.request.Request(u, method="HEAD")
                with urllib.request.urlopen(req, timeout=30) as r:
                    ctype = r.headers.get("Content-Type", "")
                    size = r.headers.get("Content-Length")
                    if r.status != 200 or "jpeg" not in ctype:
                        raise RuntimeError(f"status {r.status} type {ctype}")
                    if want and size and int(size) != want:
                        raise RuntimeError(f"size {size} != local {want}")
                    break
            except Exception as e:  # noqa: BLE001
                if attempt == 5:
                    raise SystemExit(f"Image not ready: {u} ({e}). "
                                     "Run tools/sync_media.py for this post first.")
                time.sleep(5)


# --------------------------------------------------------------------------
# Instagram
# --------------------------------------------------------------------------
def wait_container(cid: str, token: str, timeout: int = 300) -> None:
    start = time.time()
    while True:
        st = get(cid, token, fields="status_code,status").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            detail = get(cid, token, fields="status").get("status")
            raise GraphError(f"container {cid} status {st}: {detail}")
        if time.time() - start > timeout:
            raise GraphError(f"container {cid} still {st} after {timeout}s")
        time.sleep(5)


def publish_instagram(urls: list[str], caption: str, token: str) -> dict:
    if len(urls) == 1:
        c = post(f"{IG_USER_ID}/media", token, image_url=urls[0], caption=caption)
        creation = c["id"]
    else:
        children = []
        for i, u in enumerate(urls, 1):
            c = post(f"{IG_USER_ID}/media", token, image_url=u,
                     is_carousel_item="true")
            log(f"  IG item {i}/{len(urls)} container ok")
            children.append(c["id"])
        for cid in children:
            wait_container(cid, token)
        c = post(f"{IG_USER_ID}/media", token, media_type="CAROUSEL",
                 children=",".join(children), caption=caption)
        creation = c["id"]
    wait_container(creation, token)
    media = post(f"{IG_USER_ID}/media_publish", token, creation_id=creation)
    mid = media["id"]
    link = get(mid, token, fields="permalink").get("permalink")
    return {"media_id": mid, "permalink": link, "published_at": now_iso()}


# --------------------------------------------------------------------------
# Facebook page
# --------------------------------------------------------------------------
def publish_facebook(urls: list[str], caption: str, token: str) -> dict:
    if len(urls) == 1:
        r = post(f"{FB_PAGE_ID}/photos", token, url=urls[0], caption=caption,
                 published="true")
        pid = r.get("post_id") or r["id"]
    else:
        fbids = []
        for i, u in enumerate(urls, 1):
            r = post(f"{FB_PAGE_ID}/photos", token, url=u, published="false")
            log(f"  FB photo {i}/{len(urls)} uploaded")
            fbids.append(r["id"])
        params = {"message": caption}
        for i, f in enumerate(fbids):
            params[f"attached_media[{i}]"] = json.dumps({"media_fbid": f})
        r = _call("POST", f"{FB_PAGE_ID}/feed", token, params)
        pid = r["id"]
    link = get(pid, token, fields="permalink_url").get("permalink_url")
    return {"post_id": pid, "permalink": link, "published_at": now_iso()}


# --------------------------------------------------------------------------
def run_post(folder: Path, dry_run: bool) -> int:
    folder = folder.resolve()
    slides, caption = load_post(folder)
    urls = public_urls(slides)
    result_file = folder / "result.json"
    result = json.loads(result_file.read_text()) if result_file.exists() else {}

    log(f"Post: {folder.name} | {len(slides)} slide(s) | caption {len(caption)} chars")
    check_urls(urls, slides)
    log("Images reachable.")
    token, src = page_token()
    acct = verify_accounts(token)
    log(f"Token ok ({src}). Page: {acct['page_name']} | IG: @{acct['ig_username']}")
    if dry_run:
        log("Dry run: nothing published.")
        return 0

    failed = False
    for name, fn in (("instagram", publish_instagram), ("facebook", publish_facebook)):
        if name in result and "error" not in result[name]:
            log(f"{name}: already published, skipping.")
            continue
        log(f"Publishing to {name} ...")
        try:
            result[name] = fn(urls, caption, token)
            log(f"{name}: done {result[name].get('permalink')}")
        except Exception as e:  # noqa: BLE001
            failed = True
            result[name] = {"error": str(e), "failed_at": now_iso()}
            log(f"{name}: FAILED {e}")
        result_file.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return 1 if failed else 0


def run_check() -> int:
    out: dict = {"checked_at": now_iso(), "graph_version": GRAPH_VERSION}
    try:
        user = os.environ.get("META_USER_TOKEN", "").strip()
        if user:
            mask(user)
            dbg = get("debug_token", user, input_token=user).get("data", {})
            exp = dbg.get("expires_at") or 0
            out["user_token"] = {
                "valid": dbg.get("is_valid"),
                "expires_at": (dt.datetime.fromtimestamp(exp, dt.timezone.utc).isoformat()
                               if exp else "never"),
                "scopes": dbg.get("scopes"),
            }
        token, src = page_token()
        out["page_token_source"] = src
        dbg = get("debug_token", token, input_token=token).get("data", {})
        exp = dbg.get("expires_at") or 0
        out["page_token_expires_at"] = (
            dt.datetime.fromtimestamp(exp, dt.timezone.utc).isoformat() if exp else "never")
        out.update(verify_accounts(token))
        out["ig_publishing_limit"] = get(f"{IG_USER_ID}/content_publishing_limit", token,
                                         fields="config,quota_usage").get("data")
        out["ok"] = True
    except (GraphError, SystemExit) as e:
        out["ok"] = False
        out["error"] = str(e)
    status = REPO_ROOT / "status" / "token-check.json"
    status.parent.mkdir(exist_ok=True)
    status.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    log(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folders", nargs="*", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        return run_check()
    if not a.folders:
        ap.error("give a post folder or --check")
    rc = 0
    for f in a.folders:
        rc |= run_post(f, a.dry_run)
    return rc


if __name__ == "__main__":
    sys.exit(main())
