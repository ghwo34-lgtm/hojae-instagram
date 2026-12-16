#!/usr/bin/env python3
"""Publish every approved post that is due, on any branch of the repo.

Posts live in posts/<slug>/ on whatever branch the drafting session pushed
to. A post is queued when it has an APPROVED file. APPROVED may contain a
line like

    publish_at: 2026-12-17T19:30:00+11:00

and is then held until that time (GitHub's scheduler can run a few minutes
late). Without publish_at it is due immediately.

A platform counts as done when posts/<slug>/result.json on ANY branch has an
entry for it without "error". Failed platforms are retried at most
MAX_ATTEMPTS times in total, then left for a human.

For each due post: check out its branch in a worktree, run publish.py with
the image URLs pinned to that branch's commit, then commit result.json back
to that same branch.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_ATTEMPTS = 3
PLATFORMS = ("instagram", "facebook")


def git(*args: str, cwd: Path = ROOT, check: bool = True) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def show(ref: str, path: str) -> str | None:
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT,
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def parse_publish_at(text: str) -> dt.datetime | None:
    m = re.search(r"^\s*publish_at\s*:\s*(\S+)", text, re.M)
    if not m:
        return None
    t = dt.datetime.fromisoformat(m.group(1).replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError(f"publish_at without timezone: {m.group(1)}")
    return t


def scan() -> dict:
    git("fetch", "--prune", "origin", "+refs/heads/*:refs/remotes/origin/*")
    branches = [b.strip() for b in git(
        "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").split()
        if b.strip() not in ("origin", "origin/HEAD")]
    posts: dict = {}
    for ref in branches:
        names = git("ls-tree", "-r", "--name-only", ref, "--", "posts").split()
        for path in names:
            m = re.fullmatch(r"posts/([^/]+)/(APPROVED|result\.json)", path)
            if not m:
                continue
            slug, kind = m.groups()
            p = posts.setdefault(slug, {"approved": {}, "results": []})
            text = show(ref, path) or ""
            if kind == "APPROVED":
                p["approved"][ref] = text
            else:
                try:
                    p["results"].append(json.loads(text))
                except json.JSONDecodeError:
                    pass
    return posts


def status(results: list[dict]) -> tuple[set, dict]:
    done, attempts = set(), {}
    for r in results:
        for plat in PLATFORMS:
            e = r.get(plat)
            if not e:
                continue
            if "error" in e:
                attempts[plat] = max(attempts.get(plat, 0), e.get("attempts", 1))
            else:
                done.add(plat)
    return done, attempts


def pick_branch(approved: dict) -> str:
    # Prefer a working branch over main so results land next to the draft.
    refs = sorted(approved)
    non_main = [r for r in refs if r != "origin/main"]
    return (non_main or refs)[0]


def main() -> int:
    now = dt.datetime.now(dt.timezone.utc)
    rc = 0
    for slug, p in sorted(scan().items()):
        if not p["approved"]:
            continue
        done, attempts = status(p["results"])
        todo = [x for x in PLATFORMS if x not in done
                and attempts.get(x, 0) < MAX_ATTEMPTS]
        if not todo:
            continue
        ref = pick_branch(p["approved"])
        try:
            when = parse_publish_at(p["approved"][ref])
        except ValueError as e:
            print(f"{slug}: bad APPROVED ({e}), skipping")
            rc = 1
            continue
        if when and when > now:
            print(f"{slug}: scheduled for {when.isoformat()} ({ref}), waiting")
            continue

        branch = ref.removeprefix("origin/")
        wt = ROOT.parent / f"wt-{slug}"
        git("worktree", "add", "--force", "-B", f"pub-{slug}", str(wt), ref)
        sha = git("rev-parse", "HEAD", cwd=wt).strip()
        print(f"{slug}: publishing {todo} from {branch}@{sha[:7]}", flush=True)
        env = dict(os.environ, GITHUB_SHA=sha)
        # Always run main's publisher (it knows where images are hosted),
        # even for a draft branch that is behind main.
        r = subprocess.run([sys.executable, str(ROOT / "publisher" / "publish.py"),
                            str(wt / "posts" / slug)], cwd=wt, env=env)
        if r.returncode != 0:
            rc = 1
        res_file = wt / "posts" / slug / "result.json"
        if res_file.exists():
            res = json.loads(res_file.read_text())
            for plat in PLATFORMS:
                e = res.get(plat)
                if e and "error" in e and plat in todo:
                    e["attempts"] = attempts.get(plat, 0) + 1
            res_file.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
            git("add", f"posts/{slug}/result.json", cwd=wt)
            if git("diff", "--cached", "--name-only", cwd=wt).strip():
                git("commit", "-m", f"Publish result: {slug} [skip ci]", cwd=wt)
                for _ in range(3):
                    push = subprocess.run(["git", "push", "origin", f"HEAD:{branch}"],
                                          cwd=wt, capture_output=True, text=True)
                    if push.returncode == 0:
                        break
                    git("pull", "--rebase", "origin", branch, cwd=wt, check=False)
                else:
                    print(f"{slug}: could not push result.json: {push.stderr}")
                    rc = 1
        git("worktree", "remove", "--force", str(wt), check=False)
    return rc


if __name__ == "__main__":
    sys.exit(main())
