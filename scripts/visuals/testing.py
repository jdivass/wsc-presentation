"""Alejandro's experiment design and evidence for adoption or rejection."""
from .svg import *


def bench():
    c = Canvas('bench', 'Ten test scenarios cover closures, demand and fleet changes, altered topology, renamed routes, fast shocks, and overlapping stress. Each run has 140 warm-up days and 360 measured days.')
    cases = [
        ('r2', 'Reference'),
        ('a1', 'Ocean detours'),
        ('a2', 'Hub closure'),
        ('a3', 'Scarce fleet'),
        ('a5', 'One service hit'),
        ('a6', 'Removed route'),
        ('a7', 'Renamed + slower'),
        ('a8', 'Rapid shocks'),
        ('h2', 'Fleet + berth changes'),
        ('h3', 'Long closure + overlap'),
    ]
    for i, (key, label) in enumerate(cases):
        x = (i % 5) * 282
        y = (i // 5) * 165
        c.rect(x, y, 265, 147, cls='svg-pop', delay=0.06 + i * 0.04)
        c.text(x + 18, y + 30, key, 22, VIOLET, 600)
        points = [(x + 45, y + 80), (x + 130, y + 50), (x + 220, y + 85)]
        for a, b in [(0, 1), (1, 2), (0, 2)]:
            is_hit = key in ['a1', 'a5', 'a7', 'a8', 'h3'] and b == 2
            col = CORAL if is_hit else SKY
            c.line(*points[a], *points[b], col, 3, '6 5' if key == 'a6' and a == 0 and b == 2 else None, cls='svg-glow-coral' if is_hit else None)
        for j, (xx, yy) in enumerate(points):
            closed = key in ['a2', 'h3'] and j == 1
            c.circle(xx, yy, 7, CORAL if closed else FOAM, cls='svg-glow-coral' if closed else None)
        if key in ['a3', 'h2']:
            c.ship(x + 100, y + 65, 65, loaded=False, drift=12, dur=3.8)
        if key == 'a6':
            c.cross(x + 130, y + 83, r=7)
        c.text(x + 132, y + 130, label, 19, MIST, anchor='middle')
    c.text(20, 370, 'Every scenario uses its own disruption-free baseline', 26, VIOLET, 600)
    c.rect(20, 403, 370, 47, MIST, MIST, 5, cls='bar-x', delay=0.42)
    c.rect(390, 403, 970, 47, TEAL, TEAL, 5, cls='bar-x', delay=0.54)
    c.flow_dot('M30 426 H1350', DEEP, r=5, dur=5.6)
    c.text(205, 435, '140 days warm-up', 25, DEEP, 600, 'middle')
    c.text(875, 435, '360 measured days', 25, DEEP, 600, 'middle')
    c.text(1360, 489, 'Same scenario + same seed, with / without disruptions', 22, MIST, anchor='end')
    return c.finish()


def method():
    c = Canvas('method', 'The robust score penalizes average loss, variability and worst-case distance. Changes pass sensitive-case tests and then all scenarios with another seed before adoption.')
    c.text(25, 35, 'A good average is only part of the score', 28, VIOLET, 600)
    c.line(110, 155, 1250, 155, MIST, 3, arrow=True, delay=0.14)
    for idx, x in enumerate([200, 270, 330, 355, 410, 500, 570, 660, 920]):
        c.circle(x, 155, 9, CORAL if x == 920 else SKY, cls='svg-pop', delay=0.18 + idx * 0.04)
    c.line(470, 105, 470, 207, TEAL, 3, cls='svg-draw', delay=0.35)
    c.text(470, 77, 'Mean', 25, TEAL, 600, 'middle')
    c.line(260, 220, 730, 220, AMBER, 3, cls='svg-draw', delay=0.42)
    c.text(495, 258, 'Variation across cases', 24, AMBER, anchor='middle')
    c.line(920, 105, 920, 207, CORAL, 3, cls='svg-draw', delay=0.48)
    c.text(920, 77, 'Worst case', 25, CORAL, 600, 'middle')
    c.line(480, 100, 905, 100, CORAL, 2, '6 6')
    c.text(1110, 230, 'Penalize the gap', 23, CORAL, anchor='middle')
    nodes = [
        (0, 'Measure', 'Find weak case'),
        (285, 'Propose', 'Switchable change'),
        (570, 'Test first', 'r2 · a2 · h3'),
        (855, 'Validate', 'All cases + seed'),
        (1140, 'Adopt', 'Only after checks'),
    ]
    for i, (x, title, subtitle) in enumerate(nodes):
        c.rect(x, 335, 250, 120, stroke=PURPLE if title == 'Adopt' else LINE, cls='svg-pop svg-glow-pulse' if title == 'Adopt' else 'svg-pop', delay=0.30 + i * 0.08)
        c.text(x + 125, 381, title, 27, ROSE if title == 'Adopt' else VIOLET, 600, 'middle')
        c.text(x + 125, 423, subtitle, 21, MIST, anchor='middle')
        if x < 1140:
            c.line(x + 253, 395, x + 280, 395, PURPLE, 2, arrow=True, delay=0.34 + i * 0.08)
    c.flow_dot('M125 395 H1265', ROSE, r=5, dur=5.2)
    return c.finish()


def experiments(rows, experiments):
    c = Canvas('experiments', 'Two spacing changes improve the reference scenario but worsen the hub closure. Unprotected spacing, reduced transfer margins and a fixed calendar are also rejected.')
    baseline = next(r for r in rows if r['scenario'] == 'a2' and r['seed'] == 2026)['v2']
    ref = next(r for r in rows if r['scenario'] == 'r2' and r['seed'] == 2026)['v2']
    c.text(20, 30, 'Same change, different consequences', 28, FOAM, 600)
    c.circle(960, 24, 7, MIST)
    c.text(980, 31, 'v2', 21, MIST)
    c.circle(1100, 24, 7, TEAL)
    c.text(1120, 31, 'Trial', 21, TEAL)
    for i, (key, label) in enumerate([('minimum_delay', 'Minimum delay: 1 day'), ('cooldown', 'Cooldown: ¼ cycle')]):
        y = 85 + i * 110
        c.text(20, y + 35, label, 25, FOAM, 600)
        for j, (x, scenario, base, title) in enumerate([(480, 'r2', ref, 'REFERENCE'), (990, 'a2', baseline, 'HUB CLOSURE')]):
            # Local axes share an identical -30..5 scale in both panels.
            scale = lambda v: x + (v + 30) / 35 * 350
            value = experiments[key][scenario]
            color = TEAL if value < base else CORAL
            c.line(x, y + 35, x + 350, y + 35, LINE, 2)
            c.line(scale(base), y + 35, scale(value), y + 35, color, 4, cls='svg-draw', delay=0.20 + i * 0.14 + j * 0.08)
            c.flow_dot(f'M{scale(base):.1f} {y + 35} L{scale(value):.1f} {y + 35}', color, r=4, dur=2.6, begin=-(i * 0.7 + j * 0.4))
            c.circle(scale(base), y + 35, 7, MIST)
            c.circle(scale(value), y + 35, 9, color, cls='svg-pop svg-glow-coral' if color == CORAL else 'svg-pop', delay=0.30 + i * 0.14 + j * 0.08)
            c.text(x, y - 8, title, 18, MIST)
            c.text(scale(value), y + 78, num(value), 25, color, 600, 'middle')
    c.text(20, 319, 'Also rejected', 24, CORAL, 600)
    for i, (name, key, color) in enumerate([('No disruption guards', 'unprotected', CORAL), ('Smaller transfer buffer', 'transfer_buffer', CORAL), ('Fixed calendar', 'calendar', CORAL)]):
        x = i * 470
        c.rect(x, 345, 445, 145, cls='svg-pop', delay=0.45 + i * 0.08)
        c.cross(x + 32, 380, color)
        c.text(x + 60, 389, name, 23, FOAM, 600)
        value = experiments[key]['r2']
        c.text(x + 220, 440, num(value), 37, color, 700, 'middle')
        c.text(x + 220, 477, 'Reference loss · lower is better', 20, MIST, anchor='middle')
    return c.finish()


def accepted(rows, experiments):
    c = Canvas('accepted', 'Stress-case loss improves from plus 40.54 with v2 to plus 39.03 with shorter protection alone, then to minus 4.27 when nearly empty vessels are spaced more freely too.')
    row = next(r for r in rows if r['scenario'] == 'h3' and r['seed'] == 2026)
    values = [row['v2'], experiments['shorter_protection']['h3'], row['v3']]
    yy = lambda v: 380 - v * 5.5
    c.line(65, yy(0), 1335, yy(0), MIST, 2, '7 7')
    c.text(65, yy(0) - 14, '0 · disruption-free baseline', 21, MIST)
    xs = [160, 685, 1210]
    for i in range(2):
        c.line(xs[i], yy(values[i]), xs[i + 1], yy(values[i + 1]), AMBER if i == 0 else TEAL, 6, cls='svg-draw', delay=0.20 + i * 0.30)
    c.flow_dot(f'M{xs[0]} {yy(values[0]):.1f} L{xs[1]} {yy(values[1]):.1f} L{xs[2]} {yy(values[2]):.1f}', TEAL, r=6, dur=3.8)
    c.raw(f'<circle class="port-ping" cx="{xs[2]}" cy="{yy(values[2]):.1f}" r="14" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    for idx, (x, v, col, title) in enumerate(zip(xs, values, [CORAL, AMBER, TEAL], ['v2', 'Shorter protection', '+ nearly empty spacing'])):
        c.circle(x, yy(v), 12, col, cls='svg-pop', delay=0.16 + idx * 0.26)
        c.text(x, yy(v) - 30, num(v), 48, col, 700, 'middle')
        c.text(x, 470, title, 27, FOAM, 600, 'middle')
    c.text(680, 75, 'A smaller guard alone barely helps', 26, AMBER, anchor='middle')
    c.text(1025, 215, 'The combination', 25, TEAL, 600, 'middle')
    c.text(1025, 250, 'crosses below zero', 25, TEAL, 600, 'middle')
    return c.finish()
