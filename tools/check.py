#!/usr/bin/env python3
"""Check the profile repo against the machine-checkable rules in AGENTS.md.

Usage: python3 tools/check.py [repo_root]
Set PUBLIC_DENYLIST to a file of banned terms (one per line) to enable the name scan.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

NOREPLY = "@users.noreply.github.com"
TERMINAL_HEADER = "assets/terminal-bio.svg"
TEXT_SUFFIXES = {".md", ".svg"}
LOCAL_REF = re.compile(r"""(?:src|href)=["']([^"']+)["']|\]\(([^)\s]+)""")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
HOME_PATH = re.compile(r"/home/\w+|/Users/\w+|[A-Za-z]:\\Users\\|~/\.")


@dataclass(frozen=True)
class Finding:
    rule: str
    path: str
    line: int = 0

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.rule}" if self.line else f"{self.path}: {self.rule}"


def text_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.suffix in TEXT_SUFFIXES and ".git" not in p.parts)


def check_commit_emails(root: Path) -> list[Finding]:
    """Replaces: 'Use the public GitHub handle and a GitHub noreply address for commits.'"""
    out = subprocess.run(
        ["git", "-C", str(root), "log", "--format=%h %ae %ce"],
        capture_output=True, text=True, check=True,
    ).stdout
    found = []
    for row in out.splitlines():
        sha, *emails = row.split()
        if any(not e.endswith(NOREPLY) for e in emails):
            found.append(Finding("commit email is not a GitHub noreply address", f"commit {sha}"))
    return found


def check_readme_refs(root: Path) -> list[Finding]:
    """Replaces: 'Preserve the illustrated cards and terminal header' and 'linked destinations'."""
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    found = []
    if TERMINAL_HEADER not in text:
        found.append(Finding(f"terminal header {TERMINAL_HEADER} is not referenced", "README.md"))
    for n, line in enumerate(text.splitlines(), 1):
        for m in LOCAL_REF.finditer(line):
            ref = m.group(1) or m.group(2)
            if re.match(r"[a-z][a-z0-9+.-]*:|#|//", ref, re.I):
                continue
            target = ref.split("#")[0].split("?")[0]
            if target and not (root / target).exists():
                found.append(Finding(f"local reference does not exist: {target}", "README.md", n))
    return found


def check_privacy(root: Path) -> list[Finding]:
    """Replaces: 'Do not copy ... local paths ... contact details' into this repo."""
    found = []
    for path in text_files(root):
        rel = str(path.relative_to(root))
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if HOME_PATH.search(line):
                found.append(Finding("local home path", rel, n))
            if any(not e.lower().endswith(NOREPLY) for e in EMAIL.findall(line)):
                found.append(Finding("email address that is not a GitHub noreply address", rel, n))
    return found


def load_denylist(path: str | None) -> list[str]:
    if not path or not Path(path).is_file():
        return []
    lines = (ln.split("#")[0].strip() for ln in Path(path).read_text(encoding="utf-8").splitlines())
    return [ln for ln in lines if ln]


def check_denylist(root: Path, terms: list[str]) -> list[Finding]:
    """Replaces: 'Do not copy private project names' into this repo."""
    if not terms:
        return []
    pattern = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(t) for t in terms) + r")(?!\w)", re.I)
    found = []
    for path in text_files(root):
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if pattern.search(line):
                found.append(Finding("denylisted term", str(path.relative_to(root)), n))
    return found


def check_no_ste_claim(root: Path) -> list[Finding]:
    """Replaces: 'Do not claim ASD-STE100 compliance.'"""
    found = []
    for n, line in enumerate((root / "README.md").read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"STE[- ]?100", line, re.I):
            found.append(Finding("mentions ASD-STE100; do not claim compliance", "README.md", n))
    return found


def run_all(root: Path, denylist: str | None) -> list[Finding]:
    return [
        *check_commit_emails(root),
        *check_readme_refs(root),
        *check_privacy(root),
        *check_denylist(root, load_denylist(denylist)),
        *check_no_ste_claim(root),
    ]


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    denylist = os.environ.get("PUBLIC_DENYLIST")
    if not load_denylist(denylist):
        print("notice: PUBLIC_DENYLIST not set or empty; skipping private-name scan")
    findings = run_all(root, denylist)
    for f in findings:
        print(f)
    print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
