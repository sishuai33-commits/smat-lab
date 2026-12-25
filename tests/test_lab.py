import json
import unittest
import xml.etree.ElementTree as ET
from smat_lab.__main__ import ROOT, build
from smat_lab.analysis import analyze, attempts
from smat_lab.core import EvidenceBoard, Plateau, frontier, backlog
from smat_lab.probes import spaced_sources


class Snapshot(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((ROOT / 'data/observations.json').read_text(encoding='utf-8'))

    def test_miss_intersection(self):
        r = analyze(self.d)['E1']
        self.assertEqual((r['common_misses'], r['oracle_correct']), (7, 53))
        self.assertEqual((r['adaptive_fixes_vs_solo'], r['adaptive_losses_vs_solo']), (1, 3))

    def test_invalid_marginal(self):
        self.d['E1']['arms']['static']['correct'] += 1
        with self.assertRaises(ValueError):
            analyze(self.d)

    def test_different_clocks(self):
        r = analyze(self.d)
        self.assertAlmostEqual(r['E5']['speedup'], 1737.271 / 929.174, places=6)
        self.assertEqual(r['E5']['seconds_saved'], 808.097)
        self.assertEqual(r['E3']['seconds_from_first_best_to_stop'], 1720.626)

    def test_terminal_not_development(self):
        r = analyze(self.d)
        self.assertEqual(r['E5']['rank_or_flag_agreement'], 76)
        self.assertEqual(r['E5']['joint_failures'], 14)
        self.assertEqual(r['E5']['team']['doc_hits'], 4)
        self.assertEqual(r['E5']['team']['blind_passed'], 2)
        self.assertEqual(r['E5']['solo']['bge_passed'], 8)
        self.assertEqual(r['E5_post'], {'intermediate': 11, 'final': 13})

    def test_regrade_not_improvement(self):
        self.d['E4']['team']['revised'] -= 1
        with self.assertRaises(ValueError):
            analyze(self.d)

    def test_failed_attempt_inclusion(self):
        r = attempts(self.d['E6'])
        self.assertEqual((r['completed']['n'], r['timeouts']['n']), (7, 3))
        self.assertEqual(r['all'], dict(n=10, tokens=3885390, tools=243, usd=8.968365))
        self.assertEqual(r['timeouts']['usd'], 4.916049)
        self.assertEqual(r['timeout_cost_pct'], 54.8154)

    def test_dropped_retry(self):
        self.d['E6']['attempts'].pop(4)
        with self.assertRaises(ValueError):
            analyze(self.d)

    def test_duplicate_attempt(self):
        self.d['E6']['attempts'] *= 2
        with self.assertRaises(ValueError):
            attempts(self.d['E6'])

    def test_hidden_cost_drift(self):
        self.d['E6']['attempts'][4]['usd_4dp'] = 0
        with self.assertRaises(ValueError):
            attempts(self.d['E6'])

    def test_no_free_text(self):
        self.d['E1']['extra'] = 'not an observation'
        with self.assertRaises(ValueError):
            analyze(self.d)

    def test_cost_reconciliation(self):
        self.d['E5']['solo']['usd'] -= 0.01
        with self.assertRaises(ValueError):
            analyze(self.d)

    def test_snapshot(self):
        for name, s in build().items():
            self.assertEqual((ROOT / 'results' / name).read_bytes(), s.encode())
            if name.endswith('.svg'):
                doc = ET.fromstring(s)
                self.assertEqual(doc.attrib['role'], 'img')
                self.assertTrue(all('href' not in k for e in doc.iter() for k in e.attrib))


class Mechanisms(unittest.TestCase):
    def test_independent_axes(self):
        self.assertEqual(frontier({'a': {'x': 1, 'y': 2}, 'b': {'x': 2, 'y': 1},
                                   'c': {'x': 1, 'y': 1}}), {'a', 'b'})
        self.assertEqual(frontier({'a': {'x': 1}, 'b': {'x': 1}}), {'a', 'b'})

    def test_objective_guard(self):
        for v in (True, None, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                frontier({'a': {'x': v}})
        with self.assertRaises(ValueError):
            frontier({'a': {'x': 1}, 'b': {'y': 1}})

    def test_alerts_are_local(self):
        p = Plateau()
        self.assertFalse(p.observe('a', 1))
        self.assertFalse(p.observe('b', 1))
        self.assertFalse(p.observe('a', 1, cached=True))
        self.assertFalse(p.observe('a', 1, valid=False))
        self.assertFalse(p.observe('a', 1.1))
        self.assertTrue(p.observe('a', 1.2))
        self.assertFalse(p.observe('a', 1.25))
        self.assertFalse(p.observe('a', 1.25, passed=True))
        self.assertNotIn('a', p.states)
        self.assertIn('b', p.states)

    def test_superseded_claim(self):
        b = EvidenceBoard()
        b.propose('x')
        b.draft('early', ['x'])
        self.assertFalse(b.releasable('early'))
        b.decide('x', 'supported', 'p', expected=0)
        b.draft('first', ['x'])
        self.assertTrue(b.releasable('first'))
        with self.assertRaises(ValueError):
            b.decide('x', 'supported', 'old', expected=0)
        b.decide('x', 'refuted', 'q', expected=1)
        self.assertFalse(b.releasable('first'))

    def test_interleaved_ids(self):
        self.assertEqual(backlog([(1, 'a'), (2, 'b'), (3, 'a'), (4, 'b')], {'a': 1, 'b': 2}),
                         dict(gap_estimate=4, row_count=2))
        with self.assertRaises(ValueError):
            backlog([(1, 'a'), (1, 'b')], {})

    def test_evidence_set_not_just_count(self):
        times = [0, 3599, 3600]
        self.assertEqual(spaced_sources(times, 3600), [0, 3600])
        self.assertNotEqual(spaced_sources(times, 3600), times)
