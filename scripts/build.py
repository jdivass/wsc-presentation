#!/usr/bin/env python3
"""Build and validate the static deck using only the Python standard library."""
import argparse
import html
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from visuals import render_all
from speaker_scripts import render_documents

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
    header = (
        '<div class="dense"><table class="t compact results">'
        '<caption>Cumulative Resilience Loss — CRL (days), mean ATT (days) and completed cargo (TEU) by scenario ID and random seed</caption>'
        '<thead><tr>'
    )
    cols = [
        'Scenario ID',
        'Seed (ID)',
        'Default CRL (days)',
        'v1 CRL (days)',
        'v2 CRL (days)',
        'v3 CRL (days)',
        'v2 ATT (days)',
        'v3 ATT (days)',
        'v2 Cargo (TEU)',
        'v3 Cargo (TEU)',
    ]
    header += ''.join(f'<th scope="col">{x}</th>' for x in cols)
    body = []
    for row in rows:
        cells = [
            row['scenario'],
            str(row['seed']),
            loss(row['default']),
            loss(row['original']),
            loss(row['v2']),
            f'<strong style="color:var(--teal)">{loss(row["v3"])}</strong>',
            f'{row["v2_att"]:.2f}',
            f'{row["v3_att"]:.2f}',
            f'{row["v2_teu"]:,}',
            f'{row["v3_teu"]:,}',
        ]
        body.append('<tr>' + ''.join(f'<td>{x}</td>' for x in cells) + '</tr>')
    return header + '</tr></thead><tbody>' + '\n'.join(body) + '</tbody></table></div>'



def build():
    deck = read_json('deck.json')
    script = read_json('script.json')
    backup = read_json('backup-script.json')
    backup_ids = {slide['id'] for slide in deck['slides'] if slide['appendix']}
    assert set(backup['slides']) == backup_ids, 'Every backup slide must have its own technical script'
    for key, entry in backup['slides'].items():
        assert entry['question'] and entry['paragraphs'] and all(entry['paragraphs']), f'{key} has incomplete technical notes'
    paragraphs = script['paragraphs']
    result_data = read_json('results.json')
    results = result_data['rows']
    figures = render_all(result_data, read_json('experiments.json'))
    main_ids = {slide['id'] for slide in deck['slides'] if not slide['appendix']}
    assert set(figures) == main_ids, 'Every main slide must have its own explanatory figure'
    for key, markup in figures.items():
        figure = ET.fromstring(markup)
        description = figure.find('{http://www.w3.org/2000/svg}title')
        assert description is not None and description.text, f'{key} lacks an accessible description'
    ids = [s['id'] for s in deck['slides']]
    assert len(ids) == len(set(ids)), 'Duplicate slide IDs'
    # Preserve every spoken paragraph, once, in the original speaking order.
    expected = [i for i in range(2, len(paragraphs)) if not re.match(r'^\d\. ', paragraphs[i])]
    actual = [i for slide in deck['slides'] for i in slide['script']]
    assert actual == expected, 'The script has missing, duplicated or reordered paragraphs'
    validate_storyline(deck, paragraphs)
    assert len(results) == 15 and len({(r['scenario'], r['seed']) for r in results}) == 15
    assert all(r['v3'] < r['v2'] for r in results), 'Result data contradicts the 15/15 CRL claim'
    assert all(r['v3_teu'] > r['v2_teu'] for r in results), 'Result data contradicts the 15/15 completed TEU claim'
    replacements = {
        '{{results_a}}': results_table(results[:8]),
        '{{results_b}}': results_table(results[8:]),
    }
    replacements.update({f'{{{{visual:{key}}}}}': svg for key, svg in figures.items()})
    stacks = []
    for slide in deck['slides']:
        body = (ROOT / slide['file']).read_text().strip()
        if not slide['appendix']:
            assert f'{{{{visual:{slide["id"]}}}}}' in body, f'{slide["id"]} omits its explanatory figure'
        for key, value in replacements.items():
            body = body.replace(key, value)
        assert len(slide['title'].split()) <= 3, f'{slide["id"]} title exceeds 3 words: {slide["title"]}'
        title = html.escape(slide['title'])
        speaker = html.escape(slide['speaker'])
        pages = ', '.join(map(str, slide['report_pages']))
        section_class = 'slide appendix' if slide['appendix'] else 'slide visual-slide'
        title_html = '' if slide['id'] in ('welcome', 'closing') else f'<h2 id="{slide["id"]}-title">{title}</h2>'
        duration = deck['speakers'].get(slide['speaker'])
        start = deck['speaker_starts'].get(slide['speaker'])
        timing_note = f' · starts at {start} · total speaking time {duration}' if duration else ''
        assert slide.get('stage') and slide['stage'] != 'WSC 2026', f'{slide["id"]} lacks its own section stage title'
        stage = html.escape(slide['stage'])
        notes = f'<p><strong>{speaker}{timing_note}</strong></p>\n'
        notes += '\n'.join(f'<p data-script-paragraph="{i}">{html.escape(paragraphs[i])}</p>' for i in slide['script'])
        if slide['appendix']:
            entry = backup['slides'][slide['id']]
            notes += f'<p><strong>Use when asked:</strong> {html.escape(entry["question"])}</p>\n'
            notes += '\n'.join(f'<p>{html.escape(paragraph)}</p>' for paragraph in entry['paragraphs'])
        notes += f'\n<p class="note-source">Technical report: pp. {pages}. ' + ('Supplementary material for questions.' if slide['appendix'] else f'Spoken text: {html.escape(script["source"])}.') + '</p>'
        group_name = 'Technical backup' if slide['appendix'] else slide['speaker']
        slide_markup = f'''<section class="{section_class}" id="{slide['id']}" aria-label="{title}" data-speaker="{speaker}">
  <div class="kicker">{stage}</div>
  {title_html}
  {body}
  <aside class="notes">{notes}</aside>
</section>'''
        if not stacks or stacks[-1][0] != group_name:
            stacks.append((group_name, []))
        stacks[-1][1].append(slide_markup)
    expected_stacks = [*deck['speakers'].keys(), 'Technical backup']
    assert [name for name, _ in stacks] == expected_stacks, 'Horizontal sections must match speaker order plus Technical backup'
    sections = [
        f'<section class="slide-stack" data-section="{html.escape(name)}">\n' + '\n\n'.join(items) + '\n</section>'
        for name, items in stacks
    ]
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
    parser.add_argument('--check', action='store_true', help='Validate sources and ensure generated HTML, scripts and README roster are current')
    args = parser.parse_args()
    output, deck = build()
    documents, roster = render_documents(deck, read_json('script.json'), read_json('backup-script.json'))
    readme = (ROOT / 'README.md').read_text()
    start, end = '<!-- speaker-slides:start -->', '<!-- speaker-slides:end -->'
    assert readme.count(start) == readme.count(end) == 1, 'README speaker roster markers are missing or duplicated'
    readme = readme.split(start)[0] + start + '\n\n' + roster + '\n\n' + end + readme.split(end)[1]
    artifacts = {destination: output for destination in OUTPUTS}
    artifacts.update({ROOT / path: text for path, text in documents.items()})
    artifacts[ROOT / 'README.md'] = readme
    for destination, text in artifacts.items():
        if args.check:
            assert destination.is_file() and destination.read_text() == text, (
                f'{destination.name} is missing or stale; run python3 scripts/build.py'
            )
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(text)
    main_count = sum(not s['appendix'] for s in deck['slides'])
    print(f'Validated {main_count} main slides + {len(deck["slides"]) - main_count} backup slides; complete script in order; 15 result rows.')


if __name__ == '__main__':
    main()
