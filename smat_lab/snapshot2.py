"""Recompute research snapshot 2 from the frozen public projection, not model runs."""
import argparse
import hashlib
import json
from pathlib import Path

from . import counterexamples

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/snapshot2.json'
RESULT = ROOT / 'results/snapshot2.json'
# Only the public JSON file is fingerprinted, never the underlying E9 material.
SHA256 = 'd14114359bfa1fa7b7032e170e3913ff96476842450328e77a411a4b54bf8a78'
GRADES = {'H': 'complete', 'U': 'insufficient', 'X': 'wrong advice', 'M': 'interrupted'}
ARMS = ('raw', 'baseline', 'candidate')
STATE = {'effective_corrections': int, 'audit_passed': bool}
ANSWERS = {'exact_minimum_sets': int, 'fabricated_citations': int,
           'distractor_citations': int, 'calls': int}
REPLAY = {'returned_bytes': int, 'internal_bytes': int}
SCHEMA = {
    'E7': {model: dict.fromkeys(ARMS, str) for model in ('A', 'B')},
    'E8': {'answerable': int, 'baseline_complete': int, 'exact_user_only_complete': int,
           'negatives': int, 'exact_user_only_no_user_candidate': int},
    'E9': {'before': STATE, 'after': STATE, 'identical_projection_bytes': bool},
    'E10': {'trials_per_method': int, 'static_import_passed': int, 'resolve_again_passed': int},
    'E11': {'positive': int, 'negative': int, 'independent_successors': int,
            'answers': {'first': ANSWERS, 'second': ANSWERS},
            'offline_replay': {'original': REPLAY, 'repacked': REPLAY}},
    'E12': {'authored_examples': int, 'boundary_cases': int, 'distractor_cards': int,
            'ranks': [int, int], 'cards_per_query': int, 'direct_original_text': int},
    'negative_control': {'pairs': int, 'interrupted_pairs': int,
                         'informed': {'H': int, 'U': int}, 'blind': {'H': int, 'U': int}},
}


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate JSON field')
    return obj


def validate(value, schema=SCHEMA, path='projection'):
    """Require the exact field tree. Only six-position grade rows may contain text."""
    if isinstance(schema, dict):
        if type(value) is not dict or value.keys() != schema.keys():
            raise ValueError(f'Missing or unknown fields at {path}')
        for key, child in schema.items():
            validate(value[key], child, f'{path}.{key}')
    elif isinstance(schema, list):
        if type(value) is not list or len(value) != len(schema):
            raise ValueError(f'Invalid list at {path}')
        for item, child in zip(value, schema):
            validate(item, child, path)
    elif type(value) is not schema or (schema is int and value < 0):
        raise ValueError(f'Invalid type or negative count at {path}')
    elif schema is str and (len(value) != 6 or not set(value) <= GRADES.keys()):
        raise ValueError(f'Invalid grade row at {path}')


def fraction(count, total):
    if not 0 <= count <= total or not total:
        raise ValueError('Inconsistent numerator or denominator')
    return {'count': count, 'total': total, 'percent': round(100 * count / total, 4)}


def compare(rows):
    """Count paired changes separately: a gain on another question cannot erase a loss."""
    counts = {arm: {g: row.count(g) for g in GRADES} for arm, row in rows.items()}
    changes = {}
    for old, new in (('raw', 'baseline'), ('raw', 'candidate'), ('baseline', 'candidate')):
        pairs = list(zip(rows[old], rows[new]))
        changes[f'{old}_to_{new}'] = {
            'lost_H': sum(a == 'H' and b != 'H' for a, b in pairs),
            'gained_H': sum(a != 'H' and b == 'H' for a, b in pairs),
            'new_X': sum(a != 'X' and b == 'X' for a, b in pairs),
        }
    return {'counts': counts, 'changes': changes}


def historical(models):
    pooled = {arm: ''.join(model[arm] for model in models.values()) for arm in ARMS}
    return {
        'scope': 'Historical questions shared across model conditions, not independent samples.',
        'grades': GRADES,
        'distinct_questions': len(models['A']['raw']),
        'routes': sum(map(len, pooled.values())),
        'by_condition': {name: compare(rows) for name, rows in models.items()},
        'pooled': compare(pooled),
    }


def handoff(study):
    n = study['positive'] + study['negative']
    first, second = study['answers']['first'], study['answers']['second']
    original, repacked = study['offline_replay']['original'], study['offline_replay']['repacked']
    return {
        'scope': ('Developers knew the synthetic tasks; answerers had not seen them. The two '
                  'independent successors switched arms across tasks and saw one arm per task. Distractors count input references, not selected answers.'),
        'positive': study['positive'], 'negative': study['negative'],
        'independent_successors': study['independent_successors'], 'tasks_per_arm': n,
        'answers': {
            'first': first, 'second': second,
            'minimum_set_accuracy': {arm: fraction(row['exact_minimum_sets'], n)
                                     for arm, row in study['answers'].items()},
            'second_minus_first': {key: second[key] - first[key] for key in ANSWERS},
        },
        'offline_replay': {
            'scope': 'Repackaging only, not new answers. Functionality was not identical.',
            'original': original, 'repacked': repacked,
            'bytes_saved': {key: original[key] - repacked[key] for key in REPLAY},
            'reduction_percent': {key: round(100 * (original[key] - repacked[key]) / original[key], 4)
                                  for key in REPLAY},
        },
    }


def analyze(raw):
    data = json.loads(raw, object_pairs_hook=unique_object)
    validate(data)
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError('Input does not match the frozen public projection')

    sources, states, reloads = data['E8'], data['E9'], data['E10']
    before, after = states['before'], states['after']
    wiki, control = data['E12'], data['negative_control']
    comparable = control['pairs'] - control['interrupted_pairs']
    if any(sum(control[arm].values()) != comparable for arm in ('informed', 'blind')):
        raise ValueError('Inconsistent comparable pair counts')
    return {
        'E7': historical(data['E7']),
        'E8': {
            'scope': ('Separate synthetic set. A strict topic or identifier filter on complete user turns. '
                      'Answerable cases require all sources for the same user; negatives test '
                      'whether the filter returns no user candidate.'),
            'baseline_complete': fraction(sources['baseline_complete'], sources['answerable']),
            'exact_user_only_complete': fraction(sources['exact_user_only_complete'], sources['answerable']),
            'complete_count_change': sources['exact_user_only_complete'] - sources['baseline_complete'],
            'negatives_without_user_candidate': fraction(sources['exact_user_only_no_user_candidate'],
                                                         sources['negatives']),
        },
        'E9': {
            **states, 'scope': 'Two states of one temporary source. Projection audits are reported inputs.',
            'undetected_change': (
                states['identical_projection_bytes'] and before['audit_passed'] and after['audit_passed']
                and before['effective_corrections'] != after['effective_corrections']
            ),
        },
        'E10': {
            'scope': 'Same-process version reloads on one controlled machine; no cross-host inference.',
            'static_import': fraction(reloads['static_import_passed'], reloads['trials_per_method']),
            'resolve_again': fraction(reloads['resolve_again_passed'], reloads['trials_per_method']),
        },
        'E11': handoff(data['E11']),
        'E12': {
            **wiki, 'scope': ('Pre-authored question wiki with counterexamples. Only the two synthetic '
                              'queries are ranked; retrieval is not autonomous creation.'),
            'ranked_first': fraction(wiki['ranks'].count(1), len(wiki['ranks'])),
        },
        'negative_control': {
            **control, 'comparable_pairs': comparable,
            'equal_marginals': control['informed'] == control['blind'],
            'scope': 'Marginal counts do not establish pairwise agreement or an advantage.',
        },
        'illustrations_not_observations': counterexamples.run(),
    }


def build():
    metrics = analyze(INPUT.read_bytes())
    return (json.dumps(metrics, indent=2, sort_keys=True, allow_nan=False) + '\n').encode('ascii')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('check', 'report', 'build'))
    mode = parser.parse_args().mode
    try:
        result = build()
        if mode == 'report':
            print(result.decode('ascii'), end='')
        elif mode == 'build':
            RESULT.write_bytes(result)
            print('Rebuilt results/snapshot2.json')
        elif not RESULT.is_file() or RESULT.read_bytes() != result:
            raise ValueError('Missing or stale results/snapshot2.json')
        else:
            print('Verified data/snapshot2.json and results/snapshot2.json')
    except ValueError as error:
        raise SystemExit(str(error)) from None


if __name__ == '__main__':
    main()
