# Q-Apti — first-principles quantitative ability

CAT math is not 25 topics. It is six ideas wearing costumes. This repo builds
the proof: an interactive, offline-first web course where every lesson starts
with something you touch, and **no formula appears without its derivation** —
one tap on any formula reopens the picture that earned it.

v1 is the **Proportionality Arc**: twelve lessons, one thread.

numbers → fractions → ratio → percent → scale factors → profit & loss →
fulcrum (averages) → mixtures → rates → speed → compound growth → capstone

## Quick start

```sh
python3 scripts/status.py        # every check, one line per unit
python3 scripts/build_site.py    # renders dist/
open dist/index.html             # works offline, even from file://
```

No dependencies. Python 3.10+. The site has no CDN, no accounts, no tracking —
everything you see is in these files.

## The three systems

1. **The lesson anatomy.** Seven beats, fixed order: *Feel it → Name it →
   Generalize → Costumes → Ladder → Cold twin → Drill*. The learner touches
   the idea before any words arrive. See `PEDAGOGY.md`.
2. **The widget engine.** ~13 SVG primitives (`dotgrid`, `barmodel`,
   `tankfill`, …), each driven by a JSON spec. Content is data, not code: one
   spec expresses thirty examples. See `widgets/src/`.
3. **The example lattice.** Every topic gets examples on a 5-rung ladder —
   concrete → new costume → reversed → stacked → exam-authentic — and every
   wrong answer is a **named misconception** with its own remap, not just
   "incorrect". See `content/misconceptions.json`.

## The quality bar (adapted from the lab's AGENTS.md, §3)

This is a content product, not a library, so the stub→reference→test bar maps
to something stricter, because prose has no compiler:

1. **No wrong answer ever ships.** `scripts/check_math.py` recomputes every
   example, distractor path, drill, and costume from a machine-checkable
   `verify` spec. A mismatch fails the build.
2. **No formula without derivation.** `scripts/validate_content.py` fails any
   formula block lacking a derivation anchor.
3. **Every distractor is a named misconception.** Untagged distractors fail
   the build.
4. **No invented exam claims.** Anything about CAT frequency gets counted
   against real papers, or it does not appear.
5. **Offline, deterministic, one command.** No runtime dependencies, no
   randomness without a seed, golden widget renders in `tests/`.
6. **The acceptance test.** Five real aspirants, cold transfer twins, before
   and after the arc. Results published with raw counts and failures included.

## Repo map

| path | what it is |
| --- | --- |
| `content/arc.json` | the twelve-lesson arc registry |
| `content/misconceptions.json` | the named misconception library |
| `content/lessons/*.json` | one file per lesson: beats, specs, examples |
| `widgets/src/*.js` | the widget engine (vanilla JS + SVG, zero deps) |
| `site/qa.css` | the design system |
| `scripts/` | `status.py`, `check_math.py`, `validate_content.py`, `build_site.py` |
| `tests/` | unit tests for the check engines |
| `PEDAGOGY.md` | the system: anatomy, ladder, misconceptions, prose rules |
| `LESSON_TEMPLATE.md` | the content schema, one annotated example |

`PEDAGOGY.md` replaces the lab's `GUIDE.md` here — the course *is* the site.
`FIELD-NOTES.md` follows the lab convention: sourced entries only, no
inflated claims.

## Licence

Code: MIT (see `LICENSE`). Lesson prose, examples, and graphics are the
product; all rights reserved until a launch decision is made.
