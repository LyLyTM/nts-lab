import unittest
from fractions import Fraction

from nts_lab import (
    CUBE_MEAN, DATASETS, FLOW_AC, INFER_GOAL, NTS_MEAN, PLAN_RETURN,
    constructed_baseline_mean, cube_failure_cut_floor, cube_gap_floor,
    cube_ratio_floor, datasets_not_won, failure_cut, max_zero_units,
    min_cube_datasets_above_cap, non_cube_mean, rounding_total_range,
    smallest_denominator, wilson, win_share,
)


class TestNtsLab(unittest.TestCase):
    def test_win_share(self):
        self.assertEqual(win_share(), Fraction(24, 47))
        self.assertAlmostEqual(float(win_share()) * 100, 51.06, places=2)

    def test_not_won(self):
        self.assertEqual(datasets_not_won(), 23)

    def test_non_cube_mean(self):
        self.assertAlmostEqual(float(non_cube_mean()), 73.2884, places=4)
        self.assertGreater(non_cube_mean(), NTS_MEAN)
        self.assertGreater(non_cube_mean(), CUBE_MEAN)

    def test_cube_gap_and_ratio(self):
        self.assertEqual(cube_gap_floor(), Fraction(529, 10))
        self.assertAlmostEqual(float(cube_ratio_floor()), 4.1118, places=4)

    def test_cube_failure_cut(self):
        self.assertAlmostEqual(float(cube_failure_cut_floor()), 63.73, places=2)

    def test_min_cube_above_cap(self):
        self.assertEqual(min_cube_datasets_above_cap(), 3)
        # 2 dataset vượt trần không đủ tổng đã in
        self.assertLess(2 * 100 + 2 * 17, 4 * CUBE_MEAN)

    def test_scalar_gaps(self):
        self.assertEqual(PLAN_RETURN - FLOW_AC, Fraction(202, 10))
        self.assertEqual(INFER_GOAL - FLOW_AC, Fraction(217, 10))
        self.assertEqual(INFER_GOAL - PLAN_RETURN, Fraction(15, 10))

    def test_scalar_failure_cuts(self):
        self.assertAlmostEqual(
            float(failure_cut(PLAN_RETURN, FLOW_AC)), 50.88, places=2)
        self.assertAlmostEqual(
            float(failure_cut(INFER_GOAL, FLOW_AC)), 54.66, places=2)
        self.assertAlmostEqual(
            float(failure_cut(INFER_GOAL, PLAN_RETURN)), 7.69, places=2)

    def test_max_zero_units(self):
        self.assertEqual(max_zero_units(NTS_MEAN, DATASETS), 12)
        self.assertEqual(max_zero_units(CUBE_MEAN, 4), 1)
        self.assertEqual(max_zero_units(PLAN_RETURN, 50), 9)
        self.assertEqual(max_zero_units(INFER_GOAL, 50), 9)
        self.assertEqual(max_zero_units(FLOW_AC, 50), 19)

    def test_smallest_denominators(self):
        self.assertEqual(smallest_denominator(NTS_MEAN), (27, 37))
        self.assertEqual(smallest_denominator(CUBE_MEAN), (51, 73))
        self.assertEqual(smallest_denominator(PLAN_RETURN), (33, 41))
        self.assertEqual(smallest_denominator(INFER_GOAL), (41, 50))
        self.assertEqual(smallest_denominator(FLOW_AC), (35, 58))

    def test_wilson_win_share(self):
        lo, hi = wilson(24, 47)
        self.assertAlmostEqual(lo, 37.24, places=2)
        self.assertAlmostEqual(hi, 64.72, places=2)

    def test_constructed_baseline_can_win_mean(self):
        nts_loss, baseline = constructed_baseline_mean()
        self.assertAlmostEqual(float(nts_loss), 72.6696, places=4)
        self.assertAlmostEqual(float(baseline), 81.4468, places=4)
        self.assertGreater(baseline, NTS_MEAN)

    def test_constructed_scenario_respects_printed_numbers(self):
        nts_loss, _ = constructed_baseline_mean()
        total = 4 * CUBE_MEAN + 20 * 74 + 23 * nts_loss
        self.assertEqual(total, DATASETS * NTS_MEAN)

    def test_rounding_ranges(self):
        lo, hi = rounding_total_range(NTS_MEAN, DATASETS)
        self.assertAlmostEqual(float(lo), 3428.65, places=2)
        self.assertAlmostEqual(float(hi), 3433.35, places=2)
        lo, hi = rounding_total_range(CUBE_MEAN, 4)
        self.assertAlmostEqual(float(lo), 279.4, places=2)
        self.assertAlmostEqual(float(hi), 279.8, places=2)


if __name__ == "__main__":
    unittest.main()
