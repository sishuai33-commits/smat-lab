"""Recompute the descriptive estimates from the numeric public projection."""
from decimal import Decimal
from math import isfinite
from .probes import run as demo


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked_tree(obj):
    if isinstance(obj, dict):
        for key, val in obj.items():
            require(key.isascii() and key.replace('_', '').isalnum(), 'bad key')
            checked_tree(val)
    elif isinstance(obj, list):
        for val in obj:
            checked_tree(val)
    else:
        require(type(obj) in (int, bool) or (type(obj) is float and isfinite(obj)),
                'only finite numbers and flags may be observations')


def flags(x, n):
    require(len(x) == n and all(type(v) is bool for v in x), 'malformed gate vector')
    return sum(x)


def overlap(case):
    arms, cells, n = case['arms'], case['miss_cells'], case['n']
    require(set(cells) == {format(i, '03b') for i in range(8)}, 'incomplete contingency table')
    require(all(type(x) is int and x >= 0 for x in cells.values()) and sum(cells.values()) == n, 'bad counts')
    for i, name in enumerate(('solo', 'static', 'adaptive')):
        wrong = sum(v for k, v in cells.items() if k[i] == '1')
        require(n - wrong == arms[name]['correct'], 'miss count disagrees with marginal')
    out = {'common_misses': cells['111'], 'oracle_correct': n - cells['111'],
           'adaptive_fixes_vs_solo': cells['100'] + cells['110'],
           'adaptive_losses_vs_solo': cells['001'] + cells['011']}
    for unit in ('net_tokens', 'full_tokens', 'usd'):
        vals = [a[unit] for a in arms.values()]
        require(min(vals) > 0, 'missing budget')
        out['spread_' + unit] = round(max(vals) / min(vals), 5)
    return out


def paired(pair):
    a, b = pair['solo'], pair['team']
    out = {}
    for name, row in pair.items():
        require(0 < row['work_s'] <= row['wall_s'], 'inconsistent clocks')
        u = row['usage']
        prices = dict(input=8, output=40, cache_read=0.4, cache_write=10)
        require(sum(u[k] for k in prices) == u['total_tokens'], 'usage mismatch')
        cost = sum(Decimal(str(p)) * u[k] for k, p in prices.items()) / 1_000_000
        require(cost == Decimal(str(row['usd'])), 'catalog rate mismatch')
        q = row['quality']
        require(len(q) == 76 and all(type(v) is int and 0 <= v <= 5 for v in q), 'invalid ranks')
        blind = flags(row['blind'], 3)
        require(row['blind_pass'] == (blind == 3), 'holdout mismatch')
        out[name] = {'blind_passed': blind, 'bge_passed': flags(row['gates'], 13),
                     'doc_hits': sum(bool(v) for v in q[20:36]),
                     'negative_passes': sum(bool(v) for v in q[71:75]),
                     'dev_wall_minutes': round(row['wall_s'] / 60, 3)}
    checks = list(zip(a['quality'], b['quality']))
    out.update(speedup=round(a['wall_s'] / b['wall_s'], 6),
               seconds_saved=round(a['wall_s'] - b['wall_s'], 3),
               time_saved_pct=round(100 * (1 - b['wall_s'] / a['wall_s']), 4),
               cost_change_pct=round(100 * (b['usd'] / a['usd'] - 1), 4),
               rank_or_flag_agreement=sum(x == y for x, y in checks),
               joint_failures=sum(x == y == 0 for x, y in checks))
    return out


def attempts(case):
    rows, groups = case['attempts'], case['usage']
    require(rows and len({r['attempt'] for r in rows}) == len(rows), 'duplicate or empty attempts')
    require(all(type(r['timeout']) is bool and r['usd_4dp'] >= 0 for r in rows), 'invalid attempt')
    out = {}
    for group, timed_out in [('completed', False), ('timeouts', True)]:
        items = [r for r in rows if r['timeout'] == timed_out]
        totals = groups[group]
        require(totals['tokens'] >= 0 and totals['tools'] >= 0 and totals['usd'] >= 0, 'bad totals')
        # The public projection withholds exact per-worker usage tuples.
        rounded = sum(Decimal(str(r['usd_4dp'])) for r in items)
        require(abs(rounded - Decimal(str(totals['usd']))) <= Decimal('0.00005') * len(items),
                'rounded attempt amounts inconsistent with group total')
        out[group] = dict(n=len(items), **totals)
    out['all'] = {k: sum(out[g][k] for g in ('completed', 'timeouts'))
                  for k in ('n', 'tokens', 'tools')}
    bill = float(sum(Decimal(str(groups[g]['usd'])) for g in ('completed', 'timeouts')))
    out['all']['usd'] = bill
    out['timeout_cost_pct'] = round(100 * out['timeouts']['usd'] / bill, 4) if bill else None
    return out


def analyze(obs):
    checked_tree(obs)
    require(obs['schema'] == 1 and len(obs['E6']['attempts']) == 10, 'unexpected snapshot')
    require({r['attempt'] for r in obs['E6']['attempts']} == set(range(1, 11)), 'missing attempt ID')
    e2, e3, e4, post = (obs[k] for k in ('E2', 'E3', 'E4', 'E5_post'))
    for item in e4.values():
        require(item['revised'] - item['original'] == item['revised_subtest'] - item['original_subtest'],
                'regrade not explained by the revised subtest')
    return {
        'E1': overlap(obs['E1']),
        'E2': {'team_minus_start_points': round(e2['team']['score'] - e2['start']['score'], 2)},
        'E3': {'seconds_from_first_best_to_stop': round(e3['stopped_s'] - e3['first_best_s'], 3)},
        'E4': {'team_over_solo_cost': round(e4['team']['usd'] / e4['solo']['usd'], 5)},
        'E5': paired(obs['E5']),
        'E5_post': {k: flags(post[k], 13) for k in ('intermediate', 'final')},
        'E6': attempts(obs['E6']),
        'synthetic': demo(),
    }
