import json
import unittest
from chamber import run, ROOT


class Scenarios(unittest.TestCase):
    def setUp(self):
        self.case = json.loads((ROOT/'case.json').read_text())

    def review(self, week='prior', source='register-C'):
        self.case['review'] = dict(root='C', week=week, source=source)

    def check(self, expected=None):
        result = run(self.case)
        self.assertEqual(len(set(result['workers'])),8)
        reports = result['reports']
        verdict = reports['Integrity Guardian']
        self.assertEqual(verdict['actions'],[])
        self.assertEqual(verdict['state'], 'HOLD' if expected is None else 'READY_FOR_REVIEW')
        self.assertEqual(verdict['proposed_lb'],expected)
        return reports

    def test_undated(self):
        r = self.check()
        self.assertEqual(r['Observation']['raw_lb'],1680)
        self.assertEqual(r['Provenance']['C'],['loose-C','photo-C'])
        self.assertEqual([r['Simulation'][k] for k in ('min_lb','max_lb')],[1240,1420])

    def test_prior(self):
        self.review()
        self.check(1240)

    def test_current(self):
        self.review('current')
        self.check(1420)

    def test_stop(self):
        self.review()
        self.case['stop'] = True
        self.check()

    def test_echo(self):
        self.review(source='photo-C')
        self.check()

    def test_changed_weight(self):
        self.review()
        self.case['rows'][3][2] = 181
        self.check()

    def test_unknown_product(self):
        self.review()
        self.case['rows'][1][3] = 'mixed'
        self.check()

    def test_reverse_order(self):
        self.review('current')
        self.case['rows'].reverse()
        self.check(1420)

    def test_invalid_weight(self):
        self.case['rows'][0][2] = -1
        with self.assertRaises(ValueError):
            run(self.case)
