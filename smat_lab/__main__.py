"""Rebuild only from the fixed public projection. No model credentials required."""
import argparse
import hashlib
import json
from pathlib import Path
from .analysis import analyze
from .figure import render, html
from .probes import run

ROOT = Path(__file__).resolve().parents[1]
SHA256 = "9f243f93b755286dba4de1870a87d0a1dbc381a92bedca500838792ae8746cf6"


def dumps(value):
    return json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n"


def build():
    raw = (ROOT / 'data/observations.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("observations do not match this version's frozen projection")
    obs = json.loads(raw)
    metrics = analyze(obs)
    svg = render(obs, metrics)
    return {'metrics.json': dumps(metrics), 'evidence.svg': svg, 'evidence.html': html(svg)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('demo', 'report', 'check', 'build'), nargs='?', default='check')
    mode = p.parse_args().mode
    if mode == 'demo':
        print(dumps(run()), end='')
        return
    files = build()
    if mode == 'report':
        print(files['metrics.json'], end='')
        return
    for name, text in files.items():
        path = ROOT / 'results' / name
        if mode == 'build':
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
        elif not path.is_file() or path.read_bytes() != text.encode():
            raise SystemExit(f"Missing or stale result: {name}")
    print(('Rebuilt' if mode == 'build' else 'Verified'), *files)


if __name__ == '__main__':
    main()
