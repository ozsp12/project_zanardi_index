import unittest
from mpmath import mp
from distributions import exponential, uniform, lognormal, pareto, gamma, examples


class TestFamilies(unittest.TestCase):
    def setUp(self):
        precision = mp.dps
        self.addCleanup(setattr, mp, 'dps', precision)
        mp.dps = 50

    def test_reflection(self):
        a, b = uniform(), pareto(2, '0.5')
        for key in ('mean','H','G'):
            self.assertTrue(mp.almosteq(a[key], b[key]))
        for key in ('Z1','Z2','Z1_cond','Z2_cond','S1','S2'):
            self.assertTrue(mp.almosteq(a[key], -b[key]))
        self.assertTrue(mp.almosteq(a['Z2_cond'], -mp.mpf(2)/9))

    def test_exponential(self):
        for k, value in exponential(4).items():
            self.assertTrue(mp.almosteq(value, gamma(1,'0.25')[k]))

    def test_sign(self):
        for x in ('0.01','0.1','1','4','10'):
            self.assertLess(gamma(x)['Z1'], 0)
            self.assertGreater(pareto(1+mp.mpf(x))['Z2'], 0)
            self.assertEqual(lognormal(x)['Z1'], 0)

    def test_targets(self):
        for group, _, _, row in examples():
            self.assertTrue(mp.almosteq(row['mean'], 1))
            if group != 'reference':
                self.assertTrue(mp.almosteq(row[group], uniform()[group]))
            p, q = row['p'], row['q']
            self.assertTrue(mp.almosteq(row['Z2'], q/p-(1-p)/(1-q)))

    def test_scale(self):
        for a,b in [(uniform(1,3), uniform(5,15)), (gamma(2), gamma(2,5)),
                    (exponential(5), exponential()), (pareto(3), pareto(3,5)),
                    (lognormal(1), lognormal(1,mp.log(5)))]:
            for key, value in a.items():
                factor = 5 if key in ('mean','S1','S2') else 1
                self.assertTrue(mp.almosteq(value*factor, b[key]))

    def test_domain(self):
        for f,args in [(pareto,(1,)),(uniform,(-1,2)),(uniform,(2,2)),
                       (exponential,(0,)),(gamma,(0,)),(lognormal,(0,))]:
            with self.assertRaises(ValueError):
                f(*args)


if __name__ == '__main__':
    unittest.main()
