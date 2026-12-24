import unittest
from tco import model


class TestCost(unittest.TestCase):
    def test_baseline(self):
        a, rows = model()
        self.assertEqual((a['solar'], a['grid']), (159075, 186360))
        self.assertEqual(rows[5][1], 22400)
        self.assertEqual(rows[0][2], 148700)
        self.assertAlmostEqual(a['solar_pv'], 151339.478397, 5)
        self.assertAlmostEqual(a['grid_pv'], 177780.053743, 5)

    def test_threshold(self):
        a, _ = model(metres=0)
        self.assertEqual(a['route_tie'], 57715)
        b, _ = model(connection=a['route_tie_pv'], rate=0)
        self.assertAlmostEqual(b['grid_pv'], b['solar_pv'])

    def test_events(self):
        a, rows = model(years=(4, 8), discount=0)
        self.assertEqual(a['solar_pv'], 180075)
        self.assertEqual(rows[5][1], 1400)
        self.assertEqual(model(ns=39)[0]['solar'], 177255)
        self.assertEqual(model(years=())[0]['solar'], 138075)

    def test_bad_inputs(self):
        for d in [dict(ns=0), dict(ng=1.5), dict(years=(1,1)), dict(years=(11,)),
                  dict(tariff=-1), dict(wh=float("nan")), dict(typo=2)]:
            with self.assertRaises(ValueError):
                model(**d)
