"""Alejandro's experiment design and evidence for adoption or rejection."""
from .svg import *


def bench():
    c = Canvas(
        'bench',
        'Ten benchmark scenarios (Scenario IDs r2, a1 to a3, a5 to a8, h2, h3) evaluated over 140 warm-up simulation days plus 360 measured simulation days (500 simulation days total) against each scenario and seed disruption-free baseline.',
    )
    cases = [
        ('r2', 'Round 2 reference'),
        ('a1', 'Ocean detours'),
        ('a2', 'Hub closure (18 d)'),
        ('a3', '72% fleet · ×1.40 demand'),
        ('a5', 'Single service hit'),
        ('a6', 'Removed route S4'),
        ('a7', 'HIDDEN IDs · ×0.82 speed'),
        ('a8', '5 rapid shocks'),
        ('h2', 'Fleet + berth shifts'),
        ('h3', '40 d closure + overlap'),
    ]
    for i, (key, label) in enumerate(cases):
        x = (i % 5) * 282
        y = (i // 5) * 162
        c.rect(x, y, 265, 145, cls='svg-pop', delay=0.06 + i * 0.04)
        c.text(x + 16, y + 29, f'ID: {key}', 20, VIOLET, 600)
        points = [(x + 45, y + 80), (x + 130, y + 50), (x + 220, y + 85)]
        for a, b in [(0, 1), (1, 2), (0, 2)]:
            is_hit = key in ['a1', 'a5', 'a7', 'a8', 'h3'] and b == 2
            col = CORAL if is_hit else SKY
            c.line(
                *points[a],
                *points[b],
                col,
                3,
                '6 5' if key == 'a6' and a == 0 and b == 2 else None,
                cls='svg-glow-coral' if is_hit else None,
            )
        for j, (xx, yy) in enumerate(points):
            closed = key in ['a2', 'h3'] and j == 1
            c.circle(xx, yy, 7, CORAL if closed else FOAM, cls='svg-glow-coral' if closed else None)
        if key in ['a3', 'h2']:
            c.ship(x + 100, y + 65, 65, loaded=False, drift=12, dur=3.8)
        if key == 'a6':
            c.cross(x + 130, y + 83, r=7)
        c.text(x + 132, y + 129, label, 18, MIST, anchor='middle')

    c.text(20, 364, '500 simulation days per run · Paired with same-scenario, same-seed disruption-free baseline', 23, VIOLET, 600)
    c.rect(20, 392, 370, 50, MIST, MIST, 5, cls='bar-x', delay=0.42)
    c.rect(390, 392, 970, 50, TEAL, TEAL, 5, cls='bar-x', delay=0.54)
    c.flow_dot('M30 417 H1350', DEEP, r=5, dur=5.6)
    c.text(205, 425, '140 simulation days warm-up', 22, DEEP, 700, 'middle')
    c.text(875, 425, '360 simulation days measurement (72 × 5-day intervals)', 22, DEEP, 700, 'middle')
    c.text(
        20,
        482,
        '10 scenarios · integer random seeds (2026–2028) · 15 scenario–seed combinations (30 paired simulation runs)',
        20,
        MIST,
    )
    return c.finish()


def method():
    c = Canvas(
        'method',
        'Internal robust score R (days) equals mean CRL plus 0.35 times population standard deviation plus 0.25 times worst CRL minus mean CRL, guiding a five-stage experimental discipline.',
    )
    c.rect(15, 6, 1370, 58, DEEP, PURPLE, 10, cls='svg-fade-in', delay=0.06)
    c.text(
        700,
        43,
        'Internal robust score:   R (days) = μ + 0.35 σ + 0.25 (L_max − μ)     ·     lower is better',
        24,
        FOAM,
        600,
        anchor='middle',
    )

    c.line(110, 175, 1270, 175, MIST, 3, arrow=True, delay=0.14)
    c.text(1275, 204, 'CRL (days)', 19, MIST, anchor='end')
    for idx, x in enumerate([200, 270, 330, 355, 410, 500, 570, 660, 930]):
        c.circle(x, 175, 9, CORAL if x == 930 else SKY, cls='svg-pop', delay=0.18 + idx * 0.04)

    c.line(470, 122, 470, 224, TEAL, 3, cls='svg-draw', delay=0.35)
    c.text(470, 104, 'μ · Mean CRL (days)', 22, TEAL, 600, 'middle')

    c.line(255, 240, 725, 240, AMBER, 3, cls='svg-draw', delay=0.42)
    c.text(490, 274, 'σ · Population std dev of CRL (days) · weight 0.35', 21, AMBER, 600, anchor='middle')

    c.line(930, 122, 930, 224, CORAL, 3, cls='svg-draw', delay=0.48)
    c.text(930, 104, 'L_max · Worst CRL (days)', 22, CORAL, 600, 'middle')
    c.line(480, 132, 918, 132, CORAL, 2, '6 6')
    c.text(700, 154, '(L_max − μ) · weight 0.25', 19, CORAL, 600, anchor='middle')
    c.text(1145, 274, '0.35 & 0.25: dimensionless', 19, MIST, anchor='middle')

    nodes = [
        (0, 'Measure', 'Scenario CRL (days)'),
        (285, 'Propose', 'Modular switch'),
        (570, 'Screen', 'IDs: r2 · a2 · h3'),
        (855, 'Validate', 'All scenarios + seeds'),
        (1140, 'Adopt', '15/15 verified'),
    ]
    for i, (x, title, subtitle) in enumerate(nodes):
        c.rect(
            x,
            335,
            250,
            122,
            stroke=PURPLE if title == 'Adopt' else LINE,
            cls='svg-pop svg-glow-pulse' if title == 'Adopt' else 'svg-pop',
            delay=0.30 + i * 0.08,
        )
        c.text(x + 125, 381, title, 26, ROSE if title == 'Adopt' else VIOLET, 600, 'middle')
        c.text(x + 125, 422, subtitle, 20, MIST, anchor='middle')
        if x < 1140:
            c.line(x + 253, 395, x + 280, 395, PURPLE, 2, arrow=True, delay=0.34 + i * 0.08)
    c.flow_dot('M125 395 H1265', ROSE, r=5, dur=5.2)
    c.text(700, 488, 'Official per-run metric: CRL (days) · Robust score R (days) aggregates across scenarios', 19, MIST, anchor='middle')
    return c.finish()


def experiments(rows, experiments):
    c = Canvas(
        'experiments',
        'Rejected trials at seed 2026 in CRL days: lowering minimum delay or cooldown improved r2 but worsened hub closure a2; removing disruption guards lost roughly 12 CRL days around the Piraeus closure period.',
    )
    baseline = next(r for r in rows if r['scenario'] == 'a2' and r['seed'] == 2026)['v2']
    ref = next(r for r in rows if r['scenario'] == 'r2' and r['seed'] == 2026)['v2']
    c.text(20, 30, 'Isolated gains vs. cross-scenario regressions · CRL (days), seed 2026', 25, FOAM, 600)
    c.circle(1000, 23, 7, MIST)
    c.text(1018, 30, 'v2 baseline', 20, MIST)
    c.circle(1175, 23, 7, TEAL)
    c.text(1193, 30, 'Trial (better / worse)', 20, TEAL)

    trials = [
        ('minimum_delay', 'Min delay: 1.0 day (vs 1.5 d)'),
        ('cooldown', 'Cooldown: 0.25 cycles (vs 0.5)'),
    ]
    for i, (key, label) in enumerate(trials):
        y = 84 + i * 112
        c.text(20, y + 36, label, 23, FOAM, 600)
        for j, (x, scenario, base, title) in enumerate([
            (470, 'r2', ref, 'REFERENCE (r2) · CRL (days)'),
            (965, 'a2', baseline, 'HUB CLOSURE (a2) · CRL (days)'),
        ]):
            scale = lambda v, x0=x: x0 + (v + 30) / 35 * 370
            value = experiments[key][scenario]
            delta = value - base
            color = TEAL if value < base else CORAL
            c.line(x, y + 34, x + 370, y + 34, LINE, 2)
            c.line(scale(base), y + 34, scale(value), y + 34, color, 4, cls='svg-draw', delay=0.20 + i * 0.14 + j * 0.08)
            c.flow_dot(f'M{scale(base):.1f} {y + 34} L{scale(value):.1f} {y + 34}', color, r=4, dur=2.6, begin=-(i * 0.7 + j * 0.4))
            c.circle(scale(base), y + 34, 7, MIST)
            c.circle(scale(value), y + 34, 9, color, cls='svg-pop svg-glow-coral' if color == CORAL else 'svg-pop', delay=0.30 + i * 0.14 + j * 0.08)
            c.text(x, y - 6, title, 17, MIST, 600)
            c.text(x + 185, y + 76, f'{num(value)} d  ({num(delta)} CRL days)', 21, color, 600, 'middle')

    c.text(20, 318, 'Also rejected on reference r2 (seed 2026 · v2 = −21.35 days):', 22, CORAL, 600)
    rejected = [
        ('No disruption guards', 'unprotected', '~12 CRL days lost around Piraeus closure'),
        ('Smaller transfer buffer', 'transfer_buffer', '+2.16 CRL days worse than v2'),
        ('Fixed port calendar', 'calendar', '+81.69 CRL days worse than v2'),
    ]
    for i, (name, key, detail) in enumerate(rejected):
        x = i * 470
        c.rect(x, 342, 445, 148, cls='svg-pop', delay=0.45 + i * 0.08)
        c.cross(x + 30, 378, CORAL)
        c.text(x + 58, 386, name, 22, FOAM, 600)
        value = experiments[key]['r2']
        c.text(x + 222, 437, f'{num(value)} days', 34, CORAL, 700, 'middle')
        c.text(x + 222, 474, detail, 18, MIST, anchor='middle')
    return c.finish()


def accepted(rows, experiments):
    c = Canvas(
        'accepted',
        'Stress-case h3 CRL in days at seed 2026: v2 is plus 40.54 days, shorter post-disruption protection alone is plus 39.03 days (minus 1.51 CRL days), and combining with spacing nearly empty vessels reaches minus 4.27 days.',
    )
    row = next(r for r in rows if r['scenario'] == 'h3' and r['seed'] == 2026)
    values = [row['v2'], experiments['shorter_protection']['h3'], row['v3']]
    yy = c.y_axis(115, 70, 415, -15, 50, [-10, 0, 20, 40], title='CRL (days)')

    c.line(115, yy(0), 1350, yy(0), MIST, 2, '7 7')
    c.text(135, yy(0) - 12, '0 days · disruption-free baseline', 19, MIST, anchor='start')

    xs = [250, 735, 1210]
    for i in range(2):
        c.line(xs[i], yy(values[i]), xs[i + 1], yy(values[i + 1]), AMBER if i == 0 else TEAL, 6, cls='svg-draw', delay=0.20 + i * 0.30)
    c.flow_dot(f'M{xs[0]} {yy(values[0]):.1f} L{xs[1]} {yy(values[1]):.1f} L{xs[2]} {yy(values[2]):.1f}', TEAL, r=6, dur=3.8)
    c.raw(f'<circle class="port-ping" cx="{xs[2]}" cy="{yy(values[2]):.1f}" r="14" fill="none" stroke="{TEAL}" stroke-width="2"/>')

    labels = [
        ('v2 baseline', '1.0-cycle post-guard'),
        ('0.25-cycle guard alone', '−1.51 CRL days vs v2'),
        ('Combined v3 (final)', '+ ≤50% usual-load spacing'),
    ]
    for idx, (x, v, col, (title, sub)) in enumerate(zip(xs, values, [CORAL, AMBER, TEAL], labels)):
        c.circle(x, yy(v), 12, col, cls='svg-pop', delay=0.16 + idx * 0.26)
        label_y = yy(v) - 24 if v > 0 else yy(v) + 46
        c.text(x, label_y, f'{num(v)} d', 38, col, 700, 'middle')
        c.text(x, 456, title, 24, FOAM, 600, 'middle')
        c.text(x, 486, sub, 18, MIST, anchor='middle')

    c.text(495, 174, 'Single change alone: −1.51 CRL days', 21, AMBER, 600, anchor='middle')
    c.text(1125, 176, 'Non-linear synergy:', 23, TEAL, 700, 'middle')
    c.text(1125, 208, '−44.81 CRL days vs v2', 22, TEAL, 600, 'middle')
    return c.finish()
