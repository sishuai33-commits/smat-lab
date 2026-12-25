"""A static, network-free export for the paper and browser."""
from html import escape


def render(obs, result):
    ink, teal, orange, paper = '#162B40', '#126C69', '#AB461C', '#FAF9F5'
    muted, rule = '#485E70', '#D4D9D8'
    pair, bill = result['E5'], result['E6']
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 548" width="1000" height="548" role="img" aria-labelledby="evidence-title evidence-desc">',
           '<title id="evidence-title">Speed to the development gate versus terminal checks</title>',
           f'<desc id="evidence-desc">One paired case: solo development wall time including cleanup was {pair["speedup"]:.2f} times the team time. Neither passed the full evaluation. In a separate exploration, timeouts account for {bill["timeout_cost_pct"]:.1f} percent of estimated cost.</desc>',
           f'<rect width="1000" height="548" fill="{paper}"/>']

    def label(x, y, text, size=17, color=ink, weight=400, align='start'):
        svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{escape(text)}</text>')

    def bar(x, y, width, color):
        svg.append(f'<rect x="{x}" y="{y}" width="{width:.2f}" height="24" fill="{color}"/>')

    def line(y):
        svg.append(f'<path d="M40 {y}H960" stroke="{rule}"/>')

    label(40, 37, 'SMAT LAB · CASE E5', 15, teal, 700, 'start')
    label(960, 37, '01 · DEVELOPMENT RUN', 15, teal, 700, 'end')
    label(40, 84, 'Shorter development run, same final barrier', 35, ink, 700)
    label(40, 116, 'One run per arm. Both scored 100 on the development rubric. Neither passed all terminal checks.', 18, muted)
    line(139)
    label(40, 171, 'ARM', 14, muted, 700)
    label(135, 171, 'RUN + CLEANUP (MINUTES)', 14, muted, 700)
    for x, title in [(675, 'EST. USD'), (810, 'BLIND'), (960, 'BGE')]:
        label(x, 171, title, 14, muted, 700, 'end')
    for y, key, color in [(212, 'solo', ink), (265, 'team', teal)]:
        row, agg = obs['E5'][key], pair[key]
        minutes = row['wall_s'] / 60
        width = minutes * 11.8
        label(40, y, key.title(), 19, color, 700)
        bar(135, y - 19, width, color)
        label(round(147 + width), y, f'{minutes:.2f}', 19, color, 700)
        for x, val in [(675, f'{row["usd"]:.2f}'), (810, f'{agg["blind_passed"]} / 3'), (960, f'{agg["bge_passed"]} / 13')]:
            label(x, y, val, 19, color, 700, 'end')
    label(40, 306, f'{pair["seconds_saved"]/60:.2f} fewer min · {pair["cost_change_pct"]:+.2f}% est. cost · {pair["joint_failures"]}/76 identical misses (same as starter baseline)', 16, muted)
    line(330)
    label(40, 365, 'SEPARATE CASE E6 · ATTEMPT COST', 15, teal, 700, 'start')
    label(960, 365, '02 · DIAGNOSTIC EXERCISE', 15, teal, 700, 'end')
    label(40, 403, 'Timeouts consumed more than half the recorded spend', 25, ink, 700)
    pivot = 920 * bill['completed']['usd'] / bill['all']['usd']
    bar(40, 423, pivot, teal)
    bar(round(40 + pivot, 2), 423, 920 - pivot, orange)
    completed_pct = 100 - bill['timeout_cost_pct']
    label(40, 476, f'{bill["completed"]["n"]} completed · USD {bill["completed"]["usd"]:.4f} ({completed_pct:.1f}%)', 18, teal, 700, 'start')
    label(960, 476, f'{bill["timeouts"]["n"]} timeouts · USD {bill["timeouts"]["usd"]:.4f} ({bill["timeout_cost_pct"]:.1f}%)', 18, orange, 700, 'end')
    label(40, 519, 'Catalog estimates, not invoices. Different tasks; gate counts are not independent samples.', 16, muted)
    svg.append('</svg>')
    return '\n'.join(svg) + '\n'


def html(svg):
    return ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>SMAT Lab | Two case studies</title>'
            '<style>body{margin:0;background:#FAF9F5}main{max-width:1000px;margin:2rem auto;overflow-x:auto}'
            'svg{display:block;min-width:1000px}</style><main>' + svg + '</main></html>\n')
