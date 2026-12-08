"""Alejandro's experiment design and evidence (decluttered)."""
from .svg import *


def bench():
    c = Canvas('bench', 'Ten benchmark scenarios, each run 140 warm-up plus 360 measured simulation days against a same-seed disruption-free baseline.')
    cases = [('r2', 'Round 2 ref.'), ('a1', 'Detours'), ('a2', 'Hub closure'), ('a3', 'Scarce fleet'), ('a5', 'Service hit'),
             ('a6', 'Removed route'), ('a7', 'Renamed'), ('a8', 'Rapid shocks'), ('h2', 'Fleet + berths'), ('h3', '40-day closure')]
    for i, (key, label) in enumerate(cases):
        x = (i % 5) * 282
        y = (i // 5) * 168
        c.rect(x, y, 265, 150, cls='svg-pop', delay=0.06 + i * 0.04)
        c.text(x + 18, y + 32, key, 24, VIOLET, 700)
        pts = [(x + 45, y + 82), (x + 130, y + 52), (x + 220, y + 87)]
        for a, b in [(0, 1), (1, 2), (0, 2)]:
            hit = key in ['a1', 'a5', 'a7', 'a8', 'h3'] and b == 2
            c.line(*pts[a], *pts[b], CORAL if hit else SKY, 3, '6 5' if key == 'a6' and a == 0 and b == 2 else None, cls='svg-glow-coral' if hit else None)
        for j, (xx, yy) in enumerate(pts):
            closed = key in ['a2', 'h3'] and j == 1
            c.circle(xx, yy, 7, CORAL if closed else FOAM)
        if key == 'a6':
            c.cross(x + 130, y + 85, r=7)
        c.text(x + 132, y + 132, label, 21, MIST, anchor='middle')
    c.rect(20, 380, 370, 56, MIST, MIST, 5, cls='bar-x', delay=0.42)
    c.rect(390, 380, 970, 56, TEAL, TEAL, 5, cls='bar-x', delay=0.54)
    c.flow_dot('M30 408 H1350', DEEP, r=5, dur=5.6)
    c.text(205, 416, '140 d warm-up', 25, DEEP, 700, 'middle')
    c.text(875, 416, '360 d measured', 25, DEEP, 700, 'middle')
    c.text(700, 480, 'Same scenario + same seed baseline', 24, MIST, anchor='middle')
    return c.finish()


def method():
    c = Canvas('method', 'Internal robust score in days equals mean plus 0.35 times population standard deviation plus 0.25 times worst minus mean.')
    c.rect(200, 6, 1000, 64, DEEP, PURPLE, 10, cls='svg-fade-in', delay=0.06)
    c.text(700, 48, 'R = μ + 0.35σ + 0.25(L_max − μ)', 30, FOAM, 600, anchor='middle')
    c.line(110, 180, 1270, 180, MIST, 3, arrow=True, delay=0.14)
    for idx, x in enumerate([200, 270, 330, 355, 410, 500, 570, 660, 930]):
        c.circle(x, 180, 9, CORAL if x == 930 else SKY, cls='svg-pop', delay=0.18 + idx * 0.04)
    c.line(470, 130, 470, 230, TEAL, 3, cls='svg-draw', delay=0.35)
    c.text(470, 115, 'Mean', 25, TEAL, 600, 'middle')
    c.line(255, 245, 725, 245, AMBER, 3, cls='svg-draw', delay=0.42)
    c.text(490, 280, 'Spread', 24, AMBER, 600, anchor='middle')
    c.line(930, 130, 930, 230, CORAL, 3, cls='svg-draw', delay=0.48)
    c.text(930, 115, 'Worst', 25, CORAL, 600, 'middle')
    nodes = ['Measure', 'Propose', 'Screen', 'Validate', 'Adopt']
    for i, title in enumerate(nodes):
        x = i * 285
        c.rect(x, 345, 250, 100, stroke=PURPLE if title == 'Adopt' else LINE, cls='svg-pop', delay=0.30 + i * 0.08)
        c.text(x + 125, 405, title, 28, ROSE if title == 'Adopt' else VIOLET, 600, 'middle')
        if i < 4:
            c.line(x + 253, 395, x + 280, 395, PURPLE, 2, arrow=True, delay=0.34 + i * 0.08)
    c.flow_dot('M125 395 H1265', ROSE, r=5, dur=5.2)
    return c.finish()


def experiments(rows, experiments):
    c = Canvas('experiments', 'Rejected trials at seed 2026: changes that helped r2 hurt hub closure a2; no guards, smaller buffer and fixed calendar also worsened CRL.')
    base_a2 = next(r for r in rows if r['scenario'] == 'a2' and r['seed'] == 2026)['v2']
    base_r2 = next(r for r in rows if r['scenario'] == 'r2' and r['seed'] == 2026)['v2']
    c.text(530, 30, 'r2 · CRL (days)', 22, MIST, 600, 'middle')
    c.text(1080, 30, 'a2 · CRL (days)', 22, MIST, 600, 'middle')
    for i, (key, label) in enumerate([('minimum_delay', 'Min delay 1 d'), ('cooldown', 'Cooldown 0.25')]):
        y = 90 + i * 110
        c.text(20, y + 10, label, 26, FOAM, 600)
        for j, (x, sc, base) in enumerate([(350, 'r2', base_r2), (900, 'a2', base_a2)]):
            scale = lambda v, x0=x: x0 + (v + 30) / 35 * 360
            v = experiments[key][sc]
            col = TEAL if v < base else CORAL
            c.line(x, y, x + 360, y, LINE, 2)
            c.line(scale(base), y, scale(v), y, col, 4, cls='svg-draw', delay=0.2 + i * 0.1)
            c.circle(scale(base), y, 7, MIST)
            c.circle(scale(v), y, 9, col, cls='svg-pop')
            c.text(x + 180, y + 42, f'{num(v - base)} d', 24, col, 700, 'middle')
    for i, (name, key) in enumerate([('No guards', 'unprotected'), ('Small buffer', 'transfer_buffer'), ('Fixed calendar', 'calendar')]):
        x = i * 470
        c.rect(x, 330, 445, 150, cls='svg-pop', delay=0.45 + i * 0.08)
        c.cross(x + 35, 370, CORAL)
        c.text(x + 65, 380, name, 26, FOAM, 600)
        c.text(x + 222, 448, f'{num(experiments[key]["r2"])} d', 40, CORAL, 700, 'middle')
    return c.finish()


def accepted(rows, experiments):
    c = Canvas('accepted', 'Stress case h3: v2 plus 40.54 days, shorter guard alone plus 39.03, combined v3 minus 4.27 days.')
    row = next(r for r in rows if r['scenario'] == 'h3' and r['seed'] == 2026)
    vals = [row['v2'], experiments['shorter_protection']['h3'], row['v3']]
    yy = c.y_axis(115, 70, 415, -15, 50, [-10, 0, 20, 40], title='CRL (days)')
    c.line(115, yy(0), 1350, yy(0), MIST, 2, '7 7')
    xs = [250, 735, 1210]
    for i in range(2):
        c.line(xs[i], yy(vals[i]), xs[i + 1], yy(vals[i + 1]), AMBER if i == 0 else TEAL, 6, cls='svg-draw', delay=0.2 + i * 0.3)
    c.flow_dot(f'M{xs[0]} {yy(vals[0]):.1f} L{xs[1]} {yy(vals[1]):.1f} L{xs[2]} {yy(vals[2]):.1f}', TEAL, r=6, dur=3.8)
    for idx, (x, v, col, title) in enumerate(zip(xs, vals, [CORAL, AMBER, TEAL], ['v2', 'Guard only', 'v3 combined'])):
        c.circle(x, yy(v), 12, col, cls='svg-pop', delay=0.16 + idx * 0.26)
        c.text(x, yy(v) - 24 if v > 0 else yy(v) + 50, f'{num(v)} d', 40, col, 700, 'middle')
        c.text(x, 470, title, 27, FOAM, 600, 'middle')
    return c.finish()
