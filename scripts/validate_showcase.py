"""
validate_showcase.py

Validates the wikiHub public showcase repository.
Checks for required files, suspicious patterns, unresolved placeholders,
and broken relative Markdown links.

Run from the repository root:
    python scripts/validate_showcase.py
"""

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

REQUIRED_FILES = [
    "README.md",
    "NOTICE.md",
    "CONTRIBUTING.md",
    "SHOWCASE_METADATA.md",
    ".gitignore",
    "docs/recruiter-summary.md",
    "docs/architecture.md",
    "docs/methodology.md",
    "docs/evaluation-results.md",
    "docs/example-output.md",
    "docs/limitations.md",
    "docs/roadmap.md",
    "docs/privacy-and-redaction.md",
    "assets/pipeline.mmd",
    "examples/sample-engineering-pack/README.md",
    "examples/sample-engineering-pack/00-project-brief.md",
    "examples/sample-engineering-pack/01-repository-map.md",
    "examples/sample-engineering-pack/02-signal-ranking.md",
    "examples/sample-engineering-pack/03-implementation-notes.md",
    "examples/sample-engineering-pack/04-risks-and-open-questions.md",
    "examples/sample-engineering-pack/05-next-steps.md",
    "scripts/validate_showcase.py",
    ".github/workflows/validate-showcase.yml",
]

# Patterns that suggest a real secret was accidentally included.
# Each entry is (label, compiled_regex).
SECRET_PATTERNS = [
    ("bearer token", re.compile(r"(?i)bearer\s+[a-z0-9\-_\.]{20,}")),
    ("Authorization header value", re.compile(r"(?i)authorization:\s*(bearer|token)\s+[a-z0-9\-_\.]{20,}")),
    ("private key block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("generic API key assignment", re.compile(r"(?i)(api_key|apikey|secret_key|access_token)\s*=\s*['\"][a-z0-9\-_]{20,}['\"]")),
    ("hardcoded password", re.compile(r"(?i)(password|passwd|pwd)\s*=\s*['\"][^'\"]{8,}['\"]")),
]

# Patterns that suggest a local machine path leaked through.
LOCAL_PATH_PATTERNS = [
    ("absolute Windows user path", re.compile(r"C:\\Users\\[A-Za-z0-9_\-]+")),
    ("absolute Unix home path", re.compile(r"/home/[a-z][a-z0-9_\-]+/")),
    ("localhost credential", re.compile(r"(?i)(localhost|127\.0\.0\.1):[0-9]+/[a-z]")),
]

# Files or path fragments that should never appear in the public repo.
PRIVATE_FILE_INDICATORS = [
    re.compile(r"\.env"),
    re.compile(r"wikihub\.md"),          # the private command file itself
    re.compile(r"decisions\.json"),
    re.compile(r"repo-index\.md"),
    re.compile(r"source-index\.md"),
    re.compile(r"wikihub-cache"),
]

# Unresolved placeholder markers.
PLACEHOLDER_PATTERNS = [
    re.compile(r"\bINSERT\b"),
    re.compile(r"\bTBD\b"),
    re.compile(r"\bVERIFIED_METRIC\b"),
    re.compile(r"\bVERIFIED_SAFE_TO_PUBLISH\b"),
    re.compile(r"\bVERIFIED_BUT_PRIVATE\b"),
    re.compile(r"\bNOT_VERIFIED\b"),
    re.compile(r"\bEXCLUDE\b"),
    re.compile(r"\bN passed\b"),         # metric placeholder from template
    re.compile(r"\bN checks passed\b"),
]

# Lines in the privacy-and-redaction doc explicitly explain redacted categories
# using the same words — we allow those files to contain these terms without
# triggering the private-file indicator check.
REDACTION_DOC_ALLOWLIST = {
    "docs/privacy-and-redaction.md",
    "scripts/validate_showcase.py",  # this script itself references patterns
}

# Text files to scan (skip binary files and the .git directory).
TEXT_EXTENSIONS = {
    ".md", ".txt", ".py", ".yml", ".yaml", ".mmd", ".json",
    ".toml", ".cfg", ".ini", ".sh", ".gitignore",
}

failures = []
warnings = []
checks_run = 0


def fail(msg: str) -> None:
    failures.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def check(label: str, passed: bool, detail: str = "") -> None:
    global checks_run
    checks_run += 1
    status = "PASS" if passed else "FAIL"
    line = f"  [{status}] {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    if not passed:
        fail(label + (f": {detail}" if detail else ""))


def collect_text_files() -> list[Path]:
    result = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_file() and path.suffix in TEXT_EXTENSIONS:
            result.append(path)
    return result


def relative_key(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


# ── Phase 1: Required files ──────────────────────────────────────────────────

print("\n=== Required files ===")
for rel in REQUIRED_FILES:
    exists = (ROOT / rel).exists()
    check(f"exists: {rel}", exists)

# ── Phase 2: Secret scan ─────────────────────────────────────────────────────

print("\n=== Secret scan ===")
secret_issues = []
for fpath in collect_text_files():
    rel = relative_key(fpath)
    if rel in REDACTION_DOC_ALLOWLIST:
        continue
    try:
        content = fpath.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(content):
            secret_issues.append(f"{rel}: {label}")
    for label, pattern in LOCAL_PATH_PATTERNS:
        if pattern.search(content):
            secret_issues.append(f"{rel}: {label}")

check("No secret or local-path patterns found", len(secret_issues) == 0,
      "; ".join(secret_issues) if secret_issues else "")

# ── Phase 3: Private file indicators ─────────────────────────────────────────

print("\n=== Private file indicators ===")
private_issues = []
for fpath in collect_text_files():
    rel = relative_key(fpath)
    if rel in REDACTION_DOC_ALLOWLIST:
        continue
    try:
        content = fpath.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for pattern in PRIVATE_FILE_INDICATORS:
        if pattern.search(content):
            private_issues.append(f"{rel}: matched /{pattern.pattern}/")

check("No private file references in text content", len(private_issues) == 0,
      "; ".join(private_issues) if private_issues else "")

# ── Phase 4: Placeholder detection ───────────────────────────────────────────

print("\n=== Placeholder detection ===")
placeholder_issues = []
for fpath in collect_text_files():
    rel = relative_key(fpath)
    if rel in REDACTION_DOC_ALLOWLIST:
        continue
    try:
        content = fpath.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for pattern in PLACEHOLDER_PATTERNS:
        if pattern.search(content):
            placeholder_issues.append(f"{rel}: /{pattern.pattern}/")

check("No unresolved placeholders found", len(placeholder_issues) == 0,
      "; ".join(placeholder_issues) if placeholder_issues else "")

# ── Phase 5: Relative Markdown link validation ────────────────────────────────

print("\n=== Relative Markdown links ===")
link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
broken_links = []

for fpath in collect_text_files():
    if fpath.suffix != ".md":
        continue
    try:
        content = fpath.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for match in link_pattern.finditer(content):
        href = match.group(2)
        # Skip absolute URLs, anchors, and mailto links.
        if href.startswith(("http://", "https://", "#", "mailto:")):
            continue
        # Strip anchor from relative links.
        href_path = href.split("#")[0]
        if not href_path:
            continue
        target = (fpath.parent / href_path).resolve()
        if not target.exists():
            broken_links.append(f"{relative_key(fpath)} → {href}")

check("No broken relative Markdown links", len(broken_links) == 0,
      "; ".join(broken_links) if broken_links else "")

# ── Summary ───────────────────────────────────────────────────────────────────

print(f"\n=== Summary ===")
print(f"  Checks run : {checks_run}")
print(f"  Passed     : {checks_run - len(failures)}")
print(f"  Failed     : {len(failures)}")

if failures:
    print("\nFailed checks:")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
else:
    print("\n  All checks passed.")
    sys.exit(0)
