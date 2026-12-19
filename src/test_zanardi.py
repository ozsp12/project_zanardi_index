"""Regression and algebraic checks for the published example. Run with Python."""
from fractions import Fraction as F
import unittest

from reproduce import (COEFFICIENTS, FUNDAMENTALS, decimal, interpolation,
                       read, staged_indices)
from zanardi import fit, from_groups, grouped_curve, indices, number, tangent


class TestZanardi(unittest.TestCase):
    def setUp(self):
        self.rows = read("table1_printed")[:-1]
        self.groups = [(int(r["f"]), int(r["S"])) for r in self.rows]

    def test_totals(self):
        mean, rows = grouped_curve(self.groups)
        self.assertEqual(mean, F(959416177, 1137533))
        self.assertEqual(rows[2]["q"], F(515624275, 959416177))
        self.assertEqual(rows[-1]["p"], rows[-1]["q"])
        for source, row in zip(self.rows, rows):
            for key in ("cum_f", "cum_S"):
                self.assertEqual(int(source[key]), row[key])

    def test_exact_interpolation(self):
        mean, rows = grouped_curve(self.groups)
        points = [(r["p"], r["q"]) for r in rows[:3]]
        c0, c1, c2 = fit(points)
        for x, y in points:
            self.assertEqual(c0+c1*x+c2*x*x, y)
        self.assertEqual(c1+2*c2*tangent(c0, c1, c2)[0], 1)
        cramer = interpolation(points, mean)
        self.assertEqual((c0, c1, c2), tuple(cramer[k] for k in COEFFICIENTS))

    def test_national(self):
        r = from_groups(self.groups, start=0)
        self.assertEqual([decimal(r[k], 4) for k in FUNDAMENTALS],
                         ["0.1228", "0.1661", "0.0813", "0.1100"])

    def test_intermediate_precision(self):
        points = [(number(r["p"]), number(r["q"])) for r in self.rows[:3]]
        mean, _ = grouped_curve(self.groups)
        v = interpolation(points, mean, staged=True)
        for row in read("interpolation_printed"):
            self.assertEqual(v[row["quantity"]], number(row["printed"]))
        out = staged_indices(v["A"], v["p_a"], v["q_a"])
        targets = {r["quantity"]: r["National"] for r in read("table2_printed")}
        self.assertEqual([decimal(out[k], 4) for k in FUNDAMENTALS],
                         [targets[k] for k in FUNDAMENTALS])

    def test_known_parabola(self):
        result = from_groups([(1, 1), (1, 3), (1, 5), (1, 7)], start=0)
        self.assertEqual(result["p_a"], F(1, 2))
        self.assertEqual(result["q_a"], F(1, 4))
        self.assertEqual(result["S1_rel"], -F(1, 4))
        self.assertEqual(result["S2_rel"], -F(1, 6))

    def test_center(self):
        r = indices(100, "0.7", "0.3")
        for key in ("S1", "S2", *FUNDAMENTALS):
            self.assertEqual(r[key], 0)

    def test_identities(self):
        for i in range(2, 20):
            for j in range(1, i):
                p, q, m = F(i, 20), F(j, 20), F(71, 9)
                r = indices(m, p, q)
                self.assertEqual(r["S1"], 2*m*(2*p-1)-r["S_A"])
                self.assertEqual(r["S2"], r["A_s"]-m*m/r["A_d"])
                self.assertEqual(r["S2_rel"], (p-q)*r["S1_rel"]/(p*(1-q)))
                for key in ("S1", "S2"):
                    self.assertEqual(r[key+"_cond_rel"], r[key]/r[key+"_cond_max"])
                    self.assertLessEqual(abs(r[key+"_cond_rel"]), 1)

    def test_income_unit(self):
        base = from_groups(self.groups, start=0)
        scaled = from_groups([(f, s*1000) for f, s in self.groups], start=0)
        for name in FUNDAMENTALS:
            self.assertEqual(base[name], scaled[name])
        for name in ("A", "A_s", "A_d", "S_A", "S1", "S2"):
            self.assertEqual(base[name]*1000, scaled[name])

    def test_invalid_inputs(self):
        for args in [(0, .7, .3), (1, 0, 0), (1, 1, .2), (1, .3, .4), (1, .5, .5)]:
            with self.assertRaises(ValueError):
                indices(*args)
        for classes in ([], [(0, 1)], [(1, 0)], [(2, -1)], [(1, 7), (1, 3)]):
            with self.assertRaises(ValueError):
                grouped_curve(classes)
        with self.assertRaises(ValueError):
            from_groups(self.groups, start=4)
        with self.assertRaises(ValueError):
            tangent(0, 1, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
