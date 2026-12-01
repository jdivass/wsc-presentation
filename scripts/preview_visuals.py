#!/usr/bin/env python3
"""Export static artwork previews (not browser screenshots). Requires rsvg-convert for PNG."""
import argparse
import json
import subprocess
from pathlib import Path
from visuals import render_all

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--png', action='store_true')
    parser.add_argument('--slides', nargs='+', help='Optional slide IDs to export')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    read = lambda name: json.loads((ROOT / 'content' / name).read_text())
    figures = render_all(read('results.json'), read('experiments.json'))
    count = 0
    for n, slide in enumerate(read('deck.json')['slides'], 1):
        if slide['appendix'] or (args.slides and slide['id'] not in args.slides):
            continue
        svg = figures[slide['id']]
        path = args.output / f'{n:02d}-{slide["id"]}.svg'
        path.write_text(svg)
        count += 1
        if args.png:
            subprocess.run(['rsvg-convert', '-w', '1008', '-b', '#061a2e', '-o', str(path.with_suffix('.png')), str(path)], check=True)
    print(f'Wrote {count} explanatory SVG previews to {args.output}')


if __name__ == '__main__':
    main()
