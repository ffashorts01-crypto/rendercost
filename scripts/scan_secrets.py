#!/usr/bin/env python3
"""Fail if a tracked file contains something that looks like a credential. Prints file + pattern name only, never the value."""
import re, subprocess, sys
PATS = {
 "github token": re.compile(r"github_pat_[A-Za-z0-9_]{20,}|\bgh[pousr]_[A-Za-z0-9]{30,}"),
 "aws key": re.compile(r"AKIA[0-9A-Z]{16}"),
 "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
 "slack token": re.compile(r"xox[abprs]-[A-Za-z0-9-]{10,}"),
 "openai/stripe-style key": re.compile(r"\bsk-[A-Za-z0-9]{32,}|\b[sr]k_live_[A-Za-z0-9]{16,}"),
 "cloudflare token assignment": re.compile(r"(?i)CLOUDFLARE_API_TOKEN\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{30,}"),
 "generic secret assignment": re.compile(r"(?i)\b(api[_-]?token|secret[_-]?key|password)\b\s*[:=]\s*[\"'][A-Za-z0-9_\-/+]{24,}[\"']"),
}
files = subprocess.run(["git", "ls-files", "-z"], capture_output=True).stdout.decode().split("\0")
bad = []
for f in files:
    if not f or f.endswith((".png", ".ico")) or f.startswith("site/package-lock.json"): continue
    try: t = open(f, encoding="utf-8", errors="ignore").read()
    except OSError: continue
    for name, p in PATS.items():
        if p.search(t): bad.append((f, name))
for f, n in bad: print(f"SECRET? {n} in {f}")
print(f"scanned {len(files)} files, findings: {len(bad)}")
sys.exit(1 if bad else 0)
