#!/usr/bin/env python3
"""Generate the repository table of contents and SHA-256 inventory deterministically."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATED = {"docs/INDEX.md", "docs/FILE-MANIFEST.json"}
EXCLUDED_PARTS = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache", "node_modules"}
EXCLUDED_NAMES = {".DS_Store"}


def tracked_files() -> list[Path]:
    try:
        raw = subprocess.check_output(
            ["git", "ls-files", "-z"], cwd=ROOT, stderr=subprocess.DEVNULL
        )
        paths = [ROOT / item.decode() for item in raw.split(b"\0") if item]
        return sorted(p for p in paths if p.is_file() and not (set(p.relative_to(ROOT).parts) & EXCLUDED_PARTS))
    except (FileNotFoundError, subprocess.CalledProcessError):
        return sorted(
            p for p in ROOT.rglob("*")
            if p.is_file()
            and not (set(p.relative_to(ROOT).parts) & EXCLUDED_PARTS)
            and p.name not in EXCLUDED_NAMES
        )


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_value(args: list[str], fallback: str) -> str:
    try:
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return fallback


def render() -> tuple[str, str]:
    paths = tracked_files()
    groups: dict[str, list[str]] = {}
    for path in paths:
        rel = path.relative_to(ROOT).as_posix()
        if rel in GENERATED:
            continue
        group = rel.split("/", 1)[0] if "/" in rel else "Repository root"
        groups.setdefault(group, []).append(rel)

    lines = [
        "# AIS-MCore-Cloud · Repository Index",
        "",
        "> Automatically generated from the repository tree. Do not edit manually.",
        "",
        f"- Branch: `{git_value(['branch', '--show-current'], 'unknown')}`",
        f"- Commit: `{git_value(['rev-parse', 'HEAD'], 'unknown')}`",
        f"- Tracked files indexed: **{len([p for p in paths if p.relative_to(ROOT).as_posix() not in GENERATED])}**",
        "",
        "## Table of contents",
        "",
    ]
    for group in sorted(groups, key=lambda x: (x != "Repository root", x.lower())):
        anchor = group.lower().replace(" ", "-").replace(".", "")
        lines.append(f"- [{group}](#{anchor})")
    lines += ["", "## Navigation", ""]
    for group in sorted(groups, key=lambda x: (x != "Repository root", x.lower())):
        lines += [f"### {group}", ""]
        for rel in groups[group]:
            name = Path(rel).name
            lines.append(f"- [{name}](../{rel})")
        lines.append("")

    manifest_entries = []
    for path in paths:
        rel = path.relative_to(ROOT).as_posix()
        if rel in GENERATED:
            continue
        manifest_entries.append({"path": rel, "sha256": sha256(path), "size_bytes": path.stat().st_size})
    manifest = {
        "schema_version": "1.0",
        "algorithm": "SHA-256",
        "repository": "aminul-du/AIS-MCore-Cloud",
        "branch": git_value(["branch", "--show-current"], "unknown"),
        "source_commit": git_value(["rev-parse", "HEAD"], "unknown"),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "working-tree tracked files excluding this manifest and generated index",
        "files": manifest_entries,
    }
    return "\n".join(lines).rstrip() + "\n", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if generated files are stale")
    args = parser.parse_args()
    index, manifest = render()
    outputs = {
        ROOT / "docs/INDEX.md": index,
        ROOT / "docs/FILE-MANIFEST.json": manifest,
    }
    stale = []
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        print("Generated repository metadata is stale: " + ", ".join(stale))
        return 1
    if args.check:
        print("Repository index and file manifest are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
