#!/usr/bin/env python3
"""Tests for the check engines. Run: python3 tests/test_checks.py

The checkers are the product's compiler; these tests are the compiler's
tests — they must fail if a verify type drifts.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_math as cm  # noqa: E402


class TestEvaluate(unittest.TestCase):
    def test_scale_chain(self):
        self.assertAlmostEqual(cm.evaluate({"type": "scale_chain", "base": 2000, "factors": [1.1, 1.1]}), 2420)

    def test_scale_chain_three_links(self):
        self.assertAlmostEqual(cm.evaluate({"type": "scale_chain", "base": 10000, "factors": [0.9, 0.9, 0.9]}), 7290)

    def test_find_base(self):
        self.assertAlmostEqual(cm.evaluate({"type": "find_base", "result": 54, "factor": 1.2}), 45)

    def test_pct_of(self):
        self.assertAlmostEqual(cm.evaluate({"type": "pct_of", "pct": 18, "of": 500}), 90)

    def test_pct_off_is_the_base_error_path(self):
        # 54 - 20% of 54 = 43.2, the classic wrong answer for the reverse item
        self.assertAlmostEqual(cm.evaluate({"type": "pct_off", "pct": 20, "of": 54}), 43.2)

    def test_unknown_type_raises(self):
        with self.assertRaises(ValueError):
            cm.evaluate({"type": "nope"})

    def test_add_is_the_pct_as_amount_path(self):
        # 500 + 18 = 518: reading "18%" as the number 18
        self.assertAlmostEqual(cm.evaluate({"type": "add", "base": 500, "amount": 18}), 518)

    def test_pct_share(self):
        # 200 of 500 = 40%
        self.assertAlmostEqual(cm.evaluate({"type": "pct_share", "part": 200, "whole": 500}), 40)

    def test_pct_change_measures_on_the_original(self):
        self.assertAlmostEqual(cm.evaluate({"type": "pct_change", "from": 40000, "to": 52000}), 30)

    def test_sum(self):
        self.assertAlmostEqual(cm.evaluate({"type": "sum", "terms": [98, 37]}), 135)

    def test_linear(self):
        # 23 × 9 = 23 × 10 − 23
        self.assertAlmostEqual(cm.evaluate({"type": "linear", "base": 23, "factor": 10, "add": -23}), 207)

    def test_series_quad(self):
        # 2, 6, 12, 20, 30 → the step grows by 2 → 42
        self.assertAlmostEqual(cm.evaluate({"type": "series_quad", "last": 30, "step": 10, "grow": 2}), 42)

    def test_equals(self):
        self.assertAlmostEqual(cm.evaluate({"type": "equals", "value": 2500}), 2500)

    def test_frac_of(self):
        # 8 of 24 hours = 1/3
        self.assertAlmostEqual(cm.evaluate({"type": "frac_of", "part": 8, "whole": 24}), 0.3333, places=3)

    def test_diff(self):
        # 3/4 - 2/5 = 7/20
        self.assertAlmostEqual(cm.evaluate({"type": "diff", "from": 0.75, "minus": 0.4}), 0.35)

    def test_ratio_share(self):
        # 3:2 squash, 25 glasses -> orange holds 3 of 5 parts
        self.assertAlmostEqual(cm.evaluate({"type": "ratio_share", "total": 25, "part": 3, "whole_parts": 5}), 15)

    def test_age_ratio(self):
        # 5:3 today, 3:2 in six years -> k = 6 -> elder 30
        self.assertAlmostEqual(
            cm.evaluate({"type": "age_ratio", "a": 5, "b": 3, "then_c": 3, "then_d": 2, "years": 6, "who": "elder"}),
            30,
        )

    def test_ratio_scale(self):
        # B:C = 2:5 stretched so B is 4 -> C is 10
        self.assertAlmostEqual(cm.evaluate({"type": "ratio_scale", "pair": [2, 5], "match": 4}), 10)

    def test_ratio_from_diff(self):
        # 700 shared with a 100 gap -> 4:3
        self.assertAlmostEqual(cm.evaluate({"type": "ratio_from_diff", "total": 700, "diff": 100}), 4 / 3, places=4)

    def test_ratio_savings(self):
        # incomes 5:4, spends 3:2, equal savings of 3000 -> A's income 7500
        self.assertAlmostEqual(
            cm.evaluate({"type": "ratio_savings", "income": [5, 4], "spend": [3, 2], "saving": 3000, "who": 0}),
            7500,
        )

    def test_swing(self):
        # 10% loss, 60 more = 10% profit -> CP = 60 / 0.20 = 300
        self.assertAlmostEqual(cm.evaluate({"type": "swing", "gap": 60, "down": 10, "up": 10}), 300)

    def test_weighted_avg(self):
        # 40@50 and 60@70 -> 62
        self.assertAlmostEqual(cm.evaluate({"type": "weighted_avg", "groups": [[40, 50], [60, 70]]}), 62)
        # 8 songs at 3 min + 4 podcasts at 21 min -> 9
        self.assertAlmostEqual(cm.evaluate({"type": "weighted_avg", "groups": [[8, 3], [4, 21]]}), 9)

    def test_alligation(self):
        # rice 40 and 60 blended at 52 -> cheap:dear = 8:12 = 2:3
        self.assertAlmostEqual(cm.evaluate({"type": "alligation", "cheap": 40, "dear": 60, "mean": 52}), 2 / 3, places=4)

    def test_mean_member(self):
        # mean of 9 is 30; a tenth makes it 31 -> the member is 40
        self.assertAlmostEqual(
            cm.evaluate({"type": "mean_member", "count_before": 9, "mean_before": 30, "count_after": 10, "mean_after": 31}),
            40,
        )

    def test_weighted_count(self):
        # 40@50 and n@70 combine to 62 -> n = 60
        self.assertAlmostEqual(
            cm.evaluate({"type": "weighted_count", "known": [40, 50], "other_value": 70, "mean": 62}),
            60,
        )

    def test_mean_shift(self):
        # the mean of 10 falls from 31 to 30 -> the total fell 10
        self.assertAlmostEqual(cm.evaluate({"type": "mean_shift", "count": 10, "from": 31, "to": 30}), -10)

    def test_mean_replace(self):
        # a 45 is replaced; mean of 10 falls 31 -> 30 -> the new number is 35
        self.assertAlmostEqual(cm.evaluate({"type": "mean_replace", "old": 45, "count": 10, "from": 31, "to": 30}), 35)

    def test_dilute(self):
        # 40 L of 60% milk to 40% milk -> add 20 L of water
        self.assertAlmostEqual(cm.evaluate({"type": "dilute", "volume": 40, "from_conc": 60, "to_conc": 40}), 20)
        # 12 L of 50% spirit to 30% -> add 8
        self.assertAlmostEqual(cm.evaluate({"type": "dilute", "volume": 12, "from_conc": 50, "to_conc": 30}), 8)

    def test_replace_conc(self):
        # 30 L at 40% salt, remove 10, refill -> 40 x (1 - 10/30) = 26.67
        self.assertAlmostEqual(cm.evaluate({"type": "replace_conc", "volume": 30, "conc": 40, "remove": 10}), 40 * 2 / 3, places=4)

    def test_work_together(self):
        # 12 and 24 alone -> 8 together
        self.assertAlmostEqual(cm.evaluate({"type": "work_together", "days": [12, 24]}), 8)
        # a leak counts as a negative worker: 6 filling, 12 draining -> 12
        self.assertAlmostEqual(cm.evaluate({"type": "work_together", "days": [6, -12]}), 12)

    def test_work_subtract(self):
        # together 8, A alone 12 -> B alone 24
        self.assertAlmostEqual(cm.evaluate({"type": "work_subtract", "together": 8, "alone": 12}), 24)

    def test_work_eff(self):
        # A is 3x as fast and takes 4 days -> B takes 12
        self.assertAlmostEqual(cm.evaluate({"type": "work_eff", "time": 4, "times_faster": 3}), 12)

    def test_alternate(self):
        # A 12, B 24, alternating from A -> 16 days, walked honestly
        self.assertAlmostEqual(cm.evaluate({"type": "alternate", "a": 12, "b": 24}), 16)

    def test_avg_speed_same(self):
        # same distance up at 30, down at 60 -> 40, never 45
        self.assertAlmostEqual(cm.evaluate({"type": "avg_speed_same", "a": 30, "b": 60}), 40)

    def test_time_inverse(self):
        # speed x 3/4 -> time x 4/3; the extra third is 20 min -> usual 60
        self.assertAlmostEqual(cm.evaluate({"type": "time_inverse", "ratio": 0.75, "extra": 20}), 60)

    def test_ci_amount(self):
        # 1,000 at 10% for 2 years -> 1,210
        self.assertAlmostEqual(cm.evaluate({"type": "ci_amount", "principal": 1000, "rate": 10, "years": 2}), 1210)
        # depreciation is CI with a negative rate: 10,000 losing 10%/yr, 2 years -> 8,100
        self.assertAlmostEqual(cm.evaluate({"type": "ci_amount", "principal": 10000, "rate": -10, "years": 2}), 8100)

    def test_si_interest(self):
        # 2,000 at 12% simple for 3 years -> 720
        self.assertAlmostEqual(cm.evaluate({"type": "si_interest", "principal": 2000, "rate": 12, "years": 3}), 720)

    def test_ci_si_gap_2y(self):
        # the gap on 1,000 at 10% -> 10, the interest on interest
        self.assertAlmostEqual(cm.evaluate({"type": "ci_si_gap_2y", "principal": 1000, "rate": 10}), 10)

    def test_doubling(self):
        # doubles in 4 years -> 8x in 12
        self.assertAlmostEqual(cm.evaluate({"type": "doubling", "years_per_double": 4, "multiple": 8}), 12)

    def test_rate_from_amount(self):
        # 10,000 -> 12,100 in 2 years -> 10% per year
        self.assertAlmostEqual(cm.evaluate({"type": "rate_from_amount", "principal": 10000, "amount": 12100, "years": 2}), 10)

    def test_verdict(self):
        # a declared answer: evaluates to its own value, honestly uncomputed
        self.assertAlmostEqual(cm.evaluate({"type": "verdict", "value": 6.75}), 6.75)

    def test_rel_speed_length(self):
        # CSAT 2025 Q39: passes walkers at 3 and 4 km/h in 8 s and 9 s -> 20 m
        self.assertAlmostEqual(
            cm.evaluate({"type": "rel_speed_length", "walker1": 3, "walker2": 4, "t1": 8, "t2": 9}),
            20,
        )

    def test_rate_combine(self):
        # CSAT 2025 Q45: half-X (+1/40), half-Y (+1/32), Z (-1/40) -> 50% in 16 min
        self.assertAlmostEqual(
            cm.evaluate({"type": "rate_combine", "rates": [0.025, 0.03125, -0.025], "target": 0.5}),
            16,
        )

    def test_work_phases(self):
        # CSAT 2025 Q59: trio at 18/24/16 days, Y solo for 8 2/3 days -> n = 4
        self.assertAlmostEqual(
            cm.evaluate({"type": "work_phases", "trio_days": [18, 24, 16], "solo_days": 24, "solo_worked": 8.6666666667}),
            4,
        )


class TestClose(unittest.TestCase):
    def test_money_tolerance(self):
        self.assertTrue(cm.close(2419.999999, 2420))
        self.assertFalse(cm.close(2419.5, 2420))

    def test_large_numbers(self):
        self.assertTrue(cm.close(52800000.0001, 52800000))


class TestCheckItem(unittest.TestCase):
    def good_item(self):
        return {
            "id": "x",
            "answer": {"value": 590, "display": "₹590"},
            "verify": {"type": "scale_chain", "base": 500, "factors": [1.18]},
        }

    def test_good_item_passes(self):
        self.assertEqual(cm.check_item("examples", self.good_item()), [])

    def test_wrong_answer_fails(self):
        item = self.good_item()
        item["answer"]["value"] = 518
        self.assertTrue(cm.check_item("examples", item))

    def test_missing_verify_fails(self):
        item = self.good_item()
        del item["verify"]
        self.assertTrue(cm.check_item("examples", item))

    def test_duel_needs_one_correct(self):
        item = self.good_item()
        item["format"] = "duel"
        item["options"] = [
            {"label": "a", "value": 1, "correct": True},
            {"label": "b", "value": 2, "correct": True},
        ]
        self.assertTrue(cm.check_item("drill", item))

    def test_duel_correct_option_must_match_answer(self):
        item = self.good_item()
        item["format"] = "duel"
        item["options"] = [
            {"label": "a", "value": 1, "correct": True},
            {"label": "b", "value": 590, "correct": False},
        ]
        errs = cm.check_item("drill", item)
        self.assertTrue(any("correct option" in e for e in errs))

    def test_distractor_wrong_path_is_checked(self):
        item = self.good_item()
        item["distractors"] = [
            {"label": "43.2", "value": 43.2, "misconception": "BASE-ERROR",
             "verify": {"type": "pct_off", "pct": 20, "of": 54}}
        ]
        self.assertEqual(cm.check_item("examples", item), [])

    def test_distractor_wrong_path_mismatch_fails(self):
        item = self.good_item()
        item["distractors"] = [
            {"label": "43.2", "value": 44, "misconception": "BASE-ERROR",
             "verify": {"type": "pct_off", "pct": 20, "of": 54}}
        ]
        errs = cm.check_item("examples", item)
        self.assertTrue(any("wrong path" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
