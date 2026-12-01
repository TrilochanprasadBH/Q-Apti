#!/usr/bin/env python3
"""Verify the real-exam bank: content/exam/bank.json.

The bank's rule, earned by the research run (docs/exam-sources-research.md):
the computed answer is the primary key; every published key — official
included — is a cross-check. This script enforces exactly that:

  1. required provenance on every item: exam, year, question number,
     source URLs, a machine from the arc's six, a lesson pointer,
     and a licensing note
  2. the verify spec recomputes the answer for every machine-checkable
     item; `verdict` items are declared answers and must say so
     (`hand_verified` note present) and stay rare
  3. the official key must be recorded WITH its verdict against our
     computation; a non-matching key is allowed only with a
     research-doc reference
  4. smallness is the licensing hedge: no more than 30 items per exam
     without revisiting licensing

Usage:
    python3 scripts/check_exam_bank.py
Exits 1 on any failure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK_PATH = ROOT / "content" / "exam" / "bank.json"

MACHINES = {"scale", "lever", "recipe", "base", "rate", "invariant"}
REQUIRED = (
    "id", "exam", "year", "question_no", "machine", "lesson",
    "question", "answer", "verify", "official_key", "estimate",
    "steps", "source", "license_note",
)
MAX_PER_EXAM = 30


def main() -> int:
    if not BANK_PATH.exists():
        print("check_exam_bank: no bank yet — nothing to check")
        return 0

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_math as cm

    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    items = bank.get("items", [])
    failures: list[str] = []
    per_exam: dict[str, int] = {}
    computed = 0
    declared = 0

    for item in items:
        label = item.get("id", "<no id>")

        for field in REQUIRED:
            if field not in item or item[field] in (None, "", []):
                failures.append(f"{label}: missing {field}")

        if item.get("machine") not in MACHINES:
            failures.append(f"{label}: machine {item.get('machine')!r} not one of the six")
        lesson = item.get("lesson")
        if not isinstance(lesson, int) or not 0 <= lesson <= 11:
            failures.append(f"{label}: lesson pointer {lesson!r} out of range")

        if not isinstance(item.get("steps"), list) or len(item.get("steps", [])) < 2:
            failures.append(f"{label}: steps must carry the working (>= 2)")

        # the answer itself
        answer = item.get("answer", {})
        try:
            stated = float(answer["value"])
        except (KeyError, TypeError, ValueError):
            failures.append(f"{label}: answer.value missing or not numeric")
            continue

        vtype = item.get("verify", {}).get("type")
        if vtype == "verdict":
            declared += 1
            if not item.get("hand_verified"):
                failures.append(f"{label}: declared answer without a hand_verified note")
        else:
            try:
                got = cm.evaluate(item["verify"])
            except Exception as exc:
                failures.append(f"{label}: verify spec failed: {exc}")
                continue
            computed += 1
            if not cm.close(got, stated):
                failures.append(f"{label}: stated {stated} != recomputed {round(got, 6)}")

        # the published key is a cross-check, recorded with its verdict
        key = item.get("official_key", {})
        if key.get("matches_computed") is not True:
            failures.append(f"{label}: key verdict must be recorded (matches_computed)")
        if "wrong" in str(key.get("value", "")).lower() and "exam-sources-research.md" not in str(key.get("note", "")):
            failures.append(f"{label}: a flagged key must reference the research doc")

        per_exam[item.get("exam", "?")] = per_exam.get(item.get("exam", "?"), 0) + 1

    for exam, n in per_exam.items():
        if n > MAX_PER_EXAM:
            failures.append(f"{exam}: {n} items exceeds the smallness hedge ({MAX_PER_EXAM})")

    for f in failures:
        print("FAIL " + f)
    print(
        f"check_exam_bank: {len(items)} items "
        f"({computed} machine-computed, {declared} declared+hand-verified), "
        f"{len(per_exam)} exams, {len(failures)} failures"
    )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
