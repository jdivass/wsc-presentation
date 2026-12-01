#!/usr/bin/env python3
"""Build and validate the static deck using only the Python standard library."""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = (ROOT / 'index.html', ROOT / 'presentation_blind_round_EN.html')


def read_json(name):
    return json.loads((ROOT / 'content' / name).read_text())


def seconds(value):
    minutes, remainder = map(int, value.split(':'))
    return minutes * 60 + remainder


def validate_storyline(deck, paragraphs):
    """Keep each speaker's paragraphs in one uninterrupted block before Q&A."""
    owners = {}
    speaker = None
    for index, paragraph in enumerate(paragraphs):
        heading = re.match(r'^\d\. ([^:]+):', paragraph)
        if heading:
            speaker = heading.group(1)
        elif speaker:
            owners[index] = speaker
    main_slides = [slide for slide in deck['slides'] if not slide['appendix']]
    assert deck['slides'][:len(main_slides)] == main_slides, 'Backup slides interrupt the script'
    blocks = []
    for slide in main_slides:
        assert slide['script'], f'{slide["id"]} has no spoken text'
        assert all(owners.get(i) == slide['speaker'] for i in slide['script']), (
            f'{slide["id"]} assigns script paragraphs to the wrong speaker'
        )
        if not blocks or blocks[-1] != slide['speaker']:
            blocks.append(slide['speaker'])
    assert blocks == list(deck['speakers']), 'Each speaker must take the floor once, in script order'
    elapsed = 0
    for speaker, duration in deck['speakers'].items():
        assert seconds(deck['speaker_starts'][speaker]) == elapsed, 'Speaker start time mismatch'
        elapsed += seconds(duration)
    assert elapsed == seconds(deck['script_duration']), 'Speaking slots do not match the total duration'


def loss(value):
    return '—' if value is None else f'{value:+.2f}'.replace('-', '−')


def results_table(rows):
    header = '<table class="t compact results"><caption>Loss by scenario and seed · report Table 9</caption><thead><tr>'
    header += ''.join(f'<th scope="col">{x}</th>' for x in ['Scenario', 'Seed', 'Default', 'Original', 'v2', 'v3'])
    body = []
    for row in rows:
        cells = [row['scenario'], str(row['seed'])] + [loss(row[k]) for k in ['default', 'original', 'v2', 'v3']]
        body.append('<tr>' + ''.join(f'<td>{x}</td>' for x in cells) + '</tr>')
    return header + '</tr></thead><tbody>' + '\n'.join(body) + '</tbody></table>'


def scenario_chart(rows):
    labels = {'r2': 'Reference scenario', 'a2': 'Hub closure', 'a3': 'Scarce fleet, +40% demand', 'h3': 'Long closure + overlapping events'}
    chart = ['<div class="chart" role="group" aria-label="Default and v3 loss by scenario; lower is better.">']
    for key, label in labels.items():
        row = next(r for r in rows if r['scenario'] == key and r['seed'] == 2026)
        chart.append(f'<div class="row"><div class="name">{label}</div><div class="track"><div class="zero"></div>')
        for version, cls in [('default', 'def'), ('v3', 'v3')]:
            # Leave room at both ends of a common signed axis for readable values.
            width = abs(row[version]) / 125 * 40
            chart.append(f'<div class="b {cls}" style="width:{width:.3f}%"><em>{loss(row[version])}</em></div>')
        chart.append('</div></div>')
    chart.append('<div class="chart-axis">← negative loss <span>0</span> positive loss →</div></div>')
    return '\n'.join(chart)


def build():
    deck = read_json('deck.json')
    script = read_json('script.json')
    paragraphs = script['paragraphs']
    results = read_json('results.json')['rows']
    ids = [s['id'] for s in deck['slides']]
    assert len(ids) == len(set(ids)), 'Duplicate slide IDs'
    # Preserve every spoken paragraph, once, in the original speaking order.
    expected = [i for i in range(2, len(paragraphs)) if not re.match(r'^\d\. ', paragraphs[i])]
    actual = [i for slide in deck['slides'] for i in slide['script']]
    assert actual == expected, 'The script has missing, duplicated or reordered paragraphs'
    validate_storyline(deck, paragraphs)
    assert len(results) == 15 and len({(r['scenario'], r['seed']) for r in results}) == 15
    assert all(r['v3'] < r['v2'] for r in results), 'Result data contradicts the 15/15 claim'
    replacements = {
        '{{scenario_chart}}': scenario_chart(results),
        '{{results_a}}': results_table(results[:8]),
        '{{results_b}}': results_table(results[8:]),
    }
    sections = []
    for slide in deck['slides']:
        body = (ROOT / slide['file']).read_text().strip()
        for key, value in replacements.items():
            body = body.replace(key, value)
        title = html.escape(slide['title'])
        speaker = html.escape(slide['speaker'])
        pages = ', '.join(map(str, slide['report_pages']))
        section_class = 'slide appendix' if slide['appendix'] else 'slide'
        title_html = '' if slide['id'] in ('welcome', 'closing') else f'<h2 id="{slide["id"]}-title">{title}</h2>'
        duration = deck['speakers'].get(slide['speaker'])
        start = deck['speaker_starts'].get(slide['speaker'])
        timing_note = f' · starts at {start} · total speaking time {duration}' if duration else ''
        stage = html.escape(slide.get('stage', 'WSC 2026'))
        notes = f'<p><strong>{speaker}{timing_note}</strong></p>\n'
        notes += '\n'.join(f'<p data-script-paragraph="{i}">{html.escape(paragraphs[i])}</p>' for i in slide['script'])
        notes += f'\n<p class="note-source">Technical report: pp. {pages}. ' + ('Supplementary material for questions.' if slide['appendix'] else f'Spoken text: {html.escape(script["source"])}.') + '</p>'
        sections.append(f'''<section class="{section_class}" id="{slide['id']}" aria-label="{title}" data-speaker="{speaker}">
  <div class="kicker">{speaker} · {stage}</div>
  {title_html}
  {body}
  <p class="source">Technical report · pp. {pages}</p>
  <aside class="notes">{notes}</aside>
</section>''')
    output = (ROOT / 'templates/presentation.html').read_text().replace('{{slides}}', '\n\n'.join(sections))
    output = output.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n<!-- Generated by scripts/build.py. Edit content/, templates/ and assets/. -->', 1)
    assert '{{' not in output, 'Unresolved build placeholder'
    for path in re.findall(r'(?:src|href)="(assets/[^"?#]+)', output):
        assert (ROOT / path).is_file(), f'Missing asset: {path}'
    for target in re.findall(r'href="#/([^"]+)"', output):
        assert target in ids, f'Broken slide link: {target}'
    return output, deck


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate sources and ensure generated HTML is current')
    args = parser.parse_args()
    output, deck = build()
    for destination in OUTPUTS:
        if args.check:
            assert destination.is_file() and destination.read_text() == output, (
                f'{destination.name} is missing or stale; run python3 scripts/build.py'
            )
        else:
            destination.write_text(output)
    main_count = sum(not s['appendix'] for s in deck['slides'])
    print(f'Validated {main_count} main slides + {len(deck["slides"]) - main_count} backup slides; complete script in order; 15 result rows.')


if __name__ == '__main__':
    main()
