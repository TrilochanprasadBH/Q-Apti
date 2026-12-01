#!/usr/bin/env python3
"""One line per unit of content. Run this first in any session.

Runs the three gates (validate, math, build) in subprocesses, then prints a
per-lesson inventory. Exits 1 if any gate fails.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
CONTENT = ROOT / "content"


def gate(name: str) -> tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / name)], capture_output=True, text=True
    )
    ok = proc.returncode == 0
    last = (proc.stdout + proc.stderr).strip().splitlines()
    line = last[-1] if last else "(no output)"
    return ok, line


def main() -> int:
    arc = json.loads((CONTENT / "arc.json").read_text(encoding="utf-8"))
    lessons = sorted(arc["lessons"], key=lambda l: l["number"])
    lesson_files = {}
    ldir = CONTENT / "lessons"
    if ldir.exists():
        for path in ldir.glob("*.json"):
            meta = json.loads(path.read_text(encoding="utf-8"))["meta"]
            lesson_files[meta["number"]] = path

    print("Q-Apti status")
    ok_all = True
    gates = ["validate_content.py", "check_math.py"]
    if (SCRIPTS / "check_exam_bank.py").exists() and (CONTENT / "exam" / "bank.json").exists():
        gates.append("check_exam_bank.py")
    if (SCRIPTS / "build_site.py").exists():
        gates.append("build_site.py")
    for name in gates:
        ok, line = gate(name)
        ok_all = ok_all and ok
        print(f"  {name:<22} {'ok' if ok else 'FAIL'}  {line}")
    if "build_site.py" not in gates:
        print("  build_site.py          (pending T2)")

    print("lessons:")
    for l in lessons:
        path = lesson_files.get(l["number"])
        if path:
            lesson = json.loads(path.read_text(encoding="utf-8"))
            n_ex = len(lesson.get("examples", []))
            n_drill = len(lesson.get("drill", {}).get("items", []))
            n_cost = len(lesson.get("costumes", []))
            widgets = ", ".join(lesson["meta"].get("widgets", []))
            print(
                f"  {l['number']:02d} {l['slug']:<15} {l['status']:<8} "
                f"{n_ex} examples · 1 twin · {n_drill} drills · {n_cost} costumes · {widgets}"
            )
        else:
            print(f"  {l['number']:02d} {l['slug']:<15} {l['status']}")

    print("OK" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
