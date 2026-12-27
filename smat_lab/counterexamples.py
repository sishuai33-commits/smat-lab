"""New toy examples, not study records. Run with python3 -B -m smat_lab.counterexamples."""
import json
from types import SimpleNamespace


def incomplete_sources():
    """An exact speaker filter can be precise but drop a required source."""
    sources = [('user', 'color'), ('catalog', 'size'), ('catalog', 'price')]
    required = {'color', 'size'}
    selected = {field for speaker, field in sources if speaker == 'user'}
    return {
        'all_sources_complete': required <= {field for _, field in sources},
        'user_only_missing': sorted(required - selected),
        'unrelated_user_fields': len(selected - required),
    }


def invisible_change():
    """A station display omits the switch that activates a platform override."""
    board = {'default': 4, 'override': 7, 'enabled': True}

    def observe():
        display = ('%d/%d' % (board['default'], board['override'])).encode('ascii')
        platform = board['override'] if board['enabled'] else board['default']
        return display, platform

    before, first = observe()
    board['enabled'] = False
    after, second = observe()
    return {'same_display': before == after, 'platforms': [first, second]}


def stale_binding():
    """Replacing a function does not update a reference captured earlier."""
    tariff = SimpleNamespace(price=lambda units: 2 * units)
    captured = tariff.price
    tariff.price = lambda units: 3 * units
    return {'captured_price': captured(5), 'current_price': tariff.price(5)}


def fewer_calls():
    """Batching can reduce requests while returning more irrelevant items."""
    wanted = {'red', 'blue'}
    separate = [{'red'}, {'blue'}]
    batch = [{'red', 'blue', 'green', 'yellow'}]

    def measure(replies):
        items = set().union(*replies)
        return {'calls': len(replies), 'complete': wanted <= items,
                'extra_items': len(items - wanted)}

    return {'separate': measure(separate), 'batch': measure(batch)}


def run():
    return {probe.__name__: probe() for probe in
            (incomplete_sources, invisible_change, stale_binding, fewer_calls)}


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
