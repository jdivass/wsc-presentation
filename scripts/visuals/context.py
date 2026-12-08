"""Omar's problem framing and Andrés's development story."""
from .svg import *


def welcome():
    c = Canvas(
        'welcome',
        'Three official WSC 2026 competition rounds lead to the Blind Round, where a container vessel routes around disruptions to minimize Cumulative Resilience Loss in days.',
        300,
    )
    rounds = [
        (70, 360, 'Round 1 · Base simulator', VIOLET),
        (505, 370, 'Round 2 · Known disruptions', VIOLET),
        (950, 380, 'Round 3 · Blind final scenario', ROSE),
    ]
    for idx, (x, w, label, col) in enumerate(rounds):
        c.tag(x, 6, label, color=col, width=w, delay=0.08 + idx * 0.08)
        if idx < 2:
            x_end = rounds[idx + 1][0] - 10
            c.line(x + w + 10, 28, x_end, 28, PURPLE, 3, arrow=True, delay=0.14 + idx * 0.08)

    c.path('M90 202 C360 202 480 202 700 202 S1080 202 1310 202', CORAL, 4, '12 12')
    recovery_route = 'M90 202 C370 46 910 46 1310 202'
    c.path(recovery_route, TEAL, 6, arrow=True, delay=0.20)
    c.sail_ship(recovery_route, 615, 70, 160, dur=9.6, begin=-4.4, extra_begins=(-9.1,))
    c.port(90, 202, 'Disruption')
    c.port(1310, 202, 'Recovery')
    c.cross(700, 202, r=18)
    c.text(
        700,
        286,
        'Objective: Minimize Cumulative Resilience Loss — CRL (days) — under network disruptions',
        23,
        FOAM,
        600,
        anchor='middle',
    )
    return c.finish()


def challenge():
    c = Canvas(
        'challenge',
        'Discrete-event maritime simulation: port or berth closures and sailing-time multipliers disrupt shipping legs while four controllable decisions work to minimize CRL in days.',
    )
    c.tag(20, 14, '20 ports · 37 berths', color=VIOLET, width=255, delay=0.08)
    c.tag(290, 14, '9 service routes', color=VIOLET, width=225, delay=0.14)
    c.tag(530, 14, '41 vessels · 20 knots', color=ROSE, width=265, delay=0.20)
    c.tag(815, 14, 'Goal: Minimize CRL (days)', color=TEAL, width=325, delay=0.26)
    c.text(1380, 32, 'DISCRETE-EVENT', 17, VIOLET, 600, anchor='end')
    c.text(1380, 53, 'SIMULATION', 17, MIST, 600, anchor='end')

    journey = 'M110 226 H420 Q680 48 920 226 H1285'
    c.path(journey, TEAL, 6, cls='svg-draw', delay=0.18)
    c.line(420, 226, 920, 226, CORAL, 4, '10 10')
    c.cross(670, 226, r=17)
    c.text(670, 304, 'Disruptions: port/berth closures & sailing-time multipliers (×)', 20, CORAL, 600, 'middle')
    c.sail_ship(journey, 215, 170, 120, dur=10.8, begin=-1.9)
    c.sail_ship(journey, 765, 108, 100, dur=10.8, begin=-7.1)
    for x, n in [(110, 'Origin'), (420, 'Port call'), (920, 'Transshipment'), (1285, 'Destination')]:
        c.port(x, 226, n)
    c.container(85, 172)
    c.container(900, 172)

    decisions = [
        ('1', 'Berth allocation', 'Vessel priority at free berths'),
        ('2', 'Alternative routing', 'Service detours & vessel switches'),
        ('3', 'Cargo booking', 'Initial service & transfer chain'),
        ('4', 'Cargo replanning', 'Revise bookings before handling'),
    ]
    for idx, (n, label, detail) in enumerate(decisions):
        x = 20 + idx * 345
        c.rect(x, 342, 325, 134, cls='svg-fade-in', delay=0.24 + idx * 0.08)
        c.circle(x + 34, 384, 20, DEEP, PURPLE, cls='svg-pop', delay=0.28 + idx * 0.08)
        c.text(x + 34, 392, n, 22, VIOLET, 700, 'middle')
        c.text(x + 66, 391, label, 23, FOAM, 600)
        c.text(x + 20, 440, detail, 19, MIST)
    return c.finish()


def observations():
    c = Canvas(
        'observations',
        'Four simulator observations: readable run-time disruption plans, 7-day vessel releases producing 0.4 to 7.0 day headways in reference r2, roughly 3.5 percent vessel utilization in reference runs, and cargo postponed by failed bookings.',
    )
    for i, (x, y) in enumerate([(0, 0), (720, 0), (0, 260), (720, 260)]):
        c.rect(x, y, 680, 230, cls='svg-fade-in', delay=0.10 + i * 0.08)

    c.text(24, 36, '01  Run-time disruption plans are readable', 24, VIOLET, 600)
    c.line(40, 125, 635, 125, MIST, 3, arrow=True, delay=0.18)
    c.rect(405, 80, 185, 64, CORAL, CORAL, 8, cls='svg-glow-coral')
    c.text(497, 119, 'Disruption', 22, DEEP, 700, 'middle')
    c.raw(f'<circle class="port-ping" cx="155" cy="125" r="10" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    c.circle(155, 125, 8, TEAL)
    c.flow_dot('M155 125 H400', TEAL, r=4, dur=3.0)
    c.text(155, 174, 'Act ahead of time', 20, TEAL, 600, anchor='middle')
    c.text(497, 174, 'Active window (days)', 20, MIST, anchor='middle')
    c.text(640, 212, 'Simulation time (days) →', 17, MIST, anchor='end')

    c.text(744, 36, '02  7-day vessel releases ≠ even headways', 24, ROSE, 600)
    c.line(760, 146, 1360, 146, LINE, 3, cls='svg-draw', delay=0.22)
    for x, drift, dur in [(770, 10, 3.8), (850, 12, 4.1), (940, 10, 3.6), (1240, 24, 5.2)]:
        c.ship(x, 86, 95, drift=drift, dur=dur)
    c.text(885, 188, '0.4 days headway', 21, AMBER, 600, anchor='middle')
    c.text(1145, 188, 'up to 7.0 days', 21, AMBER, 600, anchor='middle')
    c.text(1060, 216, 'Observed in reference scenario (r2)', 17, MIST, anchor='middle')

    c.text(24, 296, '03  Timing dominates capacity in reference runs', 24, VIOLET, 600)
    for i in range(200):
        c.rect(
            32 + (i % 25) * 15,
            330 + (i // 25) * 14,
            11,
            10,
            TEAL if i < 7 else DEEP,
            LINE,
            1,
            cls='svg-glow-pulse' if i < 7 else None,
        )
    c.text(440, 386, '≈3.5%', 52, TEAL, 700)
    c.text(440, 422, 'vessel utilization', 22, FOAM, 600)
    c.text(440, 452, '(reference observations)', 18, MIST)

    c.text(744, 296, '04  Failed bookings postpone retries', 24, ROSE, 600)
    c.container(760, 352, 62)
    c.line(842, 373, 1000, 373, AMBER, 4, arrow=True, delay=0.30)
    c.flow_dot('M842 373 H995', AMBER, r=5, dur=2.4)
    c.cross(1048, 373, r=20)
    c.line(1090, 373, 1345, 373, MIST, 3, '8 10')
    c.text(1060, 434, 'False booking → waits until active disruption ends', 20, MIST, anchor='middle')
    c.text(1060, 464, 'Pending cargo age increases ATT (days)', 18, CORAL, anchor='middle')
    return c.finish()


def loss():
    c = Canvas(
        'loss',
        'Cumulative Resilience Loss formula in days and illustrative comparison among the disruption-free baseline, default under disruptions, and our proposed strategy under disruptions.',
    )
    c.rect(15, 4, 1370, 74, DEEP, PURPLE, 12, cls='svg-fade-in', delay=0.06)
    c.text(
        700,
        34,
        'CRL (days) = Σ [ 1 − ATT_baseline,i / ATT_strategy,i ] × Δt_i     (72 intervals × Δt_i = 5 days)',
        23,
        FOAM,
        600,
        anchor='middle',
    )
    c.text(
        700,
        64,
        'ATT (days): TEU-weighted Average Transport Time (completed + pending age) · TEU: twenty-foot equivalent unit',
        18,
        MIST,
        anchor='middle',
    )

    c.text(20, 107, 'Illustrative ATT comparison · same scenario ID + same random seed:', 19, VIOLET, 600)

    rows = [
        (124, 'Disruption-free baseline', 'Default strategy, no disruptions', 540, MIST, 'Reference ATT_baseline (days)', MIST),
        (192, 'Default under disruptions', 'Default strategy, with disruptions', 720, CORAL, 'Higher ATT → CRL > 0 days', CORAL),
        (260, 'Proposed strategy', 'Evaluated under same disruptions', 390, TEAL, 'Lower ATT → CRL < 0 days', TEAL),
    ]
    for idx, (y, title, sub, w, col, note, note_col) in enumerate(rows):
        c.text(20, y + 17, title, 22, col if idx > 0 else FOAM, 600)
        c.text(20, y + 41, sub, 17, MIST)
        bar_cls = 'bar-x svg-glow-pulse' if col == TEAL else 'bar-x'
        c.rect(420, y + 2, w, 40, col, col, 7, cls=bar_cls, delay=0.16 + idx * 0.12)
        c.flow_dot(f'M430 {y + 22} H{410 + w}', DEEP, r=4, dur=3.2 + idx * 0.9)
        c.text(435 + w, y + 29, note, 20, note_col, 600)

    c.line(120, 382, 1280, 382, MIST, 3, arrow=True, delay=0.30)
    c.circle(700, 382, 9, FOAM, cls='svg-pop', delay=0.40)
    c.text(700, 362, '0 days', 23, FOAM, 700, 'middle')
    c.text(700, 420, 'Zero cumulative loss', 19, FOAM, anchor='middle')

    c.text(350, 362, 'CRL < 0 days (negative)', 23, TEAL, 700, 'middle')
    c.text(350, 420, 'Better than disruption-free baseline', 20, TEAL, anchor='middle')

    c.text(1050, 362, 'CRL > 0 days (positive)', 23, CORAL, 700, 'middle')
    c.text(1050, 420, 'Worse than disruption-free baseline', 20, CORAL, anchor='middle')

    c.text(
        700,
        476,
        'Lower CRL is better · CRL (days) integrates relative ATT ratios over time (not direct delay days per container or %)',
        19,
        MIST,
        anchor='middle',
    )
    return c.finish()


def starting_point():
    c = Canvas(
        'starting-point',
        'The earlier Round 2 tailored strategy activates only on the exact Round 2 disruption schedule (minus 4.43 days CRL). Outside it, fallback to Default under disruptions averages plus 33.30 days CRL across seven team scenarios.',
    )
    c.rect(30, 185, 285, 115, cls='svg-pop', delay=0.10)
    c.text(172, 232, 'Incoming scenario', 26, FOAM, 600, 'middle')
    c.text(172, 268, 'ports · fleet · disruption plans', 20, MIST, anchor='middle')
    c.line(315, 242, 465, 242, SKY, 4, arrow=True, delay=0.22)
    c.path('M645 112 L830 242 L645 372 L465 242 Z', SKY, 3, fill=NAVY, cls='svg-pop', delay=0.28)
    c.text(647, 228, 'Exact Round 2', 25, FOAM, 600, 'middle')
    c.text(647, 262, '5-event schedule?', 24, FOAM, 600, 'middle')
    c.path('M645 112 V65 H965', TEAL, 4, arrow=True, delay=0.40)
    c.text(805, 49, 'YES (Round 2 only)', 21, TEAL, 600, 'middle')
    c.path('M645 372 V425 H965', CORAL, 4, arrow=True, delay=0.46)
    c.text(805, 408, 'NO → fallback', 21, CORAL, 600, 'middle')
    c.flow_dot('M315 242 H465 L645 112 V65 H965', TEAL, r=5, dur=5.0, begin=-1.5)
    c.flow_dot('M315 242 H465 L645 372 V425 H965', CORAL, r=6, dur=3.6)

    c.rect(980, 8, 400, 152, stroke=TEAL, cls='svg-pop', delay=0.52)
    c.text(1180, 44, 'Round 2 tailored strategy', 24, TEAL, 600, 'middle')
    c.text(1180, 102, '−4.43 days', 44, TEAL, 700, 'middle')
    c.text(1180, 139, 'CRL · Round 2 reference (seed 2026)', 19, MIST, anchor='middle')

    c.rect(980, 340, 400, 152, stroke=CORAL, cls='svg-pop svg-glow-coral', delay=0.58)
    c.text(1180, 376, 'Default under disruptions', 24, CORAL, 600, 'middle')
    c.text(1180, 434, '+33.30 days', 44, CORAL, 700, 'middle')
    c.text(1180, 471, 'Mean CRL · 7 team scenarios (seed 2026)', 19, MIST, anchor='middle')
    return c.finish()


def principles():
    c = Canvas(
        'principles',
        'Three design principles for Round 3: generality across unseen networks, anticipation of readable disruption windows, and safe per-module fallback that preserves execution continuity.',
    )
    for i, t in enumerate(['GENERALITY', 'ANTICIPATION', 'SAFE FAILURE']):
        c.text(220 + i * 480, 35, t, 26, VIOLET if i != 1 else ROSE, 600, 'middle')

    for idx, (dx, dy, names) in enumerate([(30, 115, ['A', 'B', 'C']), (210, 255, ['X', 'Y', 'Z'])]):
        for a, b in [
            ((dx + 25, dy + 25), (dx + 175, dy + 25)),
            ((dx + 175, dy + 25), (dx + 90, dy + 100)),
            ((dx + 90, dy + 100), (dx + 25, dy + 25)),
        ]:
            c.line(*a, *b, SKY, 3, cls='svg-draw', delay=0.15 + idx * 0.14)
        for x, y, n in [(dx + 25, dy + 25, names[0]), (dx + 175, dy + 25, names[1]), (dx + 90, dy + 100, names[2])]:
            c.circle(x, y, 20, DEEP, SKY, cls='svg-pop', delay=0.22 + idx * 0.14)
            c.text(x, y + 7, n, 20, FOAM, anchor='middle')
        c.flow_dot(f'M{dx + 25} {dy + 25} L{dx + 175} {dy + 25} L{dx + 90} {dy + 100} Z', TEAL, r=4, dur=4.8, begin=-idx * 1.6)
    c.line(175, 215, 235, 265, TEAL, 3, arrow=True, delay=0.35)
    c.text(220, 452, 'Read topology, fleet & demand live', 22, MIST, anchor='middle')

    c.line(500, 230, 900, 230, MIST, 3, arrow=True, delay=0.24)
    c.rect(740, 170, 115, 100, CORAL, CORAL, 8, cls='svg-glow-coral')
    anticipation_route = 'M530 205 H585 Q620 95 755 100'
    c.path('M580 170 Q610 90 750 100', TEAL, 4, arrow=True, delay=0.36)
    c.sail_ship(anticipation_route, 520, 160, 110, dur=6.8, begin=-1.2)
    c.text(600, 310, 'Prepare early', 24, TEAL, 600, 'middle')
    c.text(797, 310, 'Disruption', 24, CORAL, 600, 'middle')
    c.text(700, 452, 'Act days before voyages slow or close', 22, MIST, anchor='middle')

    c.rect(1015, 125, 305, 80, stroke=CORAL, cls='svg-pop', delay=0.32)
    c.text(1167, 174, 'Module exception', 24, CORAL, 600, 'middle')
    c.line(1167, 205, 1167, 295, CORAL, 3, arrow=True, delay=0.42)
    c.flow_dot('M1167 205 V295', TEAL, r=5, dur=2.6)
    c.rect(1015, 305, 305, 86, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.48)
    c.text(1167, 344, 'Local DefaultStrategy', 23, TEAL, 600, 'middle')
    c.text(1167, 373, 'fallback for that callback', 19, FOAM, anchor='middle')
    c.text(1167, 452, 'Preserves continuity (not optimality)', 22, MIST, anchor='middle')
    return c.finish()


def architecture():
    c = Canvas(
        'architecture',
        'One centralized parameter configuration and shared network state drive support and decision modules with independent fallback switches and explicit prediction dependencies.',
    )
    c.tag(480, 0, 'Centralized parameter configuration', color=VIOLET, width=440, delay=0.08)
    c.line(700, 44, 700, 96, PURPLE, 3, arrow=True, delay=0.16)
    c.rect(360, 100, 680, 108, stroke=PURPLE, cls='svg-pop', delay=0.22)
    c.text(700, 143, 'SHARED NETWORK STATE', 29, VIOLET, 600, 'middle')
    c.text(700, 181, 'Routes · active disruptions · vessel movements · routing caches', 21, MIST, anchor='middle')

    modules = [
        ('Initialization', 'support', SKY),
        ('Route detours', 'decision', CORAL),
        ('Live tracking', 'support', CORAL),
        ('Cargo booking', 'decision', TEAL),
        ('Replanning', 'decision', TEAL),
        ('Vessel spacing', 'decision', TEAL),
    ]
    for i, (label, kind, color) in enumerate(modules):
        x = 15 + i * 233
        branch = f'M700 208 V240 H{x + 105} V275'
        c.path(branch, LINE, 2, cls='svg-draw', delay=0.28 + i * 0.05)
        c.flow_dot(branch, color, r=4, dur=3.8, begin=-i * 0.6)
        c.rect(x, 278, 210, 74, stroke=color, cls='svg-pop', delay=0.34 + i * 0.05)
        c.text(x + 105, 312, label, 21, color, 600, 'middle')
        c.text(x + 105, 338, f'({kind} module)', 16, MIST, 'middle')

    c.path('M357 352 V398 H945', CORAL, 3, arrow=True, delay=0.60)
    c.path('M590 352 V398', CORAL, 3, cls='svg-draw', delay=0.60)
    c.flow_dot('M590 352 V398 H945', CORAL, r=5, dur=3.2)
    c.text(20, 418, 'Per-module switches (+ Berth priority) isolate exceptions to DefaultStrategy.', 21, FOAM)
    c.text(20, 454, 'Fallback guarantees valid execution, not optimal CRL.', 19, MIST)
    c.rect(955, 374, 430, 114, stroke=CORAL, cls='svg-pop svg-glow-coral', delay=0.66)
    c.text(1170, 408, 'Dependency: if detours or tracking fail', 21, CORAL, 600, 'middle')
    c.text(1170, 442, '→ disable live arrival prediction', 21, FOAM, anchor='middle')
    c.text(1170, 471, '→ clear cached routing trees', 21, FOAM, anchor='middle')
    return c.finish()


def versions():
    c = Canvas(
        'versions',
        'Transition from the earlier Round 2 tailored strategy to three internal Round 3 general versions: v1, v2, and v3 final Round 3 submission.',
    )
    c.tag(15, 4, 'Earlier: Round 2 tailored', color=AMBER, width=320, delay=0.06)
    c.line(345, 26, 405, 26, AMBER, 3, arrow=True, delay=0.12)
    c.tag(415, 4, 'Round 3 internal general versions:  v1  →  v2  →  v3 (Final submission)', color=VIOLET, width=970, delay=0.16)

    cols = [
        ('v1 · INITIAL GENERAL', 'Arrival-time routing & tracking', 'Detours · replanning · berth priority', VIOLET),
        ('v2 · FLEET SPACING', 'Temporal headway regulation', '+ Temporary delay paths & guards', VIOLET),
        ('v3 · FINAL SUBMISSION', 'Post-disruption recovery', '+ Light vessels (≤50% load) & 0.25-cycle guard', ROSE),
    ]
    for i, (title, label, sub, col) in enumerate(cols):
        x = i * 475
        c.text(x + 220, 86, title, 24, col, 700, 'middle')
        c.text(x + 220, 436, label, 23, FOAM, 600, anchor='middle')
        c.text(x + 220, 470, sub, 18, MIST, anchor='middle')

    c.path('M35 330 L195 165 L400 330', TEAL, 5, cls='svg-draw', delay=0.18)
    c.flow_dot('M35 330 L195 165 L400 330', AMBER, r=6, dur=3.8)
    c.line(35, 330, 400, 330, CORAL, 3, '8 10')
    c.port(35, 330, 'A')
    c.port(195, 165, 'B', below=False)
    c.port(400, 330, 'C')
    c.container(185, 218)

    c.line(495, 330, 910, 330, LINE, 4, cls='svg-draw', delay=0.28)
    for x in [500, 615, 730, 845]:
        c.ship(x, 265, 75, drift=18, dur=4.4)
    c.text(702, 215, 'Even headways (days)', 22, TEAL, 600, anchor='middle')

    c.line(965, 330, 1375, 330, LINE, 4, cls='svg-draw', delay=0.40)
    c.ship(970, 248, 120, drift=12, dur=4.8)
    for x_from, x_to in [(1095, 1110), (1125, 1205), (1155, 1300)]:
        c.shift_ship(x_from, x_to, 265, 75, loaded=False, dur=7.8)
    c.text(1180, 190, 'Protect loaded cargo', 22, AMBER, 600, anchor='middle')
    c.text(1180, 224, 'Space light vessels sooner', 22, TEAL, 600, anchor='middle')
    c.line(425, 265, 470, 265, TEAL, 3, arrow=True, delay=0.25)
    c.line(925, 265, 960, 265, TEAL, 3, arrow=True, delay=0.38)
    return c.finish()
