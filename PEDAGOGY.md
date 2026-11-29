# PEDAGOGY — the system this product runs on

This file is the standard every lesson is held to. It replaces the lab's
`GUIDE.md`: the course itself is the site, and this file is how the course is
made. Last updated: 2026-11-29.

---

## 1. The thesis

Every aptitude product teaches QA as a catalog of procedures: a formula per
topic, forty shortcut tricks. The learner becomes a topic-matcher, and the
first problem in an unfamiliar costume breaks them.

The top 1% run something else: a small set of deep structures plus the skill
of recognizing which structure is under a costume. That skill is trainable,
and almost nobody trains it deliberately. Q-Apti trains it: first the
structure, then the costume, then the cold costume.

The compression claim, which is also the marketing: **QA looks like 25 topics
but is secretly six ideas wearing costumes.**

## 2. The six layers (the map; v1 builds the first thread)

| layer | the idea | costumes it secretly runs | v1 |
| --- | --- | --- | --- |
| 0 | Number sense: numbers are positions on a line; operations are physical actions | calculation tricks, series, simplification | lesson 00 |
| 1 | Proportionality: fractions = ratios = percentages = scale factors | percentages, P&L, SI/CI, mixtures, time & work, speed | lessons 01–11 |
| 2 | Algebra as grammar: unknowns are pronouns, equations are balanced scales | equations, quadratics, logs | v2 |
| 3 | Shape from the rectangle: triangle = half a rectangle, circle = limit of polygons | geometry, mensuration | v2 |
| 4 | Counting as slot-filling: enumerate systematically, slots with rules | P&C, probability, Venn | v2 |
| 5 | Data as balance: average is a fulcrum, spread is a wobble | averages, basic stats | part of lesson 06 |

## 3. The lesson anatomy (seven beats, fixed order)

Every lesson, no exceptions:

1. **Feel it (60–90 s).** An interactive widget. The misconception is *felt*
   before it is named: the learner drags, watches 11 dots appear instead of
   10, and the gap between 120 and 121 is discovered by hand.
2. **Name it.** Only now the words: 3–5 short paragraphs, one idea each, every
   term defined on first use.
3. **Generalize.** The derivation with the arithmetic visible. The formula
   appears at the *end* as a compression, then retires into the Formula Orb:
   one tap reopens the widget state that derived it. **Product rule: no
   formula appears anywhere without its derivation one tap away.** The
   formula's limitation is stated in the same breath as the formula.
4. **Costume set.** The same structure in four different costumes (price,
   population, marks, machine, recipe…). The idea is costume-independent, and
   the learner sees it.
5. **The ladder.** 6–8 problems, easy to exam, on the 5-rung ladder (§4).
   Steps fade: later rungs reveal less scaffolding.
6. **Cold twin.** One problem in a foreign domain, zero cues. This beat trains
   the actual skill the exam rewards.
7. **Two-minute drill.** Fluency items for exactly this lesson's muscle
   (factor pairs, fraction-percent equivalences).

Two habits are woven through beats 5–6, always: **estimate first** (before any
compute: is the answer closer to 10 or 100? — the habit is the content), and
**named misconceptions** (a wrong answer never says just "incorrect"; it
reopens the moment that exposes the error, by name).

## 4. The example lattice (5 rungs)

| rung | name | what it is |
| --- | --- | --- |
| L1 | concrete, same costume | numbers you can hold, the lesson's own costume |
| L2 | same structure, new costume | a familiar number in a new domain |
| L3 | reversed | given the result, find the base |
| L4 | stacked | two structures combined; the trap appears |
| L5 | exam-authentic | minimal cues, estimate-check required |
| TWIN | cold transfer | a foreign domain, no percentage/costume cues |

Every example is a JSON object with: `rung`, `text`, `answer`, `verify`
(machine-checkable), `estimate`, `steps`, `distractors` (each tagged to the
misconception library). See `LESSON_TEMPLATE.md` for the annotated schema.

## 5. The misconception library

The single highest-value asset. Named, reusable across topics, each with a
10-second remap. The source of truth is `content/misconceptions.json`; the
build fails any distractor not tagged to it. Current entries: ADD-SCALE,
BASE-ERROR, CANCEL-ERROR, CHAIN-ADD, PCT-AS-AMOUNT, PROCEDURE-BLINDNESS,
WHOLE-BLINDNESS, RECIPE-AMOUNT-CONFUSION, PART-ADD, AVG-OF-AVG, RATE-TIME-SWAP,
INVERSE-SWAP, LINEAR-REMOVAL, UNIT-ERROR, ONE-STEP-STOP, BLOCK-ROUNDING.

A distractor is never "a random nearby number". It is a named wrong path,
often carrying its own `verify` spec so `check_math.py` can recompute the wrong
path and confirm it lands exactly on the distractor's value.

## 6. The widget engine

Spec-driven: a lesson JSON embeds a spec, the runtime renders it. Content
authors write data, never code. The gesture vocabulary is deliberately tiny —
a learner meets exactly: drag a slider, tap a card, reveal a step. Learn the
gesture once, reuse it everywhere.

Engine rules: every widget state is linkable (states live in the URL hash in
v1.1; for now every state is reachable by replay), deterministic rendering,
`prefers-reduced-motion` respected, keyboard-operable (native inputs), and a
caption under every widget so the page still teaches with JavaScript off.

## 7. Prose rules (enforced by curation pass, checked by review)

1. One new idea per paragraph. Short declarative sentences. No flourishes.
2. Define every term on first use. If the glossary does not have it, it cannot
   be used.
3. Show the arithmetic. "Two points" needs its denominator.
4. State the limitation in the same breath as the technique.
5. Never imply a result we did not measure.
6. No adjectives doing the work of numbers. "Significantly better" is banned.

## 8. What AI may and may not do here

- **Hand-made (taste lives here):** the six-layer spine, lesson order, every
  derivation, every widget spec, final prose on every lesson, misconception
  names and remaps.
- **AI-drafted then curated and machine-verified:** ladder variations,
  distractor phrasings, costume sets, twin drafts, fluency pools. Batch-time
  only, budget-capped, structured output, human curation. `check_math.py`
  recomputes every generated item; `validate_content.py` enforces tags.
- **Never:** exam-frequency claims, the spine, pricing claims, anything quoted
  in this README.
- **No runtime AI in v1.** The Socratic hint tutor is a v1.5 decision.

## 9. What v1 deliberately does not build

Accounts, backend, payments, runtime AI, Hindi (deferred, schema-ready),
mobile app, layers 2–5 as lessons (the map only), video, adaptive engine
beyond simple streaks. Scope creep has nowhere to hide: this list is the
contract.

## 10. How we know it works

Per-lesson drill accuracy stored per item; the Classifier (lesson 11) as a
20-problem held-out exit exam; and the acceptance test: five real aspirants,
cold twins before and after the arc, published with raw counts, intervals,
and the failures.
