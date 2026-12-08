"""Omar's problem framing and Andrés's development story (decluttered)."""
from .svg import *


def welcome():
    c = Canvas('welcome', 'Three official rounds lead to the Blind Round; a vessel reroutes around a disruption to minimize CRL in days.', 300)
    rounds = [(150, 'Round 1', VIOLET), (575, 'Round 2', VIOLET), (1000, 'Round 3 · Blind', ROSE)]
    for idx, (x, label, col) in enumerate(rounds):
        c.tag(x, 6, label, color=col, width=250, delay=0.08 + idx * 0.08)
        if idx < 2:
            c.line(x + 262, 28, rounds[idx + 1][0] - 12, 28, PURPLE, 3, arrow=True, delay=0.14 + idx * 0.08)
    c.path('M90 202 C360 202 480 202 700 202 S1080 202 1310 202', CORAL, 4, '12 12')
    route = 'M90 202 C370 46 910 46 1310 202'
    c.path(route, TEAL, 6, arrow=True, delay=0.20)
    c.sail_ship(route, 615, 70, 160, dur=9.6, begin=-4.4, extra_begins=(-9.1,))
    c.port(90, 202, 'Disruption')
    c.port(1310, 202, 'Recovery')
    c.cross(700, 202, r=18)
    c.text(700, 288, 'Goal: minimize CRL (days)', 26, FOAM, 600, anchor='middle')
    return c.finish()


def challenge():
    c = Canvas('challenge', 'Discrete-event maritime simulation: closures and sailing-time multipliers disrupt cargo; four controllable decisions minimize CRL in days.')
    for i, (lab, col) in enumerate([('20 ports', VIOLET), ('37 berths', VIOLET), ('9 routes', VIOLET), ('41 vessels', ROSE)]):
        c.tag(20 + i * 215, 14, lab, color=col, width=195, delay=0.08 + i * 0.06)
    c.text(1380, 42, 'DISCRETE-EVENT SIMULATION', 19, VIOLET, 600, anchor='end')
    journey = 'M110 226 H420 Q680 48 920 226 H1285'
    c.path(journey, TEAL, 6, cls='svg-draw', delay=0.18)
    c.line(420, 226, 920, 226, CORAL, 4, '10 10')
    c.cross(670, 226, r=17)
    c.text(670, 300, 'Closures · ×Sailing time', 22, CORAL, 600, 'middle')
    c.sail_ship(journey, 215, 170, 120, dur=10.8, begin=-1.9)
    c.sail_ship(journey, 765, 108, 100, dur=10.8, begin=-7.1)
    for x, n in [(110, 'Origin'), (420, 'Port'), (920, 'Transfer'), (1285, 'Destination')]:
        c.port(x, 226, n)
    for idx, (n, label) in enumerate([('1', 'Berth priority'), ('2', 'Rerouting'), ('3', 'Booking'), ('4', 'Replanning')]):
        x = 20 + idx * 345
        c.rect(x, 360, 325, 100, cls='svg-fade-in', delay=0.24 + idx * 0.08)
        c.circle(x + 50, 410, 24, DEEP, PURPLE, cls='svg-pop', delay=0.28 + idx * 0.08)
        c.text(x + 50, 419, n, 24, VIOLET, 700, 'middle')
        c.text(x + 92, 419, label, 26, FOAM, 600)
    return c.finish()


def observations():
    c = Canvas('observations', 'Four observations: readable disruption plans, 0.4 to 7-day headways, about 3.5 percent utilization, and failed bookings that stall cargo.')
    for i, (x, y) in enumerate([(0, 0), (720, 0), (0, 260), (720, 260)]):
        c.rect(x, y, 680, 230, cls='svg-fade-in', delay=0.10 + i * 0.08)
    c.text(30, 44, '01  Readable plans', 27, VIOLET, 600)
    c.line(40, 130, 635, 130, MIST, 3, arrow=True, delay=0.18)
    c.rect(405, 92, 185, 64, CORAL, CORAL, 8, cls='svg-glow-coral')
    c.text(497, 132, 'Disruption', 22, DEEP, 700, 'middle')
    c.raw(f'<circle class="port-ping" cx="155" cy="130" r="10" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    c.circle(155, 130, 8, TEAL)
    c.flow_dot('M155 130 H400', TEAL, r=4, dur=3.0)
    c.text(155, 185, 'Act early', 22, TEAL, 600, anchor='middle')

    c.text(750, 44, '02  Uneven headways', 27, ROSE, 600)
    c.line(760, 150, 1360, 150, LINE, 3, cls='svg-draw', delay=0.22)
    for x, drift, dur in [(770, 10, 3.8), (850, 12, 4.1), (940, 10, 3.6), (1240, 24, 5.2)]:
        c.ship(x, 90, 95, drift=drift, dur=dur)
    c.text(1060, 205, '0.4 – 7 days (r2)', 24, AMBER, 600, anchor='middle')

    c.text(30, 304, '03  Low utilization', 27, VIOLET, 600)
    for i in range(200):
        c.rect(32 + (i % 25) * 15, 340 + (i // 25) * 14, 11, 10, TEAL if i < 7 else DEEP, LINE, 1, cls='svg-glow-pulse' if i < 7 else None)
    c.text(450, 420, '≈3.5%', 58, TEAL, 700)

    c.text(750, 304, '04  Booking stalls', 27, ROSE, 600)
    c.container(770, 365, 62)
    c.line(852, 386, 1000, 386, AMBER, 4, arrow=True, delay=0.30)
    c.flow_dot('M852 386 H995', AMBER, r=5, dur=2.4)
    c.cross(1048, 386, r=20)
    c.line(1090, 386, 1345, 386, MIST, 3, '8 10')
    c.text(1060, 450, 'Wait until disruption ends', 22, MIST, anchor='middle')
    return c.finish()


def loss():
    c = Canvas('loss', 'CRL in days sums one minus baseline ATT over strategy ATT across 72 five-day intervals; illustrative bars compare baseline, default and proposed strategy.')
    c.rect(150, 4, 1100, 70, DEEP, PURPLE, 12, cls='svg-fade-in', delay=0.06)
    c.text(700, 50, 'CRL = Σ [1 − ATT_base / ATT_strat] × 5 days', 30, FOAM, 600, anchor='middle')
    c.text(700, 110, 'ATT = TEU-weighted transport time (days) · illustrative', 20, MIST, anchor='middle')
    rows = [(140, 'Disruption-free baseline', 540, MIST), (205, 'Default, disrupted', 720, CORAL), (270, 'Our strategy, disrupted', 390, TEAL)]
    for idx, (y, title, w, col) in enumerate(rows):
        c.text(20, y + 30, title, 24, col if idx else FOAM, 600)
        c.rect(400, y + 4, w, 40, col, col, 7, cls='bar-x svg-glow-pulse' if col == TEAL else 'bar-x', delay=0.16 + idx * 0.12)
        c.flow_dot(f'M410 {y + 24} H{390 + w}', DEEP, r=4, dur=3.2 + idx * 0.9)
    c.line(120, 400, 1280, 400, MIST, 3, arrow=True, delay=0.30)
    c.circle(700, 400, 9, FOAM, cls='svg-pop', delay=0.40)
    c.text(700, 378, '0', 26, FOAM, 700, 'middle')
    c.text(350, 378, 'CRL < 0', 28, TEAL, 700, 'middle')
    c.text(350, 445, 'Better than baseline', 22, TEAL, anchor='middle')
    c.text(1050, 378, 'CRL > 0', 28, CORAL, 700, 'middle')
    c.text(1050, 445, 'Worse than baseline', 22, CORAL, anchor='middle')
    return c.finish()


def starting_point():
    c = Canvas('starting-point', 'The Round 2 tailored strategy only activates on the exact Round 2 schedule (minus 4.43 days CRL); elsewhere it falls back to default, averaging plus 33.30 days.')
    c.rect(30, 190, 285, 105, cls='svg-pop', delay=0.10)
    c.text(172, 252, 'New scenario', 28, FOAM, 600, 'middle')
    c.line(315, 242, 465, 242, SKY, 4, arrow=True, delay=0.22)
    c.path('M645 112 L830 242 L645 372 L465 242 Z', SKY, 3, fill=NAVY, cls='svg-pop', delay=0.28)
    c.text(647, 235, 'Round 2', 27, FOAM, 600, 'middle')
    c.text(647, 268, 'schedule?', 25, FOAM, 600, 'middle')
    c.path('M645 112 V65 H965', TEAL, 4, arrow=True, delay=0.40)
    c.text(805, 49, 'YES', 23, TEAL, 600, 'middle')
    c.path('M645 372 V425 H965', CORAL, 4, arrow=True, delay=0.46)
    c.text(805, 408, 'NO → default', 23, CORAL, 600, 'middle')
    c.flow_dot('M315 242 H465 L645 112 V65 H965', TEAL, r=5, dur=5.0, begin=-1.5)
    c.flow_dot('M315 242 H465 L645 372 V425 H965', CORAL, r=6, dur=3.6)
    c.rect(980, 10, 400, 140, stroke=TEAL, cls='svg-pop', delay=0.52)
    c.text(1180, 50, 'Tailored · r2', 25, TEAL, 600, 'middle')
    c.text(1180, 115, '−4.43 days', 46, TEAL, 700, 'middle')
    c.rect(980, 345, 400, 140, stroke=CORAL, cls='svg-pop svg-glow-coral', delay=0.58)
    c.text(1180, 385, 'Default · 7 scenarios', 25, CORAL, 600, 'middle')
    c.text(1180, 450, '+33.30 days', 46, CORAL, 700, 'middle')
    return c.finish()


def principles():
    c = Canvas('principles', 'Generality across networks, anticipation of disruptions, and safe per-module fallback.')
    for i, t in enumerate(['GENERALITY', 'ANTICIPATION', 'SAFE FAILURE']):
        c.text(220 + i * 480, 40, t, 28, VIOLET if i != 1 else ROSE, 600, 'middle')
    for idx, (dx, dy, names) in enumerate([(30, 115, ['A', 'B', 'C']), (210, 255, ['X', 'Y', 'Z'])]):
        for a, b in [((dx + 25, dy + 25), (dx + 175, dy + 25)), ((dx + 175, dy + 25), (dx + 90, dy + 100)), ((dx + 90, dy + 100), (dx + 25, dy + 25))]:
            c.line(*a, *b, SKY, 3, cls='svg-draw', delay=0.15 + idx * 0.14)
        for x, y, n in [(dx + 25, dy + 25, names[0]), (dx + 175, dy + 25, names[1]), (dx + 90, dy + 100, names[2])]:
            c.circle(x, y, 20, DEEP, SKY, cls='svg-pop', delay=0.22 + idx * 0.14)
            c.text(x, y + 7, n, 20, FOAM, anchor='middle')
        c.flow_dot(f'M{dx + 25} {dy + 25} L{dx + 175} {dy + 25} L{dx + 90} {dy + 100} Z', TEAL, r=4, dur=4.8, begin=-idx * 1.6)
    c.line(175, 215, 235, 265, TEAL, 3, arrow=True, delay=0.35)
    c.text(220, 455, 'No hardcoded names', 24, MIST, anchor='middle')
    c.line(500, 230, 900, 230, MIST, 3, arrow=True, delay=0.24)
    c.rect(740, 170, 115, 100, CORAL, CORAL, 8, cls='svg-glow-coral')
    c.path('M580 170 Q610 90 750 100', TEAL, 4, arrow=True, delay=0.36)
    c.sail_ship('M530 205 H585 Q620 95 755 100', 520, 160, 110, dur=6.8, begin=-1.2)
    c.text(700, 455, 'Act before delays', 24, MIST, anchor='middle')
    c.rect(1030, 130, 280, 80, stroke=CORAL, cls='svg-pop', delay=0.32)
    c.text(1170, 180, 'Module error', 25, CORAL, 600, 'middle')
    c.line(1170, 210, 1170, 300, CORAL, 3, arrow=True, delay=0.42)
    c.flow_dot('M1170 210 V300', TEAL, r=5, dur=2.6)
    c.rect(1030, 310, 280, 80, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.48)
    c.text(1170, 360, 'Default fallback', 25, TEAL, 600, 'middle')
    c.text(1170, 455, 'Others keep running', 24, MIST, anchor='middle')
    return c.finish()


def architecture():
    c = Canvas('architecture', 'One configuration and a shared state feed six modules with independent fallback switches; tracking or detour failure disables live prediction.')
    c.tag(525, 0, 'One configuration', color=VIOLET, width=350, delay=0.08)
    c.line(700, 44, 700, 96, PURPLE, 3, arrow=True, delay=0.16)
    c.rect(420, 100, 560, 95, stroke=PURPLE, cls='svg-pop', delay=0.22)
    c.text(700, 158, 'SHARED STATE', 32, VIOLET, 600, 'middle')
    c.text(700, 185, 'Routes · disruptions · vessel movements · caches', 20, MIST, anchor='middle')
    mods = [('Initialization', SKY), ('Detours', CORAL), ('Tracking', CORAL), ('Booking', TEAL), ('Replanning', TEAL), ('Spacing', TEAL)]
    for i, (label, color) in enumerate(mods):
        x = 15 + i * 233
        branch = f'M700 195 V235 H{x + 105} V275'
        c.path(branch, LINE, 2, cls='svg-draw', delay=0.28 + i * 0.05)
        c.flow_dot(branch, color, r=4, dur=3.8, begin=-i * 0.6)
        c.rect(x, 278, 210, 70, stroke=color, cls='svg-pop', delay=0.34 + i * 0.05)
        c.text(x + 105, 322, label, 23, color, 600, 'middle')
    c.path('M357 348 V405 H945', CORAL, 3, arrow=True, delay=0.60)
    c.path('M590 348 V405', CORAL, 3, cls='svg-draw', delay=0.60)
    c.flow_dot('M590 348 V405 H945', CORAL, r=5, dur=3.2)
    c.text(20, 450, 'Independent failure switches', 24, MIST)
    c.rect(960, 375, 420, 100, stroke=CORAL, cls='svg-pop svg-glow-coral', delay=0.66)
    c.text(1170, 418, 'Failure →', 23, CORAL, 600, 'middle')
    c.text(1170, 452, 'disable live prediction', 23, FOAM, anchor='middle')
    return c.finish()


def versions():
    c = Canvas('versions', 'From the Round 2 tailored strategy to Round 3 internal versions v1, v2 and v3, the final submission.')
    c.tag(140, 4, 'Round 2 tailored', color=AMBER, width=280, delay=0.06)
    c.line(430, 26, 490, 26, AMBER, 3, arrow=True, delay=0.12)
    c.tag(500, 4, 'Round 3: v1 → v2 → v3', color=VIOLET, width=420, delay=0.16)
    cols = [('v1', 'Arrival-time routing', VIOLET), ('v2', '+ Vessel spacing', VIOLET), ('v3 · FINAL', '+ Light-vessel recovery', ROSE)]
    for i, (title, label, col) in enumerate(cols):
        x = i * 475
        c.text(x + 220, 100, title, 30, col, 700, 'middle')
        c.text(x + 220, 450, label, 25, FOAM, 600, anchor='middle')
    c.path('M35 330 L195 165 L400 330', TEAL, 5, cls='svg-draw', delay=0.18)
    c.flow_dot('M35 330 L195 165 L400 330', AMBER, r=6, dur=3.8)
    c.line(35, 330, 400, 330, CORAL, 3, '8 10')
    c.port(35, 330, 'A')
    c.port(195, 165, 'B', below=False)
    c.port(400, 330, 'C')
    c.line(495, 330, 910, 330, LINE, 4, cls='svg-draw', delay=0.28)
    for x in [500, 615, 730, 845]:
        c.ship(x, 265, 75, drift=18, dur=4.4)
    c.line(965, 330, 1375, 330, LINE, 4, cls='svg-draw', delay=0.40)
    c.ship(970, 248, 120, drift=12, dur=4.8)
    for x_from, x_to in [(1095, 1110), (1125, 1205), (1155, 1300)]:
        c.shift_ship(x_from, x_to, 265, 75, loaded=False, dur=7.8)
    c.line(425, 265, 470, 265, TEAL, 3, arrow=True, delay=0.25)
    c.line(925, 265, 960, 265, TEAL, 3, arrow=True, delay=0.38)
    return c.finish()
