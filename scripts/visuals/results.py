"""Marcelo's reported results, with data-backed axes and clearly separated sets."""
from .svg import *


def reference(rows):
    c = Canvas(
        'reference-results',
        'Official Round 2 reference scenario (r2, seed 2026) Cumulative Resilience Loss in days: Default under disruptions plus 34.57, v1 minus 15.94, v2 minus 21.35, v3 minus 28.61, with earlier Round 2 tailored strategy at minus 4.43 days.',
    )
    row = next(r for r in rows if r['scenario'] == 'r2' and r['seed'] == 2026)
    yy = c.y_axis(125, 58, 402, -35, 45, [-30, -20, -10, 0, 10, 20, 30, 40], title='Cumulative Resilience Loss (days)')
    zero = yy(0)
    c.line(125, zero, 1355, zero, MIST, 2)
    c.text(1355, zero - 10, '0 days · disruption-free baseline', 18, MIST, anchor='end')
    c.text(1355, 32, 'Official Round 2 reference (r2) · seed 2026', 20, VIOLET, 600, anchor='end')

    bars = [
        (285, 'default', 'Default (disrupted)', CORAL),
        (595, 'original', 'v1 (initial general)', SKY),
        (905, 'v2', 'v2 (+ spacing)', SKY),
        (1215, 'v3', 'v3 (final Round 3)', TEAL),
    ]
    for i, (x, key, label, col) in enumerate(bars):
        value = row[key]
        end = yy(value)
        bar_cls = 'bar-y-up' if value > 0 else ('bar-y-down svg-glow-pulse' if key == 'v3' else 'bar-y-down')
        c.rect(x - 82, min(zero, end), 164, abs(end - zero), col, col, 6, cls=bar_cls, delay=0.16 + i * 0.12)
        c.text(x, end + (-16 if value > 0 else 38), f'{num(value)} d', 34, col, 700, 'middle')
        c.text(x, 464, label, 23, FOAM, 600, 'middle')

    tailored = yy(-4.43)
    c.line(125, tailored, 1355, tailored, AMBER, 2, '8 7')
    c.text(755, tailored + 24, 'Earlier Round 2 tailored strategy: −4.43 days (separate reference)', 19, AMBER, 600, anchor='middle')
    return c.finish()


def scenarios(rows):
    c = Canvas(
        'scenario-results',
        'Disruption scenarios at seed 2026 in CRL days: hub closure a2 improves from plus 83.55 to minus 35.26, scarce fleet a3 from plus 17.42 to minus 108.86, and stress case h3 from plus 123.13 (v2 plus 40.54) to minus 4.27 days.',
    )
    c.text(10, 26, 'Coral: Default under disruptions · Amber: v2 · Teal: v3 (final) · seed 2026', 20, MIST)
    scale = c.axis(
        390,
        1320,
        412,
        -125,
        140,
        [-100, -50, 0, 50, 100],
        title='Cumulative Resilience Loss — CRL (days)   ·   ← lower is better',
    )
    c.line(scale(0), 42, scale(0), 404, MIST, 2, '6 7')
    c.text(scale(0), 56, '0 d (baseline)', 17, MIST, anchor='middle')

    cases = [
        ('a2', 'Hub closure (a2)', '18-day Singapore closure'),
        ('a3', 'Scarce fleet (a3)', '72% fleet · ×1.40 demand'),
        ('h3', 'Long closure + overlap (h3)', '40-day Tanger Med + S5'),
    ]
    for i, (key, label, sub) in enumerate(cases):
        y = 105 + i * 118
        r = next(x for x in rows if x['scenario'] == key and x['seed'] == 2026)
        c.text(10, y + 2, label, 25, FOAM, 600)
        c.text(10, y + 28, sub, 18, MIST)
        c.line(scale(r['default']), y, scale(r['v3']), y, LINE, 7, cls='svg-draw', delay=0.18 + i * 0.14)
        c.flow_dot(f'M{scale(r["default"]):.1f} {y} L{scale(r["v3"]):.1f} {y}', TEAL, r=5, dur=3.4, begin=-i * 1.1)
        for version, color in [('default', CORAL), ('v3', TEAL)]:
            x = scale(r[version])
            if version == 'v3':
                c.raw(f'<circle class="port-ping" cx="{x:.1f}" cy="{y}" r="12" fill="none" stroke="{TEAL}" stroke-width="2"/>')
            c.circle(x, y, 11, color, cls='svg-pop', delay=0.24 + i * 0.14)
            c.text(x, y - 22, f'{num(r[version])} d', 25, color, 700, 'middle')
        if key == 'h3':
            c.circle(scale(r['v2']), y, 8, AMBER, cls='svg-pop', delay=0.52)
            c.text(scale(r['v2']), y + 34, f'v2: {num(r["v2"])} d', 21, AMBER, 600, anchor='middle')
    return c.finish()


def all_runs(rows, summaries):
    c = Canvas(
        'summary',
        'Set A — all 15 scenario-seed combinations comparing v2 and v3 in CRL days: every combination lowers CRL and increases completed TEU, improving mean CRL from minus 24.00 to minus 39.43 days (15.43 CRL days).',
    )
    c.text(15, 28, 'Set A · 15 scenario–seed combinations (v2 vs. v3)', 24, VIOLET, 600)
    c.text(1380, 28, 'Gray: v2 · Teal: v3 · downward slope = lower CRL (days)', 20, TEAL, 600, anchor='end')

    yy = c.y_axis(105, 62, 322, -115, 45, [-100, -50, 0, 40], title='CRL (days)')
    c.line(105, yy(0), 1375, yy(0), MIST, 1.5, '5 7')

    c.text(98, 355, 'Scenario ID', 15, VIOLET, 600, anchor='end')
    c.text(98, 378, 'Seed ID', 15, MIST, anchor='end')

    for i, row in enumerate(rows):
        x = 128 + i * 83
        c.line(x, yy(row['v2']), x + 36, yy(row['v3']), TEAL, 3, cls='svg-draw', delay=0.10 + i * 0.04)
        c.circle(x, yy(row['v2']), 5, MIST)
        c.circle(x + 36, yy(row['v3']), 6, TEAL, cls='svg-pop svg-glow-pulse', delay=0.16 + i * 0.04)
        c.text(x + 18, 355, row['scenario'], 17, FOAM, 600, anchor='middle')
        c.text(x + 18, 378, str(row['seed']), 16, MIST, anchor='middle')

    c.tag(15, 418, '15 / 15 lower CRL (days)', width=360, delay=0.55)
    c.tag(395, 418, '15 / 15 more completed TEU', width=410, delay=0.63)
    s = summaries['mean_15']
    diff = s['v3'] - s['v2']
    c.text(1110, 428, 'Set A Mean CRL (15 combinations)', 20, MIST, anchor='middle')
    c.text(1110, 468, f'{num(s["v2"])} → {num(s["v3"])} days', 31, TEAL, 700, 'middle')
    c.text(1110, 494, f'Mean improvement: {abs(diff):.2f} CRL days', 18, FOAM, anchor='middle')
    return c.finish()


def common(summaries):
    c = Canvas(
        'common-results',
        'Set B — 11 common scenario-seed combinations across v1, v2, and v3 on a shared CRL (days) vertical scale: mean CRL improves from minus 16.67 to minus 28.62 to minus 42.73 days, and worst-case CRL improves from plus 48.05 to plus 40.54 to minus 4.27 days.',
    )
    yy = c.y_axis(105, 78, 372, -50, 55, [-50, -25, 0, 25, 50], title='CRL (days)')

    panels = [
        ('mean_11', 'MEAN CRL (days)', 135, VIOLET),
        ('worst_11', 'WORST-CASE CRL (days)', 775, ROSE),
    ]
    for j, (key, title, start, hcol) in enumerate(panels):
        c.text(start + 270, 42, title, 26, hcol, 700, 'middle')
        c.line(start + 20, yy(0), start + 540, yy(0), MIST, 2, '6 7')
        c.text(start + 548, yy(0) + 6, '0 d', 18, MIST)
        data = summaries[key]
        xs = [start + 80, start + 275, start + 470]
        vals = [data[k] for k in ['original', 'v2', 'v3']]
        for i in range(2):
            c.line(xs[i], yy(vals[i]), xs[i + 1], yy(vals[i + 1]), TEAL, 4, cls='svg-draw', delay=0.20 + j * 0.16 + i * 0.22)
        c.flow_dot(f'M{xs[0]} {yy(vals[0]):.1f} L{xs[1]} {yy(vals[1]):.1f} L{xs[2]} {yy(vals[2]):.1f}', TEAL, r=5, dur=3.8, begin=-j * 1.4)
        c.raw(f'<circle class="port-ping" cx="{xs[2]}" cy="{yy(vals[2]):.1f}" r="12" fill="none" stroke="{TEAL}" stroke-width="2"/>')
        for idx, (x, v, label) in enumerate(zip(xs, vals, ['v1', 'v2', 'v3'])):
            col = TEAL if v < 0 else CORAL
            c.circle(x, yy(v), 10, col, cls='svg-pop', delay=0.16 + j * 0.16 + idx * 0.18)
            offset = 40 if (j == 1 and idx == 2) else (-20 if v >= -35 else -18)
            c.text(x, yy(v) + offset, f'{num(v)} d', 29, col, 700, 'middle')
            c.text(x, 422, label, 25, FOAM, 600, 'middle')

    c.text(
        720,
        480,
        'Set B · Same 11 common scenario–seed combinations for v1, v2 and v3 · shared CRL (days) scale',
        22,
        MIST,
        anchor='middle',
    )
    return c.finish()


def robust(summaries):
    c = Canvas(
        'robust-results',
        'Set C — Robust score R in days across seven team scenarios (a1 to a3, a5 to a8) at seed 2026: v1 minus 8.68, v2 minus 23.45, v3 minus 37.08, and internal parallel Optuna benchmark plus 4.18 days.',
    )
    scale = c.axis(
        420,
        1325,
        408,
        -42,
        10,
        [-40, -30, -20, -10, 0, 10],
        title='Robust score R (days)   ·   Set C: 7 team scenarios (a1–a3, a5–a8), seed 2026',
    )
    c.line(scale(0), 22, scale(0), 400, MIST, 2, '6 7')
    rows_meta = [
        ('original', 'v1 (initial general)', SKY),
        ('v2', 'v2 (+ vessel spacing)', SKY),
        ('v3', 'v3 (final Round 3)', TEAL),
        ('parallel_alternative', 'Internal Optuna benchmark', CORAL),
    ]
    for i, (key, label, color) in enumerate(rows_meta):
        y = 54 + i * 92
        v = summaries['robust_7'][key]
        x = scale(v)
        z = scale(0)
        bar_cls = ('bar-x-right svg-glow-pulse' if key == 'v3' else 'bar-x-right') if v < 0 else 'bar-x'
        c.text(15, y + 13, label, 24, FOAM, 600)
        if key == 'parallel_alternative':
            c.text(15, y + 37, '(parallel internal tuning, not a rival team)', 16, MIST)
        c.rect(min(x, z), y - 16, abs(x - z), 38, color, color, 5, cls=bar_cls, delay=0.16 + i * 0.12)
        c.text(x - 12 if v < 0 else x + 12, y + 12, f'{num(v)} d', 28, color, 700, 'end' if v < 0 else 'start')

    c.text(
        700,
        496,
        'R (days) = μ + 0.35 σ + 0.25 (L_max − μ)   ·   σ = population std dev (days)   ·   lower is better',
        19,
        VIOLET,
        600,
        anchor='middle',
    )
    return c.finish()


def lessons():
    c = Canvas(
        'lessons',
        'Three benchmark-backed lessons: read the current network live, anticipate readable disruptions and revise plans, and inspect worst-case recovery departures.',
    )
    for i, (title, sub) in enumerate([
        ('GENERALITY', 'Read topology & state live'),
        ('ANTICIPATE + REVISE', 'Prepare early, replan with thresholds'),
        ('LEARN FROM THE WORST', 'Inspect post-closure departures'),
    ]):
        x = i * 475
        c.text(x + 220, 40, title, 25, VIOLET if i != 2 else ROSE, 600, 'middle')
        c.text(x + 220, 438, sub, 22, FOAM, 600, anchor='middle')

    for x, y in [(45, 195), (200, 125), (360, 225), (160, 340)]:
        c.line(200, 230, x, y, SKY, 3, cls='svg-draw', delay=0.18)
        c.circle(x, y, 14, FOAM, cls='svg-pop', delay=0.28)
    c.raw(f'<circle class="port-ping" cx="200" cy="230" r="27" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    c.circle(200, 230, 27, TEAL, cls='svg-pop', delay=0.22)
    c.path('M80 100 Q190 20 335 100', TEAL, 3, arrow=True, delay=0.34)

    c.path('M510 280 H890', CORAL, 3, '8 10')
    c.cross(695, 280, r=18)
    detour_arc = 'M510 280 Q700 50 890 280'
    c.path(detour_arc, TEAL, 5, arrow=True, delay=0.28)
    c.sail_ship(detour_arc, 630, 125, 140, dur=7.6, begin=-3.5)

    c.circle(1160, 235, 126, DEEP, SKY, cls='svg-pop', delay=0.32)
    c.line(1252, 327, 1345, 418, SKY, 12)
    c.ship(1035, 175, 125, drift=8, dur=4.4)
    for x_from, x_to in [(1160, 1170), (1195, 1245)]:
        c.shift_ship(x_from, x_to, 205, 70, loaded=False, dur=7.0)
    c.text(1170, 300, '≤50% usual load', 21, AMBER, 600, 'middle')
    c.text(700, 484, 'Findings validated across the 10-scenario discrete-event benchmark (not universal guarantees)', 19, MIST, anchor='middle')
    return c.finish()


def limitations():
    c = Canvas(
        'limitations',
        'Three explicit limitations: simulated benchmark rather than real maritime operations, roughly 17 CRL days lost between measurement days 120 and 210 in h3 recovery, and 4 of 10 scenarios tested with multiple random seeds.',
    )
    c.rect(0, 30, 430, 410, cls='svg-pop', delay=0.10)
    c.text(215, 78, 'SIMULATED BENCHMARK', 24, VIOLET, 600, 'middle')
    c.path('M55 225 L200 140 L345 255 L145 325 Z', SKY, 4, cls='svg-draw', delay=0.20)
    c.flow_dot('M55 225 L200 140 L345 255 L145 325 Z', TEAL, r=5, dur=5.0)
    for x, y in [(55, 225), (200, 140), (345, 255), (145, 325)]:
        c.circle(x, y, 9, FOAM, cls='svg-pop', delay=0.28)
    c.text(215, 382, 'Discrete-event simulation evidence', 20, FOAM, 600, anchor='middle')
    c.text(215, 412, '(not real maritime operations)', 18, MIST, anchor='middle')

    c.rect(455, 30, 490, 410, cls='svg-pop', delay=0.16)
    c.text(700, 78, 'STRESS-CASE RECOVERY (h3)', 24, CORAL, 600, 'middle')
    c.line(490, 295, 910, 295, MIST, 3)
    c.rect(555, 155, 290, 140, CORAL, CORAL, 6, cls='bar-y-up svg-glow-coral', delay=0.28)
    c.text(700, 212, '≈17 CRL days', 35, DEEP, 700, 'middle')
    c.text(700, 252, 'lost during recovery window', 19, DEEP, 600, anchor='middle')
    c.text(555, 334, 'Meas. day 120', 20, FOAM, 600, anchor='middle')
    c.text(845, 334, 'Meas. day 210', 20, FOAM, 600, anchor='middle')
    c.text(700, 382, 'Counted after 140-day warm-up', 19, MIST, anchor='middle')
    c.text(700, 412, '(reported interval total, not time series)', 17, MIST, anchor='middle')

    c.rect(970, 30, 430, 410, cls='svg-pop', delay=0.22)
    c.text(1185, 78, 'MULTI-SEED COVERAGE', 24, VIOLET, 600, 'middle')
    for i in range(10):
        x = 1035 + (i % 5) * 75
        y = 152 + (i // 5) * 92
        c.circle(
            x,
            y,
            21,
            TEAL if i < 4 else DEEP,
            TEAL if i < 4 else LINE,
            cls='svg-pop svg-glow-pulse' if i < 4 else 'svg-pop',
            delay=0.24 + i * 0.04,
        )
    c.text(1185, 344, '4 / 10', 56, TEAL, 700, 'middle')
    c.text(1185, 384, 'scenarios with ≥ 2 random seeds', 20, FOAM, 600, anchor='middle')
    c.text(1185, 414, '(15 scenario–seed combinations total)', 18, MIST, anchor='middle')
    return c.finish()


def next_steps():
    c = Canvas(
        'next-steps',
        'Proposed future experiments: sweep the nearly empty threshold across 30, 40, 50 (current v3), 60, and 70 percent of usual departure load; test 0 route cycles post-disruption protection while keeping pre-disruption protection; and test at least 2 random seeds per scenario (minimum 20 combinations, or 21 total adding 6 runs to existing 15).',
    )
    c.text(20, 34, '01  Nearly empty threshold (% of usual departure load · proposed sweep)', 26, VIOLET, 600)
    c.line(90, 128, 1310, 128, MIST, 3, cls='svg-draw', delay=0.14)
    c.flow_dot('M90 128 H1310', TEAL, r=6, dur=5.4)
    for i, pct in enumerate([30, 40, 50, 60, 70]):
        x = 90 + i * 305
        is_curr = pct == 50
        if is_curr:
            c.raw(f'<circle class="port-ping" cx="{x}" cy="128" r="14" fill="none" stroke="{TEAL}" stroke-width="2"/>')
        c.circle(x, 128, 12 if is_curr else 8, TEAL if is_curr else MIST, cls='svg-pop', delay=0.18 + i * 0.06)
        c.text(x, 172, f'{pct}%', 25, TEAL if is_curr else FOAM, 700 if is_curr else 500, 'middle')
        c.text(x, 198, 'Current v3' if is_curr else 'Proposed', 17, TEAL if is_curr else MIST, 'middle')
    c.text(700, 92, 'Delivered v3 setting: 50% of usual departure load (TEU)', 21, TEAL, 600, anchor='middle')

    c.text(20, 260, '02  Post-disruption guard (route cycles)', 25, ROSE, 600)
    c.tag(20, 294, '0.25 cycles (v3)', AMBER, 265, delay=0.30)
    c.line(298, 316, 402, 316, TEAL, 3, arrow=True, delay=0.38)
    c.flow_dot('M298 316 H397', TEAL, r=5, dur=2.5)
    c.tag(415, 294, 'Test 0 cycles (proposed)', TEAL, 320, delay=0.44)
    c.text(20, 382, 'Post-disruption guard only;', 20, FOAM)
    c.text(20, 412, 'keep pre-disruption guard (1.5 cycles + 10 days)', 19, MIST)

    c.text(775, 260, '03  ≥ 2 random seeds per scenario (proposed)', 25, VIOLET, 600)
    for i, label in enumerate(['r2', 'a1', 'a2', 'a3', 'a5', 'a6', 'a7', 'a8', 'h2', 'h3']):
        x = 795 + i * 59
        has_multi = label in ('r2', 'a1', 'a2', 'a6')
        c.text(x, 304, label, 18, FOAM if has_multi else MIST, 600 if has_multi else 400, anchor='middle')
        c.circle(x, 338, 11, TEAL, TEAL, cls='svg-pop', delay=0.30 + i * 0.03)
        c.circle(x, 380, 11, TEAL if has_multi else DEEP, TEAL if has_multi else AMBER, cls='svg-pop', delay=0.35 + i * 0.03)
    c.text(775, 434, 'Min target: 20 combinations (10 scenarios × 2 seeds)', 20, FOAM, 600)
    c.text(775, 464, '21 total adding 6 missing second-seed runs to existing 15', 18, MIST)
    return c.finish()


def closing():
    c = Canvas(
        'closing',
        'A continuous route links a general strategy, anticipation, replanning and recovery to minimize Cumulative Resilience Loss in days.',
        220,
    )
    closing_route = 'M80 90 Q285 28 490 90 T900 90 T1320 90'
    c.path(closing_route, TEAL, 5, arrow=True, delay=0.18)
    c.sail_ship(closing_route, 635, 38, 120, dur=9.2, begin=-4.2, extra_begins=(-8.8,))
    for x, label in [(80, 'General'), (490, 'Anticipate'), (900, 'Replan'), (1320, 'Recover')]:
        c.port(x, 90, label)
    c.text(
        700,
        198,
        'Objective: Minimize Cumulative Resilience Loss — CRL (days) — under unseen disruptions',
        22,
        FOAM,
        600,
        anchor='middle',
    )
    return c.finish()
