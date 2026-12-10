#!/usr/bin/env python3
"""Leak check: keeps client data out of the framework repository.

Fails (exit code 1) if a file contains
- a term from the deny list (client names, people, product names, figures), or
- an email address, a phone number, an IBAN, or something that looks like a key.

Deny list sources (one term per line, lines starting with # are ignored):
- the local file .mandate-denylist in the repository root (listed in .gitignore, never committed)
- the environment variable MANDATE_DENYLIST (for GitHub Actions: a repository secret)

Usage:
    python3 tools/mandate_leak_check.py            # check all tracked text files
    python3 tools/mandate_leak_check.py FILE ...    # check given files
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".json", ".txt", ".csv", ".html"}
SKIP = {"tools/mandate_leak_check.py"}

PATTERNS = {
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone number": re.compile(r"\+\d{2}[\d /-]{6,}\d"),
    "IBAN": re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}\b"),
    "possible key": re.compile(r"\b(?:sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b"),
}
ALLOWED_EMAILS = {"noreply@anthropic.com"}


def deny_terms():
    terms = []
    local = ROOT / ".mandate-denylist"
    if local.exists():
        terms += local.read_text(encoding="utf-8").splitlines()
    terms += os.environ.get("MANDATE_DENYLIST", "").splitlines()
    return sorted({t.strip() for t in terms if t.strip() and not t.strip().startswith("#")})


def files_to_check(args):
    if args:
        return [Path(a) for a in args]
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
    names = out.stdout.splitlines() if out.returncode == 0 else [
        str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts
    ]
    return [ROOT / n for n in names if Path(n).suffix in TEXT_SUFFIXES and n not in SKIP]


def main():
    terms = deny_terms()
    findings = []
    for path in files_to_check(sys.argv[1:]):
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        try:
            rel = path.relative_to(ROOT) if path.is_absolute() else path
        except ValueError:
            rel = path
        for no, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            for term in terms:
                if term.lower() in low:
                    findings.append(f"{rel}:{no}: deny-list term")
            for label, rx in PATTERNS.items():
                for m in rx.finditer(line):
                    if label == "email address" and m.group(0) in ALLOWED_EMAILS:
                        continue
                    findings.append(f"{rel}:{no}: {label}")
    if not terms:
        print("Note: no deny list found (.mandate-denylist or MANDATE_DENYLIST). Only generic patterns checked.")
    if findings:
        print("Leak check FAILED:")
        print("\n".join(sorted(set(findings))))
        return 1
    print(f"Leak check passed ({len(terms)} deny-list terms, generic patterns).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
