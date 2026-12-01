#!/usr/bin/env python3
"""Structural validation of content/.

Enforces the product rules that make authoring safe:
  * every distractor is tagged to a named misconception in the library
  * every formula block references a derivation anchor defined in the lesson
  * every widget kind exists in the engine's registry
  * every practice item has the fields its rung requires
  * the arc registry agrees with the lesson files

Usage:
    python3 scripts/validate_content.py
Exits 1 on any failure.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
LESSONS = CONTENT / "lessons"

# Keep in sync with QA.register(...) calls in widgets/src/*.js.
# build_site.py renders unknown kinds as errors; this list is the earlier gate.
KNOWN_WIDGETS = {"dotgrid-chain", "dotgrid-percent", "chain", "duel", "estimate", "stretchbar", "barcutter", "barmodel", "scaleslider", "balancebeam", "mixturetank", "tankfill", "doublenumberline", "bankgrowth", "classifier"}
MACHINE_IDS = {"scale", "lever", "recipe", "base", "rate", "invariant"}
RUNGS = {"L1", "L2", "L3", "L4", "L5", "TWIN"}
BEATS = ("experience", "naming", "generalize", "costumes", "examples", "twin", "drill")
SLUG_RE = re.compile(r"^[a-z0-9-]+$")
STATUS = {"live", "building", "planned"}


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def collect_spec_ids(lesson: dict) -> set[str]:
    ids: set[str] = set()
    for beat in ("experience", "naming", "generalize"):
        for block in lesson.get(beat, {}).get("blocks", []):
            if block.get("kind") == "widget":
                sid = block.get("spec", {}).get("id")
                if sid:
                    ids.add(sid)
    return ids


def validate_example(ex: dict, errors: list[str], where: str) -> None:
    label = ex.get("id", "<no id>")
    for field in ("id", "rung", "text", "answer", "verify", "estimate", "steps"):
        if field not in ex or ex[field] in (None, "", []):
            fail(errors, f"{where}: {label} missing {field}")
    if ex.get("rung") not in RUNGS:
        fail(errors, f"{where}/{label}: rung {ex.get('rung')!r} not in {sorted(RUNGS)}")
    answer = ex.get("answer", {})
    if not isinstance(answer, dict) or "value" not in answer or "display" not in answer:
        fail(errors, f"{where}/{label}: answer needs value and display")
    if not isinstance(ex.get("steps"), list) or len(ex.get("steps", [])) < 1:
        fail(errors, f"{where}/{label}: steps must be a non-empty list")
    for d in ex.get("distractors", []):
        tag = d.get("misconception")
        if not tag:
            fail(errors, f"{where}/{label}: distractor {d.get('label')!r} untagged")


def validate_duel(item: dict, errors: list[str], where: str) -> None:
    label = item.get("id", "<no id>")
    if item.get("format") == "classify":
        if item.get("answer_machine") not in MACHINE_IDS:
            fail(errors, f"classify/{label}: answer_machine {item.get('answer_machine')!r} not a known machine")
        for field in ("prompt", "why", "tell"):
            if not item.get(field):
                fail(errors, f"classify/{label}: missing {field}")
        return
    if item.get("format") != "duel":
        fail(errors, f"drill/{label}: unknown drill format {item.get('format')!r}")
        return
    options = item.get("options", [])
    if len(options) != 2:
        fail(errors, f"drill/{label}: a duel has exactly two options")
    correct = [o for o in options if o.get("correct")]
    if len(correct) != 1:
        fail(errors, f"drill/{label}: needs exactly one correct option")
    for o in options:
        if not o.get("correct") and not o.get("misconception"):
            fail(errors, f"drill/{label}: wrong option {o.get('label')!r} untagged")
        if "label" not in o or "value" not in o:
            fail(errors, f"drill/{label}: option needs label and value")


def main() -> int:
    errors: list[str] = []

    arc = json.loads((CONTENT / "arc.json").read_text(encoding="utf-8"))
    lessons = arc.get("lessons", [])
    numbers = [l.get("number") for l in lessons]
    if numbers != sorted(numbers) or len(set(numbers)) != len(numbers):
        fail(errors, "arc.json: lesson numbers must be unique and ascending")
    for l in lessons:
        if l.get("status") not in STATUS:
            fail(errors, f"arc.json: lesson {l.get('number')} bad status {l.get('status')!r}")
        if not SLUG_RE.match(str(l.get("slug", ""))):
            fail(errors, f"arc.json: lesson {l.get('number')} bad slug {l.get('slug')!r}")
    by_number = {l["number"]: l for l in lessons}

    library = json.loads((CONTENT / "misconceptions.json").read_text(encoding="utf-8"))

    live_files = {}
    if LESSONS.exists():
        for path in sorted(LESSONS.glob("*.json")):
            lesson = json.loads(path.read_text(encoding="utf-8"))
            meta = lesson.get("meta", {})
            expected = by_number.get(meta.get("number"))
            if expected is None:
                fail(errors, f"{path.name}: meta.number not in arc.json")
                continue
            live_files[meta.get("number")] = path.name
            if expected["slug"] != meta.get("slug"):
                fail(errors, f"{path.name}: slug disagrees with arc.json")
            if expected["status"] == "planned":
                fail(errors, f"arc.json: lesson {meta.get('number')} has a file but says 'planned'")
            for w in meta.get("widgets", []):
                if w not in KNOWN_WIDGETS:
                    fail(errors, f"{path.name}: unknown widget {w!r} (update KNOWN_WIDGETS)")

            for beat in BEATS:
                if beat not in lesson:
                    fail(errors, f"{path.name}: beat {beat!r} missing")

            for beat in ("experience", "naming", "generalize"):
                for block in lesson.get(beat, {}).get("blocks", []):
                    if block.get("kind") == "widget":
                        spec = block.get("spec", {})
                        if spec.get("kind") not in KNOWN_WIDGETS:
                            fail(errors, f"{path.name}: unknown widget kind {spec.get('kind')!r}")

            spec_ids = collect_spec_ids(lesson)
            guess_ids = set()
            for beat in ("experience", "naming", "generalize"):
                for block in lesson.get(beat, {}).get("blocks", []):
                    if block.get("kind") == "guess" and block.get("id"):
                        guess_ids.add(block["id"])
            for beat in ("experience", "naming", "generalize"):
                for block in lesson.get(beat, {}).get("blocks", []):
                    if block.get("kind") == "widget":
                        for st in block.get("spec", {}).get("steps", []):
                            if st.get("gate") and st["gate"] not in guess_ids:
                                fail(errors, f"{path.name}: widget gate {st['gate']!r} is not a guess id")
            anchors = {a.get("id"): a for a in lesson.get("anchors", [])}
            for beat in ("experience", "naming", "generalize"):
                for block in lesson.get(beat, {}).get("blocks", []):
                    if block.get("kind") == "formula":
                        aid = block.get("anchor")
                        if aid not in anchors:
                            fail(errors, f"{path.name}: formula anchor {aid!r} undefined")
                    if block.get("kind") == "guess":
                        gate = block.get("gate")
                        if gate and gate not in spec_ids and gate not in {
                            g.get("gate") for g in _guess_gates(lesson)
                        }:
                            fail(errors, f"{path.name}: guess gate {gate!r} dangling")
            for aid, anchor in anchors.items():
                if anchor.get("goto") and anchor["goto"] not in spec_ids:
                    fail(errors, f"{path.name}: anchor {aid} goto {anchor['goto']!r} not a widget id")

            ids: set[str] = set()
            for ex in lesson.get("examples", []):
                validate_example(ex, errors, path.name)
                ids.add(ex.get("id"))
            twin = lesson.get("twin", {})
            validate_example(twin, errors, f"{path.name}/twin")
            if twin.get("rung") != "TWIN":
                fail(errors, f"{path.name}/twin: rung must be TWIN")
            for item in lesson.get("drill", {}).get("items", []):
                validate_duel(item, errors, path.name)
                if item.get("id") in ids:
                    fail(errors, f"{path.name}: duplicate id {item.get('id')!r}")
            for costume in lesson.get("costumes", []):
                if isinstance(costume, dict) and costume.get("museum"):
                    for card in costume.get("cards", []):
                        if card.get("id") not in MACHINE_IDS:
                            fail(errors, f"{path.name}: museum card {card.get('id')!r} not a known machine")
                        if not card.get("twins") or len(card.get("twins", [])) < 1:
                            fail(errors, f"{path.name}: museum card {card.get('id')!r} needs twin problems")
                    continue
                for field in ("label", "text", "answer", "verify", "wrong_note"):
                    if field not in costume:
                        fail(errors, f"{path.name}: costume {costume.get('label')!r} missing {field}")

            # tags must exist in the library (after collection, in one pass)
            for ex in lesson.get("examples", []) + [twin]:
                for d in ex.get("distractors", []):
                    if d.get("misconception") and d["misconception"] not in library:
                        fail(errors, f"{path.name}: unknown misconception {d['misconception']!r}")
            for item in lesson.get("drill", {}).get("items", []):
                for o in item.get("options", []):
                    if o.get("misconception") and o["misconception"] not in library:
                        fail(errors, f"{path.name}: unknown misconception {o['misconception']!r}")

    for l in lessons:
        if l["status"] in ("live", "building") and l["number"] not in live_files:
            fail(errors, f"arc.json: lesson {l['number']} says {l['status']!r} but has no file")

    for error in errors:
        print("FAIL " + error)
    print(
        f"validate_content: {len(live_files)} lesson files, "
        f"{len(library)} misconceptions, {len(errors)} failures"
    )
    return 1 if errors else 0


def _guess_gates(lesson: dict) -> list[dict]:
    gates = []
    for beat in ("experience", "naming", "generalize"):
        for block in lesson.get(beat, {}).get("blocks", []):
            if block.get("kind") == "guess" and block.get("gate"):
                gates.append(block)
    return gates


if __name__ == "__main__":
    sys.exit(main())
