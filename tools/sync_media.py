#!/usr/bin/env python3
"""Copy a post's JPEG slides into the public media repo, push them, and pin
the media commit in posts/<slug>/MEDIA_REF (publish.py reads it).

    python tools/sync_media.py posts/2026-12-18-slug [--media ../hojae-instagram-media]

Run this BEFORE adding APPROVED. Only .jpg files are copied: nothing else
from this (private) repo ever goes to the public one.
"""
import argparse
import shutil
import subprocess
from pathlib import Path


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


ap = argparse.ArgumentParser()
ap.add_argument("post", type=Path)
ap.add_argument("--media", type=Path,
                default=Path(__file__).resolve().parents[2] / "hojae-instagram-media")
a = ap.parse_args()

post = a.post.resolve()
jpgs = sorted(p for p in post.iterdir() if p.suffix.lower() in (".jpg", ".jpeg"))
if not jpgs:
    raise SystemExit(f"{post}: no .jpg slides")
dest = a.media / "posts" / post.name
if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True)
for p in jpgs:
    shutil.copy2(p, dest / p.name)
git(a.media, "add", "-A", f"posts/{post.name}")
if git(a.media, "status", "--porcelain"):
    git(a.media, "commit", "-m", f"Images for {post.name}")
git(a.media, "-c", "push.negotiate=true", "push", "origin", "HEAD:main")
sha = git(a.media, "rev-parse", "HEAD")
(post / "MEDIA_REF").write_text(sha + "\n")
print(f"{len(jpgs)} images -> {a.media.name}/posts/{post.name} @ {sha[:7]}; MEDIA_REF written")
