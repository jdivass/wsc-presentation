"""Marcelo's results (decluttered, data-backed axes)."""
from .svg import *


def reference(rows):
    c = Canvas('reference-results', 'Round 2 reference r2, seed 2026, CRL in days: default plus 34.57, v1 minus 15.94, v2 minus 21.35, v3 minus 28.61; tailored minus 4.43.')
    row = next(r for r in rows if r['scenario'] == 'r2' and r['seed'] == 2026)
    yy = c.y_axis(125, 40, 400, -35, 45, [-30, -15, 0, 15, 30, 45], title='CRL (days)')
    zero = yy(0)
    c.line(125, zero, 1355, zero, MIST, 2)
    for i, (x, key, label, col) in enumerate([(300, 'default', 'Default', CORAL), (600, 'original', 'v1', SKY), (900, 'v2', 'v2', SKY), (1200, 'v3', 'v3', TEAL)]):
        v = row[key]
        end = yy(v)
        cls = 'bar-y-up' if v > 0 else ('bar-y-down svg-glow-pulse' if key == 'v3' else 'bar-y-down')
        c.rect(x - 80, min(zero, end), 160, abs(end - zero), col, col, 6, cls=cls, delay=0.16 + i * 0.12)
        c.text(x, end + (-16 if v > 0 else 40), num(v), 34, col, 700, 'middle')
        c.text(x, 465, label, 28, FOAM, 600, 'middle')
    t = yy(-4.43)
    c.line(125, t, 1355, t, AMBER, 2, '8 7')
    c.text(1355, t - 10, 'Round 2 tailored −4.43', 21, AMBER, 600, anchor='end')
    return c.finish()


def scenarios(rows):
    c = Canvas('scenario-results', 'Seed 2026 CRL in days: a2 plus 83.55 to minus 35.26; a3 plus 17.42 to minus 108.86; h3 plus 123.13 to minus 4.27.')
    scale = c.axis(400, 1330, 410, -125, 140, [-100, -50, 0, 50, 100], title='CRL (days)')
    c.line(scale(0), 30, scale(0), 402, MIST, 2, '6 7')
    for i, (key, label) in enumerate([('a2', 'Hub closure'), ('a3', 'Scarce fleet'), ('h3', '40-day closure')]):
        y = 90 + i * 118
        r = next(x for x in rows if x['scenario'] == key and x['seed'] == 2026)
        c.text(10, y + 9, label, 27, FOAM, 600)
        c.line(scale(r['default']), y, scale(r['v3']), y, LINE, 7, cls='svg-draw', delay=0.18 + i * 0.14)
        c.flow_dot(f'M{scale(r["default"]):.1f} {y} L{scale(r["v3"]):.1f} {y}', TEAL, r=5, dur=3.4, begin=-i * 1.1)
        for v, col in [('default', CORAL), ('v3', TEAL)]:
            x = scale(r[v])
            c.circle(x, y, 11, col, cls='svg-pop', delay=0.24 + i * 0.14)
            c.text(x, y - 22, num(r[v]), 26, col, 700, 'middle')
    c.circle(470, 495, 8, CORAL)
    c.text(488, 503, 'Default', 22, MIST)
    c.circle(640, 495, 8, TEAL)
    c.text(658, 503, 'v3', 22, MIST)
    return c.finish()


def all_runs(rows, summaries):
    c = Canvas('summary', 'Set A: all 15 scenario-seed combinations improve from v2 to v3; mean CRL minus 24.00 to minus 39.43 days.')
    yy = c.y_axis(105, 40, 320, -115, 45, [-100, -50, 0, 40], title='CRL (days)')
    c.line(105, yy(0), 1375, yy(0), MIST, 1.5, '5 7')
    for i, row in enumerate(rows):
        x = 128 + i * 83
        c.line(x, yy(row['v2']), x + 36, yy(row['v3']), TEAL, 3, cls='svg-draw', delay=0.10 + i * 0.04)
        c.circle(x, yy(row['v2']), 6, MIST)
        c.circle(x + 36, yy(row['v3']), 7, TEAL, cls='svg-pop', delay=0.16 + i * 0.04)
        c.text(x + 18, 355, row['scenario'], 18, FOAM, 600, anchor='middle')
        c.text(x + 18, 378, str(row['seed'])[2:], 18, MIST, anchor='middle')
    s = summaries['mean_15']
    c.tag(40, 425, '15/15 lower CRL', width=330, delay=0.55)
    c.tag(400, 425, '15/15 more TEU', width=330, delay=0.63)
    c.text(1100, 462, f'Mean {num(s["v2"])} → {num(s["v3"])} d', 32, TEAL, 700, 'middle')
    c.circle(1180, 26, 7, MIST)
    c.text(1195, 33, 'v2', 20, MIST)
    c.circle(1260, 26, 7, TEAL)
    c.text(1275, 33, 'v3', 20, TEAL)
    return c.finish()


def common(summaries):
    c = Canvas('common-results', 'Set B, 11 common combinations, shared CRL scale: mean minus 16.67, minus 28.62, minus 42.73; worst case plus 48.05, plus 40.54, minus 4.27 days.')
    yy = c.y_axis(105, 78, 372, -50, 55, [-50, -25, 0, 25, 50], title='CRL (days)')
    for j, (key, title, start, hcol) in enumerate([('mean_11', 'MEAN', 135, VIOLET), ('worst_11', 'WORST CASE', 775, ROSE)]):
        c.text(start + 270, 42, title, 28, hcol, 700, 'middle')
        c.line(start + 20, yy(0), start + 540, yy(0), MIST, 2, '6 7')
        data = summaries[key]
        xs = [start + 80, start + 275, start + 470]
        vals = [data[k] for k in ['original', 'v2', 'v3']]
        for i in range(2):
            c.line(xs[i], yy(vals[i]), xs[i + 1], yy(vals[i + 1]), TEAL, 4, cls='svg-draw', delay=0.2 + j * 0.16 + i * 0.22)
        c.flow_dot(f'M{xs[0]} {yy(vals[0]):.1f} L{xs[1]} {yy(vals[1]):.1f} L{xs[2]} {yy(vals[2]):.1f}', TEAL, r=5, dur=3.8, begin=-j * 1.4)
        for idx, (x, v, label) in enumerate(zip(xs, vals, ['v1', 'v2', 'v3'])):
            col = TEAL if v < 0 else CORAL
            c.circle(x, yy(v), 10, col, cls='svg-pop', delay=0.16 + j * 0.16 + idx * 0.18)
            off = 42 if (j == 1 and idx == 2) else -20
            c.text(x, yy(v) + off, num(v), 29, col, 700, 'middle')
            c.text(x, 425, label, 26, FOAM, 600, 'middle')
    return c.finish()


def robust(summaries):
    c = Canvas('robust-results', 'Set C robust score in days, seven team scenarios at seed 2026: v1 minus 8.68, v2 minus 23.45, v3 minus 37.08, internal Optuna benchmark plus 4.18.')
    scale = c.axis(420, 1325, 420, -42, 10, [-40, -30, -20, -10, 0, 10], title='Robust score R (days)')
    c.line(scale(0), 20, scale(0), 412, MIST, 2, '6 7')
    for i, (key, label, color) in enumerate([('original', 'v1', SKY), ('v2', 'v2', SKY), ('v3', 'v3', TEAL), ('parallel_alternative', 'Optuna (internal)', CORAL)]):
        y = 60 + i * 92
        v = summaries['robust_7'][key]
        x, z = scale(v), scale(0)
        cls = ('bar-x-right svg-glow-pulse' if key == 'v3' else 'bar-x-right') if v < 0 else 'bar-x'
        c.text(15, y + 12, label, 27, FOAM, 600)
        c.rect(min(x, z), y - 18, abs(x - z), 42, color, color, 5, cls=cls, delay=0.16 + i * 0.12)
        c.text(x - 12 if v < 0 else x + 12, y + 12, num(v), 29, color, 700, 'end' if v < 0 else 'start')
    return c.finish()


def lessons():
    c = Canvas('lessons', 'Three lessons: read the network live, anticipate and revise, learn from the worst case.')
    for i, (title, sub) in enumerate([('GENERALIZE', 'Read the live network'), ('ANTICIPATE', 'Act early, then revise'), ('WORST CASE', 'Reveals hidden failures')]):
        x = i * 475
        c.text(x + 220, 45, title, 28, VIOLET if i != 2 else ROSE, 700, 'middle')
        c.text(x + 220, 450, sub, 25, FOAM, 600, anchor='middle')
    for x, y in [(45, 195), (200, 125), (360, 225), (160, 340)]:
        c.line(200, 230, x, y, SKY, 3, cls='svg-draw', delay=0.18)
        c.circle(x, y, 14, FOAM, cls='svg-pop', delay=0.28)
    c.circle(200, 230, 27, TEAL, cls='svg-pop', delay=0.22)
    c.path('M510 280 H890', CORAL, 3, '8 10')
    c.cross(695, 280, r=18)
    arc = 'M510 280 Q700 50 890 280'
    c.path(arc, TEAL, 5, arrow=True, delay=0.28)
    c.sail_ship(arc, 630, 125, 140, dur=7.6, begin=-3.5)
    c.circle(1160, 235, 126, DEEP, SKY, cls='svg-pop', delay=0.32)
    c.line(1252, 327, 1345, 418, SKY, 12)
    c.ship(1035, 175, 125, drift=8, dur=4.4)
    for a, b in [(1160, 1170), (1195, 1245)]:
        c.shift_ship(a, b, 205, 70, loaded=False, dur=7.0)
    return c.finish()


def limitations():
    c = Canvas('limitations', 'Limitations: simulation only, about 17 CRL days lost in h3 recovery between measured days 120 and 210, and 4 of 10 scenarios with multiple seeds.')
    for i, (x, title, col) in enumerate([(0, 'SIMULATION', VIOLET), (485, 'RECOVERY COST', CORAL), (970, 'SEED COVERAGE', VIOLET)]):
        c.rect(x, 20, 430, 430, cls='svg-pop', delay=0.1 + i * 0.06)
        c.text(x + 215, 72, title, 26, col, 700, 'middle')
    c.path('M55 225 L200 140 L345 255 L145 325 Z', SKY, 4, cls='svg-draw', delay=0.20)
    c.flow_dot('M55 225 L200 140 L345 255 L145 325 Z', TEAL, r=5, dur=5.0)
    for x, y in [(55, 225), (200, 140), (345, 255), (145, 325)]:
        c.circle(x, y, 9, FOAM, cls='svg-pop', delay=0.28)
    c.text(215, 405, 'Not real operations', 24, FOAM, 600, anchor='middle')
    c.rect(560, 160, 280, 140, CORAL, CORAL, 6, cls='bar-y-up svg-glow-coral', delay=0.28)
    c.text(700, 245, '≈17 CRL d', 38, DEEP, 700, 'middle')
    c.text(700, 360, 'Days 120–210 (h3)', 24, FOAM, 600, anchor='middle')
    for i in range(10):
        x = 1035 + (i % 5) * 75
        y = 160 + (i // 5) * 92
        c.circle(x, y, 21, TEAL if i < 4 else DEEP, TEAL if i < 4 else LINE, cls='svg-pop', delay=0.24 + i * 0.04)
    c.text(1185, 360, '4 / 10', 54, TEAL, 700, 'middle')
    c.text(1185, 405, 'multi-seed', 24, FOAM, 600, anchor='middle')
    return c.finish()


def next_steps():
    c = Canvas('next-steps', 'Proposed experiments: sweep the nearly empty threshold 30 to 70 percent of usual load, test a zero post-disruption guard, run two seeds per scenario.')
    c.text(20, 40, '01  Light-vessel threshold', 28, VIOLET, 600)
    c.line(90, 130, 1310, 130, MIST, 3, cls='svg-draw', delay=0.14)
    c.flow_dot('M90 130 H1310', TEAL, r=6, dur=5.4)
    for i, pct in enumerate([30, 40, 50, 60, 70]):
        x = 90 + i * 305
        cur = pct == 50
        c.circle(x, 130, 12 if cur else 8, TEAL if cur else MIST, cls='svg-pop', delay=0.18 + i * 0.06)
        c.text(x, 178, f'{pct}%', 27, TEAL if cur else FOAM, 700 if cur else 500, 'middle')
    c.text(700, 210, 'current v3', 20, TEAL, anchor='middle')
    c.text(20, 290, '02  Post-guard', 28, ROSE, 600)
    c.tag(20, 320, '0.25 cycles', AMBER, 230, delay=0.30)
    c.line(262, 342, 340, 342, TEAL, 3, arrow=True, delay=0.38)
    c.tag(352, 320, '0 cycles', TEAL, 200, delay=0.44)
    c.text(775, 290, '03  ≥ 2 seeds / scenario', 28, VIOLET, 600)
    for i, label in enumerate(['r2', 'a1', 'a2', 'a3', 'a5', 'a6', 'a7', 'a8', 'h2', 'h3']):
        x = 795 + i * 59
        multi = label in ('r2', 'a1', 'a2', 'a6')
        c.text(x, 335, label, 19, FOAM, anchor='middle')
        c.circle(x, 368, 11, TEAL, TEAL, cls='svg-pop')
        c.circle(x, 408, 11, TEAL if multi else DEEP, TEAL if multi else AMBER, cls='svg-pop')
    c.text(1060, 465, '20 combinations minimum', 24, FOAM, 600, anchor='middle')
    return c.finish()


def closing():
    c = Canvas('closing', 'General, anticipate, replan, recover: minimizing CRL in days.', 220)
    route = 'M80 90 Q285 28 490 90 T900 90 T1320 90'
    c.path(route, TEAL, 5, arrow=True, delay=0.18)
    c.sail_ship(route, 635, 38, 120, dur=9.2, begin=-4.2, extra_begins=(-8.8,))
    for x, label in [(80, 'General'), (490, 'Anticipate'), (900, 'Replan'), (1320, 'Recover')]:
        c.port(x, 90, label)
    return c.finish()
