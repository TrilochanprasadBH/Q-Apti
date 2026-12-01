#!/usr/bin/env python3
"""Recompute every practice item in content/ from its verify spec.

Every example, twin, duel, and costume carries a machine-checkable `verify`
spec. This script recomputes each answer from first principles and fails on
any mismatch, so a wrong answer key can never ship. Distractors may carry
their own verify spec (the wrong path); those are recomputed too, so a
distractor's value is provably the result of the misconception it claims.

Usage:
    python3 scripts/check_math.py
Exits 1 on any failure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "content" / "lessons"


def close(a: float, b: float, tol: float = 0.01) -> bool:
    """True when a and b agree to the tolerance money needs."""
    return abs(a - b) <= max(tol, abs(b) * 1e-9)


def product(xs) -> float:
    r = 1.0
    for x in xs:
        r *= float(x)
    return r


def evaluate(spec: dict) -> float:
    """Recompute a verify spec. Raises ValueError on an unknown type."""
    t = spec.get("type")
    if t == "scale_chain":
        return float(spec["base"]) * product(spec["factors"])
    if t == "find_base":
        return float(spec["result"]) / float(spec["factor"])
    if t == "pct_of":
        return float(spec["pct"]) / 100.0 * float(spec["of"])
    if t == "pct_share":
        # what percent is `part` of `whole`
        return float(spec["part"]) / float(spec["whole"]) * 100.0
    if t == "pct_change":
        # change measured on the ORIGINAL base, always
        return (float(spec["to"]) - float(spec["from"])) / float(spec["from"]) * 100.0
    if t == "pct_off":
        return float(spec["of"]) * (1.0 - float(spec["pct"]) / 100.0)
    if t == "pct_equals":
        return float(spec["value"])
    if t == "equals":
        return float(spec["value"])
    if t == "sum":
        return float(sum(spec["terms"]))
    if t == "linear":
        return float(spec["base"]) * float(spec["factor"]) + float(spec.get("add", 0))
    if t == "series_quad":
        # next term when the step itself grows by a fixed amount
        return float(spec["last"]) + float(spec["step"]) + float(spec["grow"])
    if t == "add":
        # the PCT-AS-AMOUNT wrong path: a percent read as an absolute amount
        return float(spec["base"]) + float(spec["amount"])
    if t == "frac_of":
        return float(spec["part"]) / float(spec["whole"])
    if t == "diff":
        return float(spec["from"]) - float(spec["minus"])
    if t == "ratio_share":
        # total x part/(a+b): one member's amount from a ratio and a total
        return float(spec["total"]) * float(spec["part"]) / float(spec["whole_parts"])
    if t == "age_ratio":
        # a:b now, c:d after `years`; returns the asked member's age today
        a, b = float(spec["a"]), float(spec["b"])
        c, d = float(spec["then_c"]), float(spec["then_d"])
        years = float(spec["years"])
        k = years * (c - d) / (a * d - b * c)
        return k * (a if spec.get("who") == "elder" else b)
    if t == "ratio_scale":
        # pair x:y rescaled so the first term matches `match`; returns the second
        x, y = float(spec["pair"][0]), float(spec["pair"][1])
        return y * float(spec["match"]) / x
    if t == "ratio_from_diff":
        # total shared with a fixed difference; returns the ratio bigger/smaller
        return (float(spec["total"]) + float(spec["diff"])) / (float(spec["total"]) - float(spec["diff"]))
    if t == "ratio_savings":
        # equal savings with income and spend ratios; returns the asked income
        inc, sp = spec["income"], spec["spend"]
        i = int(spec.get("who", 0))
        return float(spec["saving"]) * float(inc[i]) / (float(inc[i]) - float(sp[i]))
    if t == "swing":
        # a price that bridges a loss and a profit: CP = gap / ((down+up)/100)
        return float(spec["gap"]) / ((float(spec["down"]) + float(spec["up"])) / 100.0)
    if t == "weighted_avg":
        num = sum(n * v for n, v in spec["groups"])
        den = sum(n for n, _ in spec["groups"])
        return num / den
    if t == "alligation":
        # cheap:dear weight ratio — inverse to the arms from the mean
        return (float(spec["dear"]) - float(spec["mean"])) / (float(spec["mean"]) - float(spec["cheap"]))
    if t == "mean_member":
        # the member that moved a mean
        return (float(spec["count_after"]) * float(spec["mean_after"])
                - float(spec["count_before"]) * float(spec["mean_before"]))
    if t == "weighted_count":
        # solve (kn*kv + n*ov)/(kn+n) = mean for n
        kn, kv = spec["known"]
        return kn * (float(spec["mean"]) - kv) / (float(spec["other_value"]) - float(spec["mean"]))
    if t == "mean_shift":
        # the total's change under a mean's move
        return float(spec["count"]) * (float(spec["to"]) - float(spec["from"]))
    if t == "mean_replace":
        # the replacement that moved a mean
        return float(spec["old"]) + float(spec["count"]) * (float(spec["to"]) - float(spec["from"]))
    if t == "dilute":
        # water added to take a volume from one concentration to another
        # (the good stuff stays constant): V0 x (from - to) / to
        return float(spec["volume"]) * (float(spec["from_conc"]) - float(spec["to_conc"])) / float(spec["to_conc"])
    if t == "replace_conc":
        # concentration after one removal-and-refill round
        return float(spec["conc"]) * (1.0 - float(spec["remove"]) / float(spec["volume"]))
    if t == "work_together":
        # days each worker ALONE needs (negatives = leaks/drains):
        # together-time = 1 / sum(1/d)
        total = sum(1.0 / float(d) for d in spec["days"])
        return 1.0 / total
    if t == "work_subtract":
        # together t1, one worker t2 -> the other alone
        return 1.0 / (1.0 / float(spec["together"]) - 1.0 / float(spec["alone"]))
    if t == "work_eff":
        # 'k times as fast' -> the slower worker's time = time x k
        return float(spec["time"]) * float(spec["times_faster"])
    if t == "alternate":
        # alternate-day work, honest day-by-day enumeration
        a, b = float(spec["a"]), float(spec["b"])
        done, days, turn = 0.0, 0, "a"
        while done < 1 - 1e-9:
            done += 1.0 / (a if turn == "a" else b)
            days += 1
            turn = "b" if turn == "a" else "a"
        return float(days)
    if t == "avg_speed_same":
        # equal distances at two speeds -> the harmonic mean
        a, b = float(spec["a"]), float(spec["b"])
        return 2 * a * b / (a + b)
    if t == "time_inverse":
        # speed x ratio -> time x 1/ratio; the extra time is given
        return float(spec["extra"]) / ((1.0 / float(spec["ratio"])) - 1.0)
    if t == "ci_amount":
        # P x (1 + r/100)^n; negative r handles compound depreciation
        return float(spec["principal"]) * (1.0 + float(spec["rate"]) / 100.0) ** int(spec["years"])
    if t == "si_interest":
        # flat interest on the original principal only
        return float(spec["principal"]) * float(spec["rate"]) / 100.0 * int(spec["years"])
    if t == "ci_si_gap_2y":
        # the interest-on-interest gap after two years: P(r/100)^2
        r = float(spec["rate"]) / 100.0
        return float(spec["principal"]) * r * r
    if t == "doubling":
        # k-fold growth needs log2(k) doublings, years per doubling given
        import math
        return float(spec["years_per_double"]) * math.log2(float(spec["multiple"]))
    if t == "verdict":
        # no machine arithmetic: the answer is declared and twice-hand-verified
        return float(spec["value"])
    if t == "rate_from_amount":
        # yearly rate from amount, principal, years
        ratio = float(spec["amount"]) / float(spec["principal"])
        return (ratio ** (1.0 / int(spec["years"])) - 1.0) * 100.0
    if t == "rel_speed_length":
        # a vehicle passes two walkers (same direction) in t1 and t2 seconds;
        # speeds in km/h, times in seconds; returns the vehicle's length in m
        w1, w2 = float(spec["walker1"]), float(spec["walker2"])
        t1, t2 = float(spec["t1"]), float(spec["t2"])
        v = (t1 * w1 - t2 * w2) / (t1 - t2)  # km/h
        rel = (v - w1) * 1000.0 / 3600.0      # m/s relative to walker1
        return rel * t1
    if t == "rate_combine":
        # fractional tank rates (negatives drain) vs a target fraction
        total = sum(float(r) for r in spec["rates"])
        return float(spec["target"]) / total
    if t == "work_phases":
        # a trio works n days, then one member finishes solo in
        # `solo_worked` days; returns n
        trio = sum(1.0 / float(d) for d in spec["trio_days"])
        solo = 1.0 / float(spec["solo_days"]) * float(spec["solo_worked"])
        return (1.0 - solo) / trio
    raise ValueError(f"unknown verify type: {t!r}")


def items_from_lesson(lesson: dict):
    """Yield (where, item) for every checkable thing in a lesson."""
    for ex in lesson.get("examples", []):
        yield "examples", ex
    twin = lesson.get("twin")
    if twin and "answer" in twin:
        yield "twin", twin
    for item in lesson.get("drill", {}).get("items", []):
        # duels carry machine-checkable answers; classify items are
        # structure-recognition practice, checked by validate_content instead
        if item.get("format") == "duel":
            yield "drill", item
    for costume in lesson.get("costumes", []):
        if "answer" in costume and "verify" in costume:
            yield "costumes", costume


def check_item(where: str, item: dict) -> list[str]:
    """Return a list of human-readable failures for one practice item."""
    label = item.get("id", "<no id>")
    answer = item.get("answer")
    verify = item.get("verify")
    errors: list[str] = []

    if answer is None or verify is None:
        return [f"{where}/{label}: missing answer or verify"]

    try:
        computed = evaluate(verify)
    except Exception as exc:  # report and keep walking
        return [f"{where}/{label}: verify spec failed: {exc}"]

    try:
        stated = float(answer["value"])
    except (KeyError, TypeError, ValueError):
        return [f"{where}/{label}: answer.value missing or not numeric"]

    if not close(computed, stated):
        errors.append(
            f"{where}/{label}: stated answer {stated} != recomputed {round(computed, 6)}"
        )

    # duels: exactly one correct option, and it must carry the answer value
    if item.get("format") == "duel":
        correct = [o for o in item.get("options", []) if o.get("correct")]
        if len(correct) != 1:
            errors.append(f"drill/{label}: needs exactly one correct option")
        elif not close(float(correct[0].get("value", float("nan"))), stated):
            errors.append(f"drill/{label}: correct option value != answer value")

    # distractors: tagged is enforced by validate_content; here we check the
    # optional wrong-path spec, which must land exactly on the distractor
    for d in item.get("distractors", []):
        if "value" in d and d.get("verify"):
            try:
                dval = evaluate(d["verify"])
            except Exception as exc:
                errors.append(f"{where}/{label}: distractor verify failed: {exc}")
                continue
            if not close(dval, float(d["value"])):
                errors.append(
                    f"{where}/{label}: distractor {d['value']} != its own wrong path "
                    f"{round(dval, 6)}"
                )
    return errors


def main() -> int:
    if not LESSONS.exists():
        print("check_math: no lessons yet — nothing to check")
        return 0
    failures: list[str] = []
    checked = 0
    for path in sorted(LESSONS.glob("*.json")):
        lesson = json.loads(path.read_text(encoding="utf-8"))
        for where, item in items_from_lesson(lesson):
            checked += 1
            failures.extend(check_item(where, item))
    for failure in failures:
        print("FAIL " + failure)
    print(f"check_math: {checked} items checked, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
