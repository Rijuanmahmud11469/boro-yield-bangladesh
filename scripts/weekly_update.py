#!/usr/bin/env python3
"""
Weekly update helper for the Boro rice blast research repository.

Usage (run from the repository root):
    python scripts/weekly_update.py            # create log if missing, else check + commit + tag + push
    python scripts/weekly_update.py --no-push  # commit + tag locally only
    python scripts/weekly_update.py --date 2026-11-22   # use a specific date

What it does:
  1. If docs/weekly/<date>.md does not exist, copies TEMPLATE.md there and stops,
     so you can fill it in.
  2. Otherwise runs safety checks on every changed file:
       - blocks likely secrets (GEE service-account keys, .env, private keys)
       - blocks files > 50 MB (GitHub hard limit is 100 MB)
       - warns if the log still looks empty or CHANGELOG.md was not updated
  3. Shows `git status`, asks for confirmation, commits, tags `week-<date>`, pushes.
"""
import argparse
import datetime as dt
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKLY = ROOT / "docs" / "weekly"
MAX_MB = 50
SECRET_PATTERNS = [
    re.compile(rb'"private_key"\s*:'),                 # GEE / GCP service-account JSON
    re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(rb"ghp_[A-Za-z0-9]{30,}"),              # GitHub token
    re.compile(rb"AIza[0-9A-Za-z_\-]{35}"),            # Google API key
]


def git(*args, check=True, capture=True):
    r = subprocess.run(["git", *args], cwd=ROOT, text=True,
                       capture_output=capture, check=False)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr}")
    return r.stdout.strip() if capture else ""


def changed_files():
    """Files that are new or modified (respecting .gitignore)."""
    out = git("status", "--porcelain", "--untracked-files=all")
    files = []
    for line in out.splitlines():
        path = line[3:].strip().strip('"')
        if " -> " in path:                      # renamed
            path = path.split(" -> ")[1]
        p = ROOT / path
        if p.is_file():
            files.append(p)
    return files


def safety_checks(files):
    problems = []
    for f in files:
        size_mb = f.stat().st_size / 1e6
        if size_mb > MAX_MB:
            problems.append(f"TOO LARGE ({size_mb:.0f} MB): {f.relative_to(ROOT)}")
            continue
        try:
            data = f.read_bytes()
        except OSError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(data):
                problems.append(f"POSSIBLE SECRET: {f.relative_to(ROOT)}")
                break
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--no-push", action="store_true")
    args = ap.parse_args()

    log = WEEKLY / f"{args.date}.md"
    if not log.exists():
        text = (WEEKLY / "TEMPLATE.md").read_text(encoding="utf-8")
        log.write_text(text.replace("{{DATE}}", args.date), encoding="utf-8")
        print(f"Created {log.relative_to(ROOT)}.\n"
              "Fill it in, update PROJECT_STATE.md and CHANGELOG.md, then run this again.")
        return

    # Warnings (do not block)
    body = log.read_text(encoding="utf-8")
    if re.search(r"## Done this week\s*\n-\s*\n", body):
        print("WARNING: 'Done this week' in the log is still empty.")
    if args.date not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        print(f"WARNING: CHANGELOG.md has no line for {args.date}.")

    files = changed_files()
    if not files:
        print("Nothing changed — nothing to commit.")
        return
    problems = safety_checks(files)
    if problems:
        print("BLOCKED — fix these (move out of repo or add to .gitignore):")
        for p in problems:
            print("  " + p)
        sys.exit(1)

    print(git("status", "--short"))
    if input(f"\nCommit {len(files)} file(s) as 'Weekly update {args.date}'? [y/N] ").lower() != "y":
        print("Cancelled.")
        return

    tag = f"week-{args.date}"
    git("add", "-A")
    git("commit", "-m", f"Weekly update {args.date}")
    if tag in git("tag", "--list", tag).split():
        print(f"Tag {tag} already exists — skipping tag (second update this week?).")
    else:
        git("tag", "-a", tag, "-m", f"Weekly snapshot {args.date}")

    if args.no_push:
        print("Committed locally (not pushed).")
        return
    git("push", capture=False)
    git("push", "--tags", capture=False)
    print(f"Pushed. Snapshot tag: {tag}")


if __name__ == "__main__":
    main()
