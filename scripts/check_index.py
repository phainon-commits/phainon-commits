"""Validate links, manifest integrity, and privacy hygiene of the master index."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_PATTERNS = [
    (re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:[/\\]"), "Windows absolute drive path"),
    (re.compile(r"file:///"), "Local file:// URI"),
    (re.compile(r"\bDELL\b"), "Local username leakage"),
    (re.compile(r"github\.com/phainon-commits/constrained-zeta-lean(?![A-Za-z0-9_-])"), "Private repo URL leakage"),
    (re.compile(r"desktop-tutorial"), "Private tutorial repo reference"),
    (re.compile(r"@gmail\.com\b"), "Personal email leakage"),
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_manifest() -> list[str]:
    errors: list[str] = []
    manifest_path = ROOT / "manifest.json"
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("owner") != "phainon-commits":
        errors.append("manifest.json: unexpected owner")
    tracks = data.get("tracks", [])
    if len(tracks) != 5:
        errors.append(f"manifest.json: expected 5 tracks, found {len(tracks)}")
    seen_repos: set[str] = set()
    for track in tracks:
        doc = ROOT / track["doc"]
        if not doc.is_file():
            errors.append(f"manifest.json: missing track doc {track['doc']}")
        for repo in track.get("repositories", []):
            name = repo["name"]
            if name in seen_repos:
                errors.append(f"manifest.json: duplicate repository {name}")
            seen_repos.add(name)
            expected_url = f"https://github.com/phainon-commits/{name}"
            if repo.get("url") != expected_url:
                errors.append(f"manifest.json: URL mismatch for {name}")
            if not repo.get("verified_run", "").startswith(expected_url + "/actions/runs/"):
                errors.append(f"manifest.json: invalid verified_run for {name}")
    if len(seen_repos) != 10:
        errors.append(f"manifest.json: expected 10 public math repos, found {len(seen_repos)}")
    return errors


def check_markdown_files() -> list[str]:
    errors: list[str] = []
    md_files = sorted(ROOT.rglob("*.md"))
    if not md_files:
        return ["No markdown files found"]
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(ROOT).as_posix()
        for pat, reason in FORBIDDEN_PATTERNS:
            if pat.search(text):
                errors.append(f"{rel}: forbidden pattern detected ({reason})")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_no_anchor = target.split("#", 1)[0]
            if not target_no_anchor:
                continue
            resolved = (md.parent / target_no_anchor).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken relative link -> {raw_target}")
    return errors


def check_all_text_hygiene() -> list[str]:
    errors: list[str] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if path.suffix in {".md", ".json", ".yml", ".yaml", ".txt"}:
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(ROOT).as_posix()
            for pat, reason in FORBIDDEN_PATTERNS:
                if pat.search(text):
                    errors.append(f"{rel}: forbidden pattern detected ({reason})")
    return errors


def main() -> int:
    errors = []
    errors.extend(check_manifest())
    errors.extend(check_markdown_files())
    errors.extend(check_all_text_hygiene())
    if errors:
        for e in errors:
            print("FAIL:", e, file=sys.stderr)
        return 1
    print("PASS: manifest.json (5 tracks, 10 public repos), all relative links, and privacy hygiene verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
