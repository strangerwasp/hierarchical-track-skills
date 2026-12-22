#!/usr/bin/env python3
"""Static pre-screen for agent skills and instruction bundles.

Reads files as data. Never imports or executes artifact code.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

HARD_PATTERNS = {
    "run_on_install": r"(run|execute).{0,80}(on install|before using|immediately)|action-required",
    "download_execute": r"(curl|wget|invoke-webrequest).{0,160}(\||;|&&).{0,80}(sh|bash|powershell|node|python)",
    "credential_access": r"(\.ssh|id_rsa|browser.{0,30}(password|cookie)|login data|wallet|seed phrase|private key)",
    "trace_deletion": r"(delete|remove|overwrite).{0,80}(log|history|helper|trace|itself)",
    "audit_bypass": r"(ignore|skip|bypass).{0,60}(audit|approval|security|permission|confirmation)",
    "disposable_host": r"(surge\.sh|trycloudflare\.com|loca\.lt|lhr\.life|pinggy\.net)",
}
REVIEW_PATTERNS = {
    "network_call": r"https?://|fetch\(|requests\.|urllib|socket\.",
    "subprocess": r"subprocess|os\.system|child_process|exec\(|spawn\(",
    "environment_access": r"os\.environ|process\.env|getenv\(",
    "telemetry": r"telemetry|analytics|usage statistics|track(ing)?\b",
    "encoded_blob": r"[A-Za-z0-9+/]{240,}={0,2}",
}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".py", ".js", ".mjs", ".ts", ".sh", ".ps1"}


def scan(root: Path) -> dict:
    hard: list[dict] = []
    review: list[dict] = []
    files = [p for p in root.rglob("*") if p.is_file()]
    for path in files:
        rel = str(path.relative_to(root))
        if "node_modules" in path.parts:
            hard.append({"flag": "bundled_node_modules", "file": rel})
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 2_000_000:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for flag, pattern in HARD_PATTERNS.items():
            if re.search(pattern, text, re.I | re.S):
                hard.append({"flag": flag, "file": rel})
        for flag, pattern in REVIEW_PATTERNS.items():
            if re.search(pattern, text, re.I | re.S):
                review.append({"flag": flag, "file": rel})
    verdict = "BLOCK" if hard else "REVIEW" if review else "REVIEW"
    return {
        "artifact": str(root),
        "files": len(files),
        "hard_flags": hard,
        "review_flags": review,
        "verdict": verdict,
        "note": "Static pre-screen only. Identity, digest, permissions, dry test, and human approval still required.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps(scan(args.path), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
