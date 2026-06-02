#!/usr/bin/env python3
import os, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

ASSIGNMENT_DIR_RE = re.compile(r"^assignment(\d{2})$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_-]{2,32}$")

errors = []

def e(msg):
    errors.append(f"[ERROR] {msg}")

# 1) Check assignment directories
for entry in sorted(p.name for p in ROOT.iterdir() if p.is_dir()):
    m = ASSIGNMENT_DIR_RE.match(entry)
    if not m:
        # allow known infra folders
        if entry in {'.github', 'tools', '.git'}:
            continue
        # allow common top-level files/dirs used by courses
        if entry in {'__pycache__', 'build', 'dist', 'venv', '.venv'}:
            continue
        # allow if it's clearly a file (handled elsewhere)
        # ignore non-assignment directories silently
        continue

    adir = ROOT / entry
    instr = adir / "instructions.md"
    subs = adir / "submissions"
    if not instr.exists():
        e(f"{entry}/instructions.md 缺失。")
    if not subs.exists():
        e(f"{entry}/submissions/ 目录缺失。")
        continue

    # 2) Validate student submission folders
    for userdir in sorted(p for p in subs.iterdir() if p.is_dir()):
        uname = userdir.name
        if not USERNAME_RE.match(uname):
            e(f"非法用户名目录：{userdir}（仅允许字母/数字/-/_ 且 2–32 位）。")
            continue

        # Require at least one file (solution.*)
        has_file = any(f.is_file() for f in userdir.rglob("*"))
        if not has_file:
            e(f"{userdir} 为空，请至少提交一个文件（如 solution.py）。")

# 3) Optional: check branch name (best-effort in CI)
branch = os.getenv("GITHUB_HEAD_REF") or os.getenv("GITHUB_REF_NAME", "")
if branch:
    # Only enforce for assignment branches
    if branch.startswith("assignment"):
        if not re.match(r"^assignment\d{2}/[A-Za-z0-9_-]{2,32}$", branch):
            e(f"分支名不符合规范：{branch}，应为 assignmentNN/<username>.")

# Print result
if errors:
    print("\\n".join(errors))
    sys.exit(1)
else:
    print("结构校验通过 ✅")
