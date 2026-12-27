"""Regression checks for snapshot 2. No study files are mutated."""
import json
import unittest
from unittest.mock import patch

from smat_lab import counterexamples, snapshot2


class FrozenProjection(unittest.TestCase):
    def setUp(self):
        self.raw = snapshot2.INPUT.read_bytes()
        self.data = json.loads(self.raw)

    def test_wrong_count_with_valid_type(self):
        changed = self.raw.replace(b'"calls": 99', b'"calls": 98')
        with self.assertRaisesRegex(ValueError, 'frozen public projection'):
            snapshot2.analyze(changed)

    def test_reordered_grades_with_identical_marginals(self):
        with self.assertRaisesRegex(ValueError, 'frozen public projection'):
            snapshot2.analyze(self.raw.replace(b'UHUUUX', b'HUUUUX'))

    def test_unknown_fields_even_in_nested_objects(self):
        for target in (self.data, self.data['E11']['offline_replay']['original']):
            target['extra'] = 0
            with self.assertRaisesRegex(ValueError, 'unknown fields'):
                snapshot2.analyze(json.dumps(self.data).encode())
            del target['extra']

    def test_missing_and_duplicate_fields(self):
        del self.data['negative_control']['blind']['U']
        with self.assertRaisesRegex(ValueError, 'Missing'):
            snapshot2.validate(self.data)
        repeated = self.raw.replace(b'"A":', b'"A": {}, "A":')
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            snapshot2.analyze(repeated)

    def test_counts_are_not_booleans_or_floats(self):
        for wrong in (True, 1.0, -1, '1', None):
            self.data['E9']['before']['effective_corrections'] = wrong
            with self.assertRaises(ValueError):
                snapshot2.validate(self.data)

    def test_closed_grade_alphabet_and_length(self):
        for wrong in ('HHUHUUU', 'HHUHU', 'HHUHUZ', ['H'] * 6):
            self.data['E7']['B']['candidate'] = wrong
            with self.assertRaises(ValueError):
                snapshot2.validate(self.data)

    def test_rank_list_is_closed(self):
        for wrong in ([1, 1, 1], [True, 1], [1, {'extra': 1}]):
            self.data['E12']['ranks'] = wrong
            with self.assertRaises(ValueError):
                snapshot2.validate(self.data)

    def test_result_bytes(self):
        self.assertEqual(snapshot2.build(), snapshot2.RESULT.read_bytes())

    def test_check_rejects_stale_output_without_writing(self):
        with patch.object(snapshot2, 'RESULT') as result, patch('sys.argv', ['snapshot2', 'check']):
            result.is_file.return_value = True
            result.read_bytes.return_value = snapshot2.build() + b'\n'
            with self.assertRaisesRegex(SystemExit, 'stale'):
                snapshot2.main()
            result.write_bytes.assert_not_called()


class Comparisons(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.metrics = snapshot2.analyze(snapshot2.INPUT.read_bytes())

    def test_shared_questions_and_non_offsetting_losses(self):
        result = self.metrics['E7']
        self.assertEqual((result['distinct_questions'], result['routes']), (6, 36))
        counts = result['pooled']['counts']
        self.assertEqual([counts[arm]['H'] for arm in snapshot2.ARMS], [6, 3, 2])
        self.assertEqual(counts['candidate'], dict(H=2, U=9, X=1, M=0))
        self.assertEqual(result['by_condition']['B']['changes']['baseline_to_candidate'],
                         dict(lost_H=1, gained_H=1, new_X=1))
        self.assertEqual(result['pooled']['changes']['raw_to_candidate'],
                         dict(lost_H=4, gained_H=0, new_X=1))
        self.assertEqual(result['pooled']['changes']['baseline_to_candidate'],
                         dict(lost_H=2, gained_H=1, new_X=1))

    def test_condition_a_preserves_item_order_not_just_totals(self):
        data = json.loads(snapshot2.INPUT.read_bytes())
        self.assertEqual(data['E7']['A']['candidate'], 'UUUHUU')

    def test_source_denominators(self):
        result = self.metrics['E8']
        self.assertEqual(result['baseline_complete'], dict(count=6, total=6, percent=100))
        self.assertEqual(result['exact_user_only_complete'], dict(count=1, total=6, percent=16.6667))
        self.assertEqual(result['negatives_without_user_candidate'], dict(count=2, total=2, percent=100))

    def test_audit_and_reload_are_separate(self):
        self.assertTrue(self.metrics['E9']['undetected_change'])
        result = self.metrics['E10']
        self.assertEqual(result['static_import'], dict(count=0, total=3, percent=0))
        self.assertEqual(result['resolve_again'], dict(count=3, total=3, percent=100))

    def test_answers_and_replay_have_different_endpoints(self):
        result = self.metrics['E11']
        answers = result['answers']
        for arm in ('first', 'second'):
            self.assertEqual(answers['minimum_set_accuracy'][arm], dict(count=20, total=20, percent=100))
            self.assertEqual(answers[arm]['fabricated_citations'], 0)
        self.assertEqual(answers['second_minus_first']['distractor_citations'], 20)
        self.assertEqual(answers['second_minus_first']['calls'], -19)
        replay = result['offline_replay']
        self.assertEqual(replay['bytes_saved'], dict(returned_bytes=2565, internal_bytes=50461))
        self.assertEqual(replay['reduction_percent'], dict(returned_bytes=9.0556, internal_bytes=50.188))

    def test_boundary_and_interruption_are_not_scored(self):
        wiki = self.metrics['E12']
        self.assertEqual(wiki['ranked_first'], dict(count=2, total=2, percent=100))
        self.assertEqual((wiki['cards_per_query'], wiki['boundary_cases']), (5, 1))
        control = self.metrics['negative_control']
        self.assertEqual((control['pairs'], control['interrupted_pairs'], control['comparable_pairs']), (3, 1, 2))
        self.assertEqual(control['informed'], dict(H=1, U=1))
        self.assertTrue(control['equal_marginals'])


class SyntheticExamples(unittest.TestCase):
    def test_precise_but_incomplete(self):
        result = counterexamples.incomplete_sources()
        self.assertTrue(result['all_sources_complete'])
        self.assertEqual(result['unrelated_user_fields'], 0)
        self.assertEqual(result['user_only_missing'], ['size'])

    def test_same_display_different_platform(self):
        result = counterexamples.invisible_change()
        self.assertTrue(result['same_display'])
        self.assertNotEqual(*result['platforms'])

    def test_captured_reference_stays_old(self):
        self.assertEqual(counterexamples.stale_binding(), dict(captured_price=10, current_price=15))

    def test_request_count_is_not_selectivity(self):
        result = counterexamples.fewer_calls()
        batch, separate = result['batch'], result['separate']
        self.assertTrue(batch['complete'] and separate['complete'])
        self.assertLess(batch['calls'], separate['calls'])
        self.assertGreater(batch['extra_items'], separate['extra_items'])
