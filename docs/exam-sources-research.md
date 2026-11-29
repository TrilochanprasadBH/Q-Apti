# Exam-question sources for Q-Apti — research report

Date of research: 29 November 2026. This file is the deliverable of the
exam-sources research task. Nothing in the repo was changed to produce it
except this file.

Method, stated up front:

1. Every source below was fetched during this session — by direct page fetch,
   or by downloading the underlying PDF and extracting its text — except where
   explicitly marked `[search-result content]`, which means the search engine
   returned the page's content but a direct fetch was blocked or empty. No
   claim below rests on memory or on a source that was not read.
2. Every question in the appendix was solved independently, by hand, before
   its published key was consulted. Where the two disagreed, the disagreement
   is reported, not smoothed over.
3. The UPSC answer keys are **scans**. Their letters were extracted by
   rendering the scanned cells at full resolution and reading them by
   inspection, with row positions anchored on the printed question-number
   digits in the same table. The evidence chain for each key letter is stated
   where it matters.

---

## 1. Where past questions and keys actually live

### 1.1 UPSC CSAT — the strongest source: official papers AND official keys, both public

**Where the papers live.** UPSC publishes every CSAT (General Studies Paper-II)
question paper on upsc.gov.in under *Examinations → Previous Question Papers*,
per exam-year pages (for example, the 2020 year page lists
`CSP_2020_GS_Paper-2.pdf`; the 2019 page lists `csp-p2.pdf`). Direct fetches
of upsc.gov.in return 403 to this agent, so the papers used below are the
Drishti IAS mirrors, fetched directly:

- CSAT 2025 question paper (Set A): `https://www.drishtiias.com/images/pdf/UPSC%20Prelims%20CSAT%202025.pdf`
- CSAT 2024 question paper (Set B): `https://www.drishtiias.com/images/pdf/UPSC_CSE_Prelims_2024_CSAT_Paper%20(1).pdf`
- Listing page (fetched): `https://drishtiias.com/free-downloads/prelims-previous-year-papers-2-csat-downloads`

**Where the official keys live.** UPSC publishes its own answer keys, but late:
the CSP 2026 result press note (upsc.gov.in, `[search-result content]`) states
that marks, cut-offs and answer keys are uploaded "only after the entire
process of the Civil Services Examination… is over". A coaching page
(vajiramandravi.com, `[search-result content]`) reports the 2025 official key
was uploaded on 13 May 2026 — consistent with the Drishti mirror's filename
`AnsKeyCivilServicesP-Exam-2025-GeneralStudies-II-130526.pdf`. UPSC also runs
an objection window: the CSP 2026 examination notification
(`upsc.gov.in/sites/default/files/Notif-CSP-2026-Engl-060226Rev.pdf`,
`[search-result content]`) specifies a 5-day question-paper representation
window (QPRep portal) after each prelims.

Official-format keys, fetched as scans and read directly (the `CS(P)-YYYY`
header, the per-series pages, and the "No. of Questions taken for Scoring /
Dropped" columns are UPSC's own key format):

- CSAT 2025 official key, all four series:
  `https://www.drishtiias.com/images/pdf/AnsKeyCivilServicesP-Exam-2025-GeneralStudies-II-130526.pdf`
- CSAT 2024 official-format key, all four series:
  `https://www.drishtiias.com/images/pdf/UPCS_CSE_Prelims_2024_Answer_Key_GS2%20(1).pdf`

That the 2024 file is genuinely UPSC's key (not a coaching mimic) was tested
against Edukemy's independently published Set-A key
(`https://edukemy.com/blog/wp-content/uploads/2024/06/CSAT-2024-Set-A-Solution-1.pdf`,
`[search-result content]`): the official Set-A page agrees with Edukemy at
Q1 (b), Q8 (c) and Q9 (d) — 3 for 3 on uncontroversial questions.

**How well it maps to our arc.** Well. CSAT numeracy is 30–45 questions of 80
per year (coaching-counted tables: PW `https://www.pw.live/upsc/exams/csat-previous-year-question-paper`,
edutap `https://edutap.in/upsc-csat/previous-year-questions`, both
`[search-result content]`), and the arithmetic core of those questions is
exactly our arc: percent, ratio, averages, time & work, pipes (rates),
speed/relative speed, mixtures, SI. Seven questions verified end-to-end
below; six of the seven sit on our lessons 02–10 with zero re-costuming.

**Licensing.** upsc.gov.in carries no reuse licence statement; its footer says
"Content Owned by Union Public Service Commission". Exam papers are government
works under India's Copyright Act; mass reproduction by coaching sites is the
universal practice and we found no licence that authorises it. We found no
evidence of enforcement either, but absence of enforcement is not a licence.
The cautious route (§4.5) follows from this.

**Verdict.** Top source. Official paper, official key, public, cheap to
verify, on-arc. One probable official-key error found (§2.2) — which is itself
the argument for our verify-first pipeline.

### 1.2 CAT — excellent questions, official key exists but is login-gated; coaching reconstructions are good but lossy in provenance

**Where the official key lives.** iimcat.ac.in releases each year's question
paper, response sheet and *provisional* answer key behind the candidate login,
runs a paid objection window, then a final key. From the Hitbullseye page
(fetched directly, `https://mba.hitbullseye.com/cat/cat-2025-answer-key.php`):
CAT 2025 (exam 30 Nov 2025) — provisional key 4 Dec 2025; objections 8–10 Dec
(₹1,200 per question, refunded if valid); **187 objections received, and one
QA answer was changed: a logarithm question's key was corrected from 2 to
0**; final key 17 Dec 2025; results 24 Dec 2025. So even the official
*provisional* key ships with errors; the final key is the reference, and it
is not published as a document — candidates see it in login.

**What circulates publicly.** Coaching reconstructions of the real papers,
hosted per-slot with per-question solutions. Fetched directly for this report:

- 2IIM, CAT 2024 Slot 1 Quant, Qn 6 (rent/percent):
  `https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-6.shtml`
- 2IIM, same paper, Qn 12 (SI):
  `https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-12.shtml`
- 2IIM, same paper, Qn 21 (P&L):
  `https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-21.shtml`
- Slot paper with solutions (Cracku) `[search-result content]`:
  `https://cracku.in/cat-2024-slot-1-quant-question-paper-solved`

**Two provenance hazards, both documented in this run.**
(a) *Renumbering*: the same slot-1 2024 questions appear as Q55/Q60/Q61
(Cracku, official numbering), as Qn 6/Qn 21/… (2IIM, renumbered), and as
Q18/Q20 (a third-party compiled PDF `[search-result content]`).
(b) *Option reordering*: the same question carries different option orders on
different sites (e.g. 2IIM lists the P&L answers as 10/15/20/14, Cracku as
15/14/10/20). An ingestion schema must store the answer **value**, never just
the option letter.

**How well it maps to our arc.** Arithmetic is a large share of CAT QA — 2IIM's
own header note (fetched) says 2024 quant was "dominated by Algebra followed
by Arithmetic… Speed-time-distance, Mixture and Alligations". A topic
breakdown of slot 1 `[search-result content]` (aptitude360) counts one
question each for Averages, Mixture, Percentage, P&L, Ratio, SI/CI, TSD,
Time & Work in a 22-question section. Four verified below; all four are
arc-pure.

**Licensing.** The papers are the IIMs' property; CAT is their registered
trademark (2IIM's own footer, fetched: "CAT®… is a registered trademark of
the Indian Institutes of Management. This website is not endorsed or approved
by IIMs."). Coaching reproduction is unlicensed and universal. The cautious
route: a small, attributed, curated set; see §4.5.

**Verdict.** High-quality questions, reliable arithmetic keys (4/4 matched my
own computation after I corrected my own arithmetic — §2.5), but no public
official key and shaky numbering. Secondary source, small volume, answer
values recorded, two coaching keys cross-checked per item.

### 1.3 SSC CGL — official keys exist (tentative + final); not verified end-to-end this pass

SSC is the one major exam that publishes answer keys as a matter of routine:
the ssc.gov.in answer-key page (`https://ssc.gov.in/home/answer-key`,
`[search-result content]`; direct fetch returns an empty JS shell) lists
per-exam "Tentative Answer Keys along with Candidates' Response Sheet(s)" with
challenge windows, plus "Final Answer Key" notices — e.g. CGL 2025 Tier-I
final key notice of 09.01.2026, login at `sscexam.cbexams.com`
(`https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Answer_key_09012025.pdf`,
`[search-result content]`). SSC also hosts a previous-year-question-paper
page (`https://ssc.gov.in/for-candidates/previous-year-question-paper`,
`[search-result content]`). Third-party mirrors host shift-wise papers
"with the official answer key" (e.g. esenotes.com, careerpower.in,
`[search-result content]`).

The obstacle for us: question papers and keys are distributed through the
candidate-login response-sheet system, not as combined public PDFs, so
end-to-end verification of an SSC question against its official key needs a
second pass with those login-gated PDFs. Coaching-claimed "official" SSC
papers circulate freely, but we did not verify one, so SSC stays **candidate
status**: promising (official keys exist), unproven here.

**Licensing.** Same position as UPSC (government work, no licence statement
found, mass reproduction is the norm). Cautious route applies.

### 1.4 RBI Grade B — no official papers publicly; memory-based reconstructions are demonstrably lossy

RBI does not publicly release Grade B Phase-1 papers. What exists is coaching
"recollected" papers. Fetched and read directly: EduTap's 315-page compilation
`https://edutap.in/wp-content/uploads/2026/04/RBI-Grade-B-Phase-1-PYQ-book-2021-2025.pdf`
— which is honest about what it is: "Recollected Questions", with a
disclaimer that "minor variations in question wording or options may exist
due to the memory-based nature of this compilation".

The lossiness is not hypothetical. In the 2021 quant section of that very
PDF: Q81 reads "A shopkeeper sells articles at a certain profit. Find out the
amount of profit." — no numbers at all. Q82 reads "Find lateral surface area
of a cylinder." — no dimensions. Q86's Quantity II is internally
inconsistent: a 30-litre mixture with water:milk = 3:7 (so 9 water, 21 milk)
asks how much **milk must be added** to make milk:water = 1:2 — adding milk
to a milk-rich mixture can never invert the ratio. The PDF's own answer key
marks Q86 as "A" (Quantity I > Quantity II), which cannot be checked against
a question that has no coherent Quantity II.

Older RBI Phase-2 papers (2011–2014) are reported to sit on rbi.org.in
(education.indianexpress.com, `[search-result content]`); RBI's current
recruitment portal (opportunities.rbi.org.in) is CAPTCHA-gated to this agent
(fetched: blocked). Those papers are descriptive-stage (English/ESI/FM), not
quant MCQs, and are out of our arc anyway.

**Verdict.** No-go for the item bank. Memory-based text cannot be
machine-verified when the numbers themselves are unreliable, and there is no
official key to appeal to.

### 1.5 IBPS PO / SBI PO — no official papers exist at all

Multiple independent sources agree: "IBPS does not publish official previous
year question papers" and "does not publish the question papers or the answer
keys" (bookofexams.in, fetched via search; careers360.com, adda247.com,
testbook.com, prepp.in, careerpower.in — all `[search-result content]`).
Everything circulating is memory-based. Same verdict as RBI: no-go. There is
nothing here our pipeline can verify.

---

## 2. Verification results — 11 questions solved by hand against published keys

Every question below was solved by me, with visible arithmetic, before any
key was consulted. Full texts and worked solutions are in Appendix A;
this section states the outcomes.

| # | Exam / year | Question (short) | My answer | Published key | Verdict |
|---|---|---|---|---|---|
| 1 | CSAT 2025 Set A Q39 | tram overtaking two walkers | 20 m → (c) | official: C | match |
| 2 | CSAT 2025 Set A Q45 | three pipe-sets fill a tank | 16 min → (d) | official: D | match |
| 3 | CSAT 2025 Set A Q59 | X, Y, Z work phases, Y finishes | n = 4 → (b) | official: B | match |
| 4 | CSAT 2025 Set A Q75 | runs with X:Y = Y:Z, total 37 | cannot be determined → (d) | official: D | match (see §2.1) |
| 5 | CSAT 2025 Set A Q78 | average of three numbers, r? | r = k → (a) | official: A | match |
| 6 | CSAT 2024 Set B Q7 | men, 6k days → 5k days | +20% → (c) | official Set-A page: C; **official Set-B page: A** | **discrepancy (§2.2)** |
| 7 | CSAT 2024 Set B Q8 | X/Y/Z one-at-a-time hours | 6 h 45 min → (c) | official Set-B: C | match |
| 8 | CAT 2024 S1 (Cracku Q60) | SP fixed for 40% profit | ₹14 | 2IIM: 14 | match |
| 9 | CAT 2024 S1 (2IIM Qn 12) | SI in bank A then bank B | 6 years | 2IIM: 6 | match |
| 10 | CAT 2024 S1 (Cracku Q55) | three earners' rent share | 13.26 | 2IIM: 13.26; Cracku: 13.26 | match (see §2.5) |
| 11 | CAT 2024 S1 (Cracku Q61) | milk replaced by water 4× | 1 : 80 | solutions PDF: 1:80 (option B) | match |

### 2.1 One ambiguity, handled correctly by the official key

CSAT 2025 Q75 (Appendix A.4) is genuinely double-solvable: (X, Y, Z) =
(16, 12, 9) and (9, 12, 16) both sum to 37 and both satisfy Y² = XZ, and
those are the only two positive-integer solutions. The correct answer is
(d) "cannot be determined". The official key says D. The coaching keys
available for cross-checking (Drishti, ForumIAS, Ungist — fetched via search
results) also say (d). This is a good sign for the official key's quality:
it did not paper over an ambiguity.

### 2.2 One probable error inside the official key itself

This is the report's most important single finding, so the full evidence
chain:

1. The Set-B 2024 paper (fetched, scanned cover `KSPC-B-GSPT`) has Q7 as:
   "A certain number of men can complete a piece of work in 6k days… By what
   percent should the number of men be increased so that the work can be
   completed in 5k days?" with options (a) 10%, (b) (50/3)%, (c) 20%,
   (d) 25%. I read the option order directly from the paper scan at two
   crops; it is the standard order.
2. The arithmetic is unambiguous: M × 6k = M′ × 5k ⟹ M′ = 1.2M ⟹ +20% ⟹
   option (c). No reading of the question yields 10%.
3. The official-format key's **Series-A page**, at its Q7 row, reads C —
   verified two ways: my full-resolution glyph read (an open-right "C") and
   Edukemy's independent Set-A key ("7. c") plus their worked solution.
4. The official-format key's **Series-B page**, at its Q7 row — anchored by
   reading the printed question-number digits "1", "7", "8", "9" in the
   same column at the same rows — reads **A**. The glyph was rendered at
   full resolution: apex, diverging legs, crossbar. It is an unambiguous
   sans-serif A. The neighbouring cells behave: Set-B Q8 = C, matching both
   my computation and every coaching key; Set-B Q9 = D, matching Edukemy.
   So the row alignment is not systematically shifted.
5. Same question, same option order, two series, two different letters in
   the same official key document.

I could not cleanly read the Set-C and Set-D pages' Q7 cells (their scans
are offset and smudged), so I state only what I verified: Set-A says C,
Set-B says A, and the computed answer is C. **Probable conclusion: the
official Series-B key entry for CSAT 2024 Q7 is wrong.** The honest framing
for the repo: even an official key is a document with a data-entry process,
and official ≠ verified. Our pipeline treats every key — official included —
as a claim to be checked by computation, never as ground truth.

### 2.3 Coaching keys churn within days

Drishti published its own CSAT 2025 Set-A answer key at least three times in
the five days after the exam (three distinct PDFs, fetched via search results,
dated 25, 28 and 29 May 2025). Values visibly change between versions for the
same question: Q42 goes c → b → a across the three; Q4 goes c → b → c; Q63
goes d → a → c. Any pipeline that snapshots "the coaching key" once will
ingest somebody's draft. (On the five 2025 questions I verified, all three
Drishti versions and the official key agree with my computation — the churn
was on other questions. The lesson stands regardless: a coaching key is a
moving target until the official key lands, ~a year later.)

### 2.4 Memory-based sources fail at the transcription layer

See §1.4: RBI "recollected" papers contain questions with no numbers and
questions that are internally impossible as transcribed. This is not a
coaching-quality problem — EduTap's compilation is careful about what it is —
it is a structural property of memory-based material. A pipeline whose
contract is "every answer machine-verified from the question text" cannot
ingest such sources at all, because the question text itself is the
unverified layer.

### 2.5 My own near-miss — reported because it argues for the pipeline

On the CAT rent question (Appendix A.10), my first hand-pass computed the
October income total as 19.27k instead of 21.27k (an addition slip:
8.8 + 6.72 = 15.52; 15.52 + 5.75 = 21.27), which would have made me call
every published key wrong. Cross-checking against three published solutions
before writing anything caught my error, not theirs. The final answer,
13.26, is correct and now machine-derivable from the verify spec. One
arithmetic slip in eleven hand-solves is a fine personal rate and an
unacceptable shipping rate — which is exactly why the pipeline below
requires computation first, cross-check second, machine-check always.

---

## 3. Count of wrong keys found

Stated plainly, because the task asks:

1. Official keys: **1 probable error** — UPSC CSAT 2024, Series-B page, Q7
   keyed (a) where the computed and Series-A-keyed answer is (c) 20%
   (evidence chain in §2.2). Six of the seven UPSC official-key reads
   matched my computation.
2. Coaching keys: **0 wrong** among the 11 verified questions — but with
   documented instability (§2.3) and provenance loss (§1.2 renumbering and
   option reordering).
3. Official *provisional* CAT key (2025): **1 error corrected after
   objections** (a QA logarithm question, key changed 2 → 0; fetched from
   Hitbullseye §1.2) — evidence that provisional keys of every kind err and
   that objection windows exist precisely because of this.
4. Memory-based keys: **unverifiable** — at least one documented question
   whose text is internally inconsistent (RBI 2021 Q86), so "wrong key" is
   not even well-defined there.

---

## 4. The proposed pipeline

### 4.1 Ingestion schema (extends the LESSON_TEMPLATE example object)

One file per exam item, `content/bank/<exam>/<year>/…` or a single
`content/bank.json` — a repo decision, not a research one. The object:

```jsonc
{
  // identity — same conventions as lesson examples, prefix xNN- per lesson
  // when the item is assigned to one
  "id": "x05-cat-2024-s1-pl40",

  // provenance — the fields that make the bank auditable
  "exam": "CAT",                       // CAT | UPSC-CSAT | SSC-CGL
  "year": 2024,
  "slot_or_set": "Slot 1",             // CAT slots / UPSC series A-D
  "source_qno": "Q60",                 // the source's own numbering + which source
  "source_qno_note": "Cracku numbering; 2IIM lists this as Qn 21",
  "source_url": "https://cracku.in/cat-2024-slot-1-quant-question-paper-solved",
  "source_kind": "coaching-reconstruction",   // or "official-scan-mirror"
  "fetched_on": "2026-11-29",

  // the question, verbatim
  "text": "The selling price of a product is fixed to ensure 40% profit…",
  "options": [
    { "label": "a", "value": 10 },
    { "label": "b", "value": 15 },
    { "label": "c", "value": 20 },
    { "label": "d", "value": 14 }
  ],

  // answers — value first, letter second, provenance always
  "official_answer": {
    "value": 14, "letter": "d",
    "provenance": "coaching-key",       // "official-key-mirror" | "none-public"
    "note": "2IIM: Choice D, 14; Cross-checked vs Cracku (value 14)."
  },
  "our_answer": { "value": 14, "display": "₹14" },
  "cross_checks": [
    { "source": "2IIM", "url": "…quants-question-21.shtml", "value": 14, "agreed": true },
    { "source": "Cracku", "url": "…", "value": 14, "agreed": true }
  ],

  // machine-checkability — same verify spec grammar as lessons
  "rung": "L5",
  "verify": { "type": "find_base", "result": 14, "factor": 1.4 },
  "estimate": "₹10-ish cost, so SP is ₹14-ish; if you get ₹5, you solved for the cost.",
  "steps": [
    "SP = CP × 1.40.",
    "Second world: CP′ = 0.6x, SP′ = 1.4x − 5, and SP′ = 1.5 × CP′.",
    "1.4x − 5 = 0.9x ⟹ 0.5x = 5 ⟹ x = 10.",
    "Original SP = 1.4 × 10 = ₹14."
  ],
  "distractors": [
    { "value": 10, "misconception": "BASE-ERROR",
      "note": "₹10 is the COST, not the selling price — the question asks SP.",
      "verify": { "type": "equals", "value": 10 } }
  ],

  // attribution + licensing, on every item
  "attribution": "CAT 2024, Slot 1, QA (conducted by the IIMs). Answer computed first, then cross-checked against 2IIM and Cracku reconstructions.",
  "license_note": "Question text is the IIMs' IP; reproduced as a single curated item with attribution. See docs/exam-sources-research.md §4.5."
}
```

Rules that fall out of this research and belong in the schema's contract:

1. Store the answer **value**, never only the option letter (option orders
   differ across sources; §1.2).
2. Record the source's own question numbering *and* which source numbered it
   (renumbering hazard; §1.2).
3. `provenance` on every answer: `official-key-mirror`, `coaching-key`, or
   `none-public` (CAT). An item whose provenance is a single coaching key
   and whose computation disagrees does not ship until resolved —
   investigation, not majority vote.
4. "Cannot be determined"-type answers (CSAT has them; A.4 is one) get
   `verify: { "type": "reasoned", "checked_by": "two-humans", "note": "…" }`
   — a documented exception with two independent hand solutions recorded in
   the item, because `check_math.py` cannot (and should not pretend to)
   machine-check those.

### 4.2 Workflow — eight gates, in order

1. **Fetch** from an official artefact where one exists (UPSC paper/key
   scans, SSC response sheets) or, for CAT, from a reconstruction — logging
   URL, date, and `source_kind`.
2. **Transcribe** verbatim, including option order. Fractions and mixed
   numbers are the highest-risk glyphs (this run: "3/8th" and "8⅔" each
   needed zoomed reads plus one independent text source before I trusted
   them). Two independent transcriptions for scanned sources.
3. **Verify by computation, first.** An independent solve with visible
   arithmetic and an estimate-first line, before any key is opened. This is
   the step that caught a wrong official key (§2.2) — and my own slip (§2.5).
4. **Cross-check the key(s).** Official key where it exists; otherwise at
   least two independent coaching keys. Disagreement is a finding to
   investigate and record (§2.2's chain is the model), never a vote to
   settle quietly.
5. **Author the solution** in our voice: estimate line, steps with the
   arithmetic visible, distractors each tagged to a named misconception from
   `content/misconceptions.json`, each distractor's wrong path recomputed by
   its own verify spec wherever possible.
6. **Machine-check** via `scripts/check_math.py`. A new structure gets a new
   verify type with a test in `tests/test_checks.py`, per LESSON_TEMPLATE.
   Needed new types from this run alone: `rate_combine` (A.2 pipes),
   `work_phases` (A.3), `rel_speed_length` (A.1). Others map to existing
   types (`find_base`, `pct_change`, `swing`, `alligation`, `weighted_avg`).
7. **Human pass**: a second solver solves from the transcribed text alone,
   blind to the first solve. Both solutions recorded in the item. This is
   the "twice-hand-verified" bar from the repo's quality rules.
8. **Commit** only when gates 1–7 are green. Key disagreements do not block
   shipping per se, but they must be resolved or documented in the item's
   `note` before commit.

### 4.3 Volume recommendation

1. **3–4 exam-authentic items per lesson**, slotted into the existing L5
   rung of the ladder (which is already defined as "exam-authentic, minimal
   cues, estimate-check required" — the bank simply gives that rung real
   inventory). Across 12 lessons that is **36–48 in-lesson items**.
2. **A held-out "real exam set" eval page**: 24–30 additional questions,
   mixed across lessons and sources, never shown inside any lesson body, so
   it measures cold transfer rather than memory of a seen item. This mirrors
   the lab's held-out-split discipline: development items are for teaching,
   the eval set is looked at once per acceptance cycle.
3. Total bank: **60–80 verified items** — an honest size given that each
   item passes eight gates, and large enough to make the "exam-authentic"
   claim real rather than decorative.
4. Source mix: **UPSC CSAT ~60–70%** (official paper + official key + on-arc
   arithmetic), **CAT ~25–30%** (higher difficulty ceiling; small and
   attributed per §4.5), **SSC CGL 0–10%** (only after a verification pass on
   its login-gated official keys, which this run did not complete).
   **RBI / IBPS / SBI: 0%** — no-go per §1.4–1.5.
5. Per-lesson topic fit observed in this run: percent and ratio questions
   are plentiful everywhere; speed and mixtures skew CAT; time & work and
   averages are plentiful in CSAT. Lessons 00–01 (numbers, fractions) will
   lean on CSAT's basic-numeracy items; lesson 11 (capstone) takes the
   hardest one from each source.

### 4.4 What we deliberately do not ingest

1. Memory-based papers (RBI, IBPS, SBI) — unverifiable at the transcription
   layer (§2.4).
2. Any item whose answer cannot be machine-checked AND cannot be
   twice-hand-verified.
3. Reading-comprehension, data-sufficiency and pure-reasoning items — off
   the arc, and data-sufficiency items resist our verify-spec grammar.
4. Anything where the published keys disagree and the disagreement is not
   understood (no majority voting).

### 4.5 Licensing — what we found, and the cautious route

Facts: no official site we touched states a reuse licence for exam papers;
UPSC and SSC content is owned by government bodies, CAT papers by the IIMs;
reproduction by commercial coaching sites is universal, unlicensed (as far as
anything we fetched states), and we found no enforcement action — but also no
authorisation. India's Copyright Act vests copyright in government works, and
nothing in the fetched pages waives it for UPSC/SSC material. This section is
research, not legal advice.

The cautious route this repo should take:

1. **Prefer UPSC CSAT and SSC items**, from officially released papers, in
   small curated counts with per-item attribution (exam, year, series/slot,
   link to the official source) — this is also the practice overwhelmingly
   tolerated across the ecosystem, and the source is a public government
   document that UPSC itself distributes for practice.
2. **Keep CAT items a small, clearly attributed set** (the IIMs' IP; they
   also publish papers via login, i.e. they intend candidates to see them).
   If the bank scales beyond ~30 CAT items, seek written permission from the
   IIM CAT convener before scaling further.
3. **Never reproduce a coaching site's own content** (their solutions, their
   compiled PDFs, memory-based reconstructions) — that copies a private
   product rather than a public document, and it is the worst provenance
   available anyway.
4. Where licensing is unclear — which is everywhere — say so on the item
   (`license_note`) and keep the count small. Smallness is the hedge.

---

## 5. Go / no-go

**Go**, with the shape above: build the bank on UPSC CSAT as the primary
source (official paper + official key, on-arc, cheap to verify), CAT as a
small attributed secondary (best difficulty ceiling; two-key cross-check
discipline), SSC as a candidate pending one verification pass, and banking
exams excluded. Start with 3–4 items per lesson plus a held-out eval set
(60–80 items total), and run every item through the eight gates. The
single most important pipeline rule, earned by this run's findings: the
computed answer is the primary key; every published key — official included —
is a cross-check, because official keys contain data-entry errors (§2.2) and
provisional keys contain wrong answers that get corrected only under
objection (§1.2).

---

## Appendix A — the verified questions

Format per item: source and fetch status; question text (transcribed);
my worked answer, arithmetic visible; the published key and its verdict.
CSAT texts are transcribed from the scanned official papers; transcription
was zoomed at every fraction or mixed number, and each such read was
confirmed against an independent text source.

### A.1 — CSAT 2025, Set A, Q39 (relative speed)

**Source.** UPSC CSAT 2025 question paper (Set A), Drishti mirror,
`https://www.drishtiias.com/images/pdf/UPSC%20Prelims%20CSAT%202025.pdf`
(fetched; scanned pages OCR'd). Official key (Series A page), Drishti mirror
of the UPSC key, `https://www.drishtiias.com/images/pdf/AnsKeyCivilServicesP-Exam-2025-GeneralStudies-II-130526.pdf`
(fetched; key letters read from the scan at full resolution, row anchored on
the printed Q-number digits).

**Question.** A tram overtakes 2 persons X and Y walking at an average speed
of 3 km/hr and 4 km/hr in the same direction and completely passes them in
8 seconds and 9 seconds respectively. What is the length of the tram?
(a) 15 m  (b) 18 m  (c) 20 m  (d) 24 m

**My worked answer.** The tram passes each walker at its speed relative to
that walker; the distance covered in that time is the tram's own length L.

- Walker X: L = (v − 3) km/h × 8 s
- Walker Y: L = (v − 4) km/h × 9 s
- Equal L: 8(v − 3) = 9(v − 4) ⟹ 8v − 24 = 9v − 36 ⟹ v = 12 km/h.
- L = (12 − 3) × 1000/3600 m/s × 8 s = 2.5 × 8 = 20 m.

Estimate first: the two passing times are close (8 s vs 9 s), so v must sit
far above 4 km/h, and L comes out a small multiple of the relative speed —
metres, not hundreds of metres. **Answer: (c) 20 m.**

**Key verdict.** Official key: C. Match. Coaching keys (Drishti, ForumIAS,
Ungist — fetched via search results) also say (c). This maps to lesson 09
(relative speed as rate addition wearing a costume); needs a new verify
type (`rel_speed_length`: L from two relative-speed passes).

### A.2 — CSAT 2025, Set A, Q45 (pipes and tanks = rates)

**Source.** Same paper and key as A.1. The critical glyph — "3/?th of the
tank" — was zoom-read twice and reads **3/8th**.

**Question.** A set (X) of 20 pipes can fill 70% of a tank in 14 minutes.
Another set (Y) of 10 pipes fills 3/8th of the tank in 6 minutes. A third set
(Z) of 16 pipes can empty half of the tank in 20 minutes. If half of the
pipes of set X are closed and only half of the pipes of set Y are open, and
all pipes of the set (Z) are open, then how long will it take to fill 50% of
the tank? (a) 8 minutes (b) 10 minutes (c) 12 minutes (d) 16 minutes

**My worked answer.** Convert each set to a whole-tank rate, then halve the
right ones.

- X fills 70% in 14 min ⟹ whole tank in 14/0.7 = 20 min ⟹ full-set rate
  1/20 tank/min; half the pipes ⟹ 1/40.
- Y fills 3/8 in 6 min ⟹ whole tank in 6 ÷ (3/8) = 16 min ⟹ rate 1/16;
  half the pipes ⟹ 1/32.
- Z empties half in 20 min ⟹ empties the tank in 40 min ⟹ rate −1/40.
- Net: 1/40 + 1/32 − 1/40 = 1/32 tank/min. The half-X inflow exactly cancels
  the Z drain — the designed trap.
- 50% at 1/32 per minute: (1/2) ÷ (1/32) = 16 minutes.

Estimate first: Y alone (half-open) would need 16 minutes for the whole tank;
with Z fighting and half-X helping to cancel Z, 50% should land near that
same 16. **Answer: (d) 16 min.**

**Key verdict.** Official key: D. Match. This is lesson 08's "'per' is the
whole game" — rates add, times never do. Needs `rate_combine`.

### A.3 — CSAT 2025, Set A, Q59 (time and work, phased)

**Source.** Same paper and key as A.1. The mixed number "8⅔ days" was
zoom-read and confirmed against three independent published texts
(superkalam.com, prepp.in, edurev.in — fetched via search results).

**Question.** X can complete one-third of a certain work in 6 days, Y can
complete one-third of the same work in 8 days and Z can complete three-fourth
of the same work in 12 days. All of them work together for n days and then X
and Z quit and Y alone finishes the remaining work in 8⅔ days. What is n
equal to? (a) 3 (b) 4 (c) 5 (d) 6

**My worked answer.** Work in units; take the total as 144 (LCM of 18, 24, 16).

- X: 1/3 in 6 days ⟹ full work in 18 days ⟹ 144/18 = 8 units/day.
- Y: 1/3 in 8 days ⟹ full work in 24 days ⟹ 6 units/day.
- Z: 3/4 in 12 days ⟹ full work in 16 days ⟹ 9 units/day.
- Together: 8 + 6 + 9 = 23 units/day.
- Y alone for 26/3 days: 6 × 26/3 = 52 units.
- Remaining for the trio: 144 − 52 = 92 units ⟹ n = 92 ÷ 23 = 4.

Estimate first: the trio does ~23/day; Y's tail is ~6/day; the split must
make the two phases sum to 144 — so n must be a bit above half the "all
three" time (144/23 ≈ 6.3), i.e. 4 or 5. **Answer: (b) 4.**

**Key verdict.** Official key: B. Match; all fetched coaching solutions
(prepp.in, superkalam.com, edukemy `[search-result content]`) also give 4
with the same 144-unit working. Needs `work_phases`.

### A.4 — CSAT 2025, Set A, Q75 (ratio, genuinely ambiguous)

**Source.** Same paper and key as A.1.

**Question.** In a T20 cricket match, three players X, Y and Z scored a
total of 37 runs. The ratio of number of runs scored by X to the number of
runs scored by Y is equal to ratio of number of runs scored by Y to number of
runs scored by Z. Value-I = Runs scored by X, Value-II = Runs scored by Y,
Value-III = Runs scored by Z. Which one of the following is correct?
(a) Value-I < Value-II < Value-III
(b) Value-III < Value-II < Value-I
(c) Value-I < Value-III < Value-II
(d) Cannot be determined due to insufficient data

**My worked answer.** X:Y = Y:Z means Y² = XZ, with X + Y + Z = 37.

- Try Y = 12: XZ = 144 and X + Z = 25 ⟹ X, Z = 16 and 9 (since 16 × 9 = 144).
  Both (X, Y, Z) = (16, 12, 9) and (9, 12, 16) satisfy everything: sum 37,
  Y² = 144 = XZ, and X:Y = Y:Z holds in both orders (16:12 = 12:9 = 4:3;
  9:12 = 12:16 = 3:4).
- Exhaustive check: writing X = m²k, Z = n²k, Y = mnk (the general form of
  Y² = XZ), the sum is k(m² + mn + n²) = 37; 37 is prime so k = 1, and the
  only (m, n) with m² + mn + n² = 37 are (3, 4) and (4, 3) — exactly the two
  solutions above.

Two valid triples give contradictory orderings (X > Z in one, X < Z in the
other). **Answer: (d) cannot be determined.**

**Key verdict.** Official key: D. Match — and this is the strongest single
data point for the official key's quality: the ambiguity is real, and the
key acknowledged it. (Coaching keys agree on (d).) This item type is the
documented twice-hand-verified exception in the schema (§4.1, rule 4).

### A.5 — CSAT 2025, Set A, Q78 (average as a fulcrum)

**Source.** Same paper and key as A.1.

**Question.** The average of three numbers p, q and r is k. p is as much
more than the average as q is less than the average. What is the value of r?
(a) k (b) k − 1 (c) k + 1 (d) k/2

**My worked answer.** This is the fulcrum picture of lesson 06 made literal.

- p + q + r = 3k.
- "p is as much more than the average as q is less": p − k = k − q ⟹
  p + q = 2k.
- So r = 3k − 2k = k. p's excess exactly cancels q's deficit; r must sit
  exactly on the fulcrum.

Estimate first: no numbers at all — the answer must be built from k alone,
which already suggests r = k. **Answer: (a) k.**

**Key verdict.** Official key: A. Match. Maps to existing types (a
one-step `equals`-style item, or a small extension of `mean_shift`).

### A.6 — CSAT 2024, Set B, Q7 (percent + time and work) — the discrepancy item

**Source.** CSAT 2024 question paper (Set B, cover code KSPC-B-GSPT), Drishti
mirror, `https://www.drishtiias.com/images/pdf/UPSC_CSE_Prelims_2024_CSAT_Paper%20(1).pdf`
(fetched; Q7's option order read at two crops). Official-format key:
`https://www.drishtiias.com/images/pdf/UPCS_CSE_Prelims_2024_Answer_Key_GS2%20(1).pdf`
(fetched; Series-A page read at Q7's row, Series-B page read at Q7's row).

**Question.** A certain number of men can complete a piece of work in 6k
days, where k is a natural number. By what percent should the number of men
be increased so that the work can be completed in 5k days?
(a) 10% (b) (50/3)% (c) 20% (d) 25%

**My worked answer.** Work is fixed, so man-days are conserved.

- M men × 6k days = M′ men × 5k days ⟹ M′ = 6M/5 = 1.2M.
- The increase is 0.2M on a base of M: +20%.

Estimate first: going from 6k to 5k days is a 1/6 reduction in time, so the
crew must grow by about a sixth — 20%, not 10%. **Answer: (c) 20%.**

**Key verdict.** Official Series-A page: C — match. **Official Series-B
page: A — no match.** Every coaching source fetched says (c): VisionIAS
(`cdn.visionias.in/value_added_material/6aaf8-upsc-cse-2024-paper-2_answerexplanation.pdf`,
`[search-result content]`), Edukemy Set-A key, sosinias, Ungist, iassetu —
all with the same man-days working. Full evidence chain and the probable-
error conclusion in §2.2. Pipeline consequence: keys are claims, not truth.

### A.7 — CSAT 2024, Set B, Q8 (time and work with a scheduling constraint)

**Source.** Same paper as A.6; official-format key Series-B page (fetched).

**Question.** X, Y and Z can complete a piece of work individually in 6
hours, 8 hours and 8 hours respectively. However, only one person at a time
can work in each hour and nobody can work for two consecutive hours. All are
engaged to finish the work. What is the minimum amount of time that they
will take to finish the work? (a) 6 hours 15 minutes (b) 6 hours 30 minutes
(c) 6 hours 45 minutes (d) 7 hours

**My worked answer.** Use the best worker as often as the rule allows.

- Rates per hour: X = 1/6, Y = 1/8, Z = 1/8. X can work every other hour at
  most; Y and Z fill the gaps without violating anyone's rest.
- Pattern X, Y, X, Z, X, Y: after 6 hours work done = 3 × (1/6) + 3 × (1/8)
  = 1/2 + 3/8 = 7/8. No schedule beats this: X is capped at 3 of the first
  6 hours, and Y/Z are the best filler rates.
- Hour 7: X is free (his last hour was 5). Remaining 1/8 at rate 1/6 takes
  (1/8)/(1/6) = 3/4 h = 45 min.
- Total: 6 h 45 min.

Estimate first: unconstrained trio would need 1/(1/6+1/8+1/8) = 1/(1/3) = 3
h; the one-at-a-time rule at best matches the best single worker's pace,
1/6 per hour, plus filler — so the answer must sit well above 6 × (1/6) = 1
and just past 6 hours. **Answer: (c) 6 h 45 min.**

**Key verdict.** Official Set-B key: C — match. VisionIAS, Edukemy, sosinias
(all `[search-result content]`) all say (c) with the same working. This
match at the adjacent row is part of what anchors the Set-B table read in
A.6's discrepancy.

### A.8 — CAT 2024, Slot 1, QA (Cracku Q60 / 2IIM Qn 21): profit and loss

**Source.** 2IIM reconstruction, fetched directly:
`https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-21.shtml`.
Also listed by Cracku as Q60 (`[search-result content]`). No public official
key (§1.2).

**Question.** The selling price of a product is fixed to ensure 40% profit.
If the product had cost 40% less and had been sold for 5 rupees less, then
the resulting profit would have been 50%. The original selling price, in
rupees, of the product is (2IIM's option order: 10 / 15 / 20 / 14).

**My worked answer.** Two worlds, one unknown.

- Let CP = x. Then SP = 1.4x (a ×1.4 on cost — lesson 05).
- Second world: CP′ = 0.6x (40% less), SP′ = 1.4x − 5, and profit is 50% on
  the new cost: SP′ = 1.5 × 0.6x = 0.9x.
- So 1.4x − 5 = 0.9x ⟹ 0.5x = 5 ⟹ x = 10.
- Original SP = 1.4 × 10 = ₹14.

Estimate first: the ₹5 gap bridges the two worlds' profits, so the cost is
around ₹10 and the SP around ₹14. **Answer: ₹14.**

**Key verdict.** 2IIM: Choice D, 14 — match. (Their worked solution is the
same equation.) Distractor ₹10 = BASE-ERROR (reporting the cost); ₹15 and
₹20 are arithmetic slips off the same base. Maps to existing types
(`find_base` with factor 1.4, or `swing`-style).

### A.9 — CAT 2024, Slot 1, QA (2IIM Qn 12): simple interest, two banks

**Source.** 2IIM, fetched directly:
`https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-12.shtml`.

**Question.** An amount of Rs 10000 is deposited in bank A for a certain
number of years at a simple interest of 5% per annum. On maturity, the
total amount received is deposited in bank B for another 5 years at a
simple interest of 6% per annum. If the interests received from bank A and
bank B are in the ratio 10 : 13, then the investment period, in years, in
bank A is (options 4 / 3 / 6 / 5).

**My worked answer.** SI = P × r × t / 100 — linear in both principal and
time (lesson 10: the SI base stays fixed).

- Bank A, t years: interest = 10000 × 5 × t/100 = 500t. Maturity amount =
  10000 + 500t.
- Bank B, 5 years at 6% on that amount: interest = (10000 + 500t) × 6 × 5/100
  = 3000 + 150t.
- Ratio: 500t : (3000 + 150t) = 10 : 13 ⟹ 6500t = 30000 + 1500t ⟹
  5000t = 30000 ⟹ t = 6.
- Check: A's interest 3000, amount 13000, B's interest 3900; 3000 : 3900 =
  10 : 13. ✓

**Answer: 6 years.** **Key verdict.** 2IIM: Choice C, 6 — match, with the
identical working. (A new verify type for chained-SI, or `linear` in two
unknowns plus a declared value.)

### A.10 — CAT 2024, Slot 1, QA (Cracku Q55 / 2IIM Qn 6): percent of income

**Source.** 2IIM, fetched directly:
`https://online.2iim.com/CAT-question-paper/CAT-2024-Question-Paper-Slot-1-Quant/quants-question-6.shtml`.
Cross-checked against Cracku's Q55 page and a third compiled PDF
(`[search-result content]`).

**Question.** In September, the incomes of Kamal, Amal and Vimal are in the
ratio 8 : 6 : 5. They rent a house together, and Kamal pays 15%, Amal pays
12% and Vimal pays 18% of their respective incomes to cover the total house
rent in that month. In October, the house rent remains unchanged while their
incomes increase by 10%, 12% and 15%, respectively. In October, the
percentage of their total income that will be paid as house rent, is nearest
to (2IIM's option order: 14.84 / 12.75 / 13.26 / 15.18).

**My worked answer.** Take incomes 8k, 6k, 5k.

- September rent = 0.15×8k + 0.12×6k + 0.18×5k = 1.2k + 0.72k + 0.90k
  = 2.82k. Fixed for October.
- October incomes: 8k×1.10 = 8.8k; 6k×1.12 = 6.72k; 5k×1.15 = 5.75k.
  Total = 8.8 + 6.72 + 5.75 = 21.27k.
- Percentage = 2.82/21.27 × 100 = 13.26%.

Estimate first: rent was 2.82/19 = 14.8% of September's income, incomes rose
~12%, so the October share should sit about a point-and-a-half below 14.8 —
13.3, not 14.8. **Answer: 13.26.**

**Key verdict.** 2IIM: 13.26; Cracku: 13.26; FundaMakers, AfterGrad,
CareerLauncher, Collegedunia `[search-result content]`: 13.26 — match.
Honesty note: my first hand-pass summed the October incomes as 19.27k
(an addition slip) and would have contradicted every key; §2.5 records this
because it is the pipeline's best argument. Maps to existing types
(`pct_of` sums + `pct_share`).

### A.11 — CAT 2024, Slot 1, QA (Cracku Q61): mixtures by replacement

**Source.** Question text from Cracku's slot page and Percentyl's listing
(`[search-result content]`); answer from a compiled slot-1 solutions PDF
(`[search-result content]`, `https://hh2srxmfl49aswte.public.blob.vercel-storage.com/Done%20CAT%202024%20Slot%201%20Paper%20with%20Solutions-3BwwqLOogPM1CpH9iJpEqm5AwukWlO.pdf`).

**Question.** A glass is filled with milk. Two-thirds of its content is
poured out and replaced with water. If this process of pouring out
two-thirds the content and replacing with water is repeated three more
times, then the final ratio of milk to water in the glass, is
(options include 1 : 26 / 1 : 80 / 1 : 27 / 1 : 81).

**My worked answer.** This is lesson 07's replacement law: each cycle
multiplies the milk's share by (1 − 2/3) = 1/3.

- After 4 cycles (the first plus three more): milk fraction =
  (1/3)⁴ = 1/81.
- Water = 1 − 1/81 = 80/81. Ratio milk : water = 1 : 80.

Estimate first: each round keeps only a third of the milk, so after four
rounds the milk is tiny and the ratio is 1 : (3⁴ − 1) = 1 : 80 — the
1 : 81 option is the trap for confusing "milk : whole glass" with
"milk : water". **Answer: 1 : 80.**

**Key verdict.** The compiled solutions PDF marks this answer as option B =
1 : 80 — match. 2IIM's own header note for the slot (fetched, §1.2) flags
Mixture and Alligation as a dominant 2024 arithmetic topic, which is how
this item was located. Maps to existing types (`scale_chain` with factors
[1/3, 1/3, 1/3, 1/3], then a `diff`).

---

## What this report deliberately did not do

1. No mass ingestion: eleven questions were verified, not a bank was built.
2. No repo file was touched except this one.
3. No claim about exam frequency, difficulty, or cutoffs beyond what a
   fetched source states; coaching-counted topic tables are marked as
   coaching-counted.
4. No legal advice in §4.5 — only the licensing facts as fetched, and a
   cautious route consistent with them.
5. SSC CGL was catalogued but not verified end-to-end; its status in §5 is
   "candidate, pending one verification pass", which is what the evidence
   supports.
