# LESSON_TEMPLATE — the content schema

One annotated example per block type. The validators in `scripts/` enforce
every rule written here; this file is the human-readable contract.

A lesson file is `content/lessons/NN-slug.json`:

```jsonc
{
  // identity — also mirrored in content/arc.json (status lives there)
  "meta": {
    "number": 4,
    "slug": "scale-factor",
    "title": "Change is a scale factor",
    "idea": "Every +x% is a multiply in disguise — and chains of changes multiply.",
    "prereq_note": "optional: what this lesson assumes, stated honestly",
    "widgets": ["dotgrid-chain", "chain", "duel"]   // must exist in the engine
  },

  // seven beats, fixed order. Each beat is a title + ordered blocks.
  "experience": { "title": "Feel it first",  "blocks": [ /* block… */ ] },
  "naming":     { "title": "Name it",       "blocks": [ /* block… */ ] },
  "generalize":{ "title": "Generalize",     "blocks": [ /* block… */ ] },
  "costumes":  [ /* costume… */ ],
  "examples":  [ /* example… */ ],
  "twin":      { /* example with rung TWIN */ },
  "drill":     { "title": "…", "intro": "…", "items": [ /* duel… */ ] },

  // derivation anchors — every formula block must reference one of these
  "anchors": [
    {
      "id": "l04-f-chain",
      "formula": "a + b + ab/100",
      "plain": "what it compresses, and its limit",
      "goto": "chain-gen"          // a widget spec id in this lesson
    }
  ]
}
```

## Block types (beats are ordered lists of these)

- `{"kind": "prose", "text": "…**bold**… *em* … `code` …"}`
- `{"kind": "term", "term": "base", "definition": "the amount a percentage acts on"}`
- `{"kind": "widget", "spec": {"id": "grid-main", "kind": "dotgrid-chain", …}}`
- `{"kind": "guess", "id": "guess-121", "question": "…", "options": [ … ]}`
- `{"kind": "formula", "anchor": "l04-f-chain"}`
- `{"kind": "callout", "tone": "amber", "text": "…"}`

## An example object (annotated)

```jsonc
{
  "id": "l04-l1-gst",              // unique within the lesson; prefix lNN-
  "rung": "L1",                     // L1..L5 (see PEDAGOGY.md §4)
  "text": "A bill is ₹500. GST adds 18%. What do you pay?",
  "answer": {
    "value": 590,                   // the number check_math recomputes
    "display": "₹590"               // exactly what the learner sees
  },
  "verify": {                       // machine-checkable derivation
    "type": "scale_chain",          // 500 × 1.18 = 590
    "base": 500, "factors": [1.18]
  },
  "estimate": "20% of 500 is 100, so 18% lands just under 600 — if you get 5,900, a zero slipped.",
  "steps": [                        // the solve, arithmetic visible
    "18% = 10% + 5% + three 1%'s",
    "10% of 500 = 50 · 5% = 25 · three 1%'s = 15",
    "500 + 50 + 25 + 15 = 590"
  ],
  "distractors": [
    {
      "label": "₹518", "value": 518,
      "misconception": "PCT-AS-AMOUNT",
      "note": "18 is not an amount. A percent is an instruction to multiply.",
      "verify": { "type": "pct_equals", "value": 518 }   // optional: the wrong path, recomputed
    }
  ]
}
```

Verify types understood by `scripts/check_math.py`:

| type | computes | used for |
| --- | --- | --- |
| `scale_chain` | `base × ∏ factors` | percent change, chains, CI, P&L |
| `find_base` | `result ÷ factor` | reversed items (L3) |
| `pct_of` | `pct/100 × of` | percent-of items |
| `pct_share` | `part/whole × 100` | "what percent is this?" |
| `pct_change` | `(to − from)/from × 100` | rises and falls, measured on the original |
| `pct_off` | `of × (1 − pct/100)` | the subtract-to-reverse wrong path |
| `add` | `base + amount` | the percent-read-as-amount wrong path |
| `pct_equals` | declares a percent value | drills, percent answers |
| `equals` | declares a raw value | ballpark drills |
| `sum` | `sum(terms)` | mental-math items |
| `linear` | `base × factor + add` | derived ×9 (10n − n) |
| `series_quad` | `last + step + grow` | series items where the step itself grows |
| `frac_of` | `part ÷ whole` | fraction-valued answers (as a decimal) |
| `diff` | `from − minus` | fraction differences |
| `ratio_share` | `total × part ÷ whole_parts` | one member's amount from a ratio |
| `age_ratio` | solves a:b now, c:d later | age-ratio items |
| `ratio_scale` | rescales a pair to a matched term | combining ratios |
| `ratio_from_diff` | `(total + diff)/(total − diff)` | share-with-a-gap items |
| `ratio_savings` | equal-savings incomes | income/spend ratio items |

A new structure gets a new type, with a test in `tests/test_checks.py`.

## A duel item (drills)

```jsonc
{
  "id": "l04-d1", "format": "duel",
  "prompt": "To undo a +25% change, you need a…",
  "answer": { "value": -20, "display": "−20%" },
  "verify": { "type": "pct_equals", "value": -20 },
  "options": [
    { "label": "−20%", "value": -20, "correct": true, "note": "×5/4 pairs with ×4/5." },
    { "label": "−25%", "value": -25, "misconception": "CANCEL-ERROR",
      "note": "factors that undo each other multiply to 1 — ×0.75 never reaches it." }
  ]
}
```

Exactly one option is `correct`; every other option carries a misconception
tag that exists in `content/misconceptions.json`.

## A costume

```jsonc
{
  "label": "A price, rising",
  "text": "A phone priced ₹2,000 gets 10% dearer this year, then 10% again next year.",
  "answer": { "value": 2420, "display": "₹2,420" },
  "verify": { "type": "scale_chain", "base": 2000, "factors": [1.1, 1.1] },
  "chain_labels": ["+10%", "+10%"],       // displayed on the factor chips
  "wrong_note": "₹2,400 is the ADD-SCALE answer — 10% twice on the original base."
}
```

The chain diagram on the page is computed from `verify` + `chain_labels`, so
the display can never drift from the arithmetic.
