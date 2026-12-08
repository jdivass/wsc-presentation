"""Julián's four-stage strategy diagrams (decluttered)."""
from .svg import *


def understanding():
    c = Canvas('understanding', 'Illustrative berth closures in days: the port is closed only when all berths overlap; headway equals cycle days divided by vessels.')
    c.text(25, 40, 'Berth closures (illustrative)', 26, ROSE, 600)
    for i, (start, end) in enumerate([(230, 610), (335, 725), (440, 645)]):
        y = 90 + i * 74
        c.text(25, y + 24, f'Berth {i + 1}', 23, MIST)
        c.line(165, y + 14, 785, y + 14, LINE, 3)
        c.rect(start, y - 4, end - start, 36, CORAL, CORAL, 5, cls='bar-x', delay=0.16 + i * 0.10)
    c.axis(165, 785, 318, 0, 40, [0, 10, 20, 30, 40], title='Days')
    c.line(440, 74, 440, 395, CORAL, 2, '5 8')
    c.line(610, 74, 610, 395, CORAL, 2, '5 8')
    c.rect(415, 400, 220, 52, DEEP, CORAL, 6, cls='svg-pop svg-glow-coral', delay=0.48)
    c.text(525, 434, 'Port closed', 24, CORAL, 600, 'middle')
    c.text(1110, 40, 'Service cycle', 26, VIOLET, 600, 'middle')
    loop = 'M940 160 Q1100 42 1270 160 Q1360 285 1120 325 Q900 295 940 160'
    c.path(loop, SKY, 4, cls='svg-draw', delay=0.22)
    c.sail_ship(loop, 1050, 80, 95, dur=10.5, begin=-1.6)
    c.sail_ship(loop, 1240, 236, 82, dur=10.5, begin=-5.1)
    c.sail_ship(loop, 940, 266, 82, dur=10.5, begin=-8.6)
    for x, y, n, below in [(940, 160, 'A', False), (1270, 160, 'B', False), (1120, 325, 'C', True)]:
        c.port(x, y, n, below=below)
    c.text(1115, 440, 'Headway = cycle ÷ vessels', 25, TEAL, 600, 'middle')
    return c.finish()


def detours():
    c = Canvas('detours', 'Illustrative detour around a leg with a sailing-time multiplier, using up to 8 existing legs, activated 3 days early, accepted with at least 1 day net gain.')
    c.line(130, 250, 1170, 250, CORAL, 5, '12 10')
    c.flow_dot('M130 250 L1170 250', CORAL, r=5, dur=21.0, begin=-4.0)
    c.text(650, 295, 'Slow leg ×5 (illustrative)', 25, CORAL, 600, 'middle')
    path = 'M130 250 L420 114 L850 114 L1170 250'
    c.path(path, TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship(path, 585, 54, 115, dur=8.4, begin=-4.0, extra_begins=(-8.2,))
    for x, y, n in [(130, 250, 'A'), (420, 114, 'Port'), (850, 114, 'Port'), (1170, 250, 'B')]:
        c.port(x, y, n, below=y != 114)
    c.tag(470, 172, '≤ 8 existing legs', width=360, delay=0.34)
    c.text(1290, 150, 'Dijkstra', 30, VIOLET, 600, 'middle')
    for i, (label, col) in enumerate([('3 days early', TEAL), ('≥ 1 day gain', TEAL), ('Waiting cargo moves', AMBER)]):
        c.tag(40 + i * 450, 390, label, col, 410, delay=0.40 + i * 0.08)
    return c.finish()


def prediction():
    c = Canvas('prediction', 'Live tracking projects vessel calls 200 days ahead; after 60 arrivals, mean error above 1.5 days switches to an average model of 0.78 times headway.')
    c.rect(15, 20, 340, 200, cls='svg-pop', delay=0.10)
    c.text(185, 60, 'LEARN', 24, VIOLET, 600, 'middle')
    c.ship(35, 80, 100, drift=14, dur=4.0)
    c.text(150, 115, 'Queue delay', 22, FOAM, 600)
    c.ship(35, 150, 100, loaded=False, drift=18, dur=4.6)
    c.text(150, 185, 'Call duration', 22, FOAM, 600)
    c.line(370, 125, 465, 125, TEAL, 4, arrow=True, delay=0.22)
    c.flow_dot('M370 125 H460', TEAL, r=4, dur=2.2)
    c.text(490, 52, 'Project 200 days ahead', 28, VIOLET, 600)
    c.line(490, 212, 1365, 212, MIST, 3, arrow=True, delay=0.26)
    c.container(535, 145, 45)
    c.line(560, 190, 560, 265, AMBER, 2)
    c.text(560, 300, 'Cargo ready', 22, AMBER, 600, anchor='middle')
    c.ship(750, 142, 115, drift=-16, dur=4.4)
    c.line(810, 187, 810, 265, TEAL, 3)
    c.text(810, 300, 'First feasible vessel', 22, TEAL, 600, 'middle')
    c.ship(1115, 142, 115, loaded=False, drift=-14, dur=5.2)
    arc = 'M560 146 Q685 74 810 144'
    c.path(arc, TEAL, 4, arrow=True, delay=0.38)
    c.flow_dot(arc, AMBER, r=6, dur=2.8)
    c.rect(15, 365, 600, 105, stroke=AMBER, cls='svg-pop', delay=0.44)
    c.text(315, 405, 'After 60 arrivals', 25, AMBER, 600, 'middle')
    c.text(315, 445, 'Error > 1.5 days?', 25, FOAM, 600, anchor='middle')
    c.line(615, 418, 780, 418, AMBER, 3, arrow=True, delay=0.52)
    c.flow_dot('M615 418 H775', AMBER, r=5, dur=2.6)
    c.text(697, 400, 'YES', 21, AMBER, 600, 'middle')
    c.rect(795, 365, 590, 105, stroke=TEAL, cls='svg-pop', delay=0.58)
    c.text(1090, 405, 'Average model', 25, TEAL, 600, 'middle')
    c.text(1090, 445, 'Wait = 0.78 × headway', 25, FOAM, 600, anchor='middle')
    return c.finish()


def routing():
    c = Canvas('routing', 'Illustrative routing in days: direct service arrives day 9; a transfer path arrives day 6 and is selected.')
    c.path('M140 272 Q690 465 1245 272', MIST, 4, '9 10')
    c.flow_dot('M140 272 Q690 465 1245 272', MIST, r=4, dur=9.5)
    c.text(692, 410, 'Direct → arrive day 9', 26, MIST, anchor='middle')
    c.path('M140 272 L690 112 L1245 272', TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship('M140 272 L690 112', 335, 184, 105, dur=6.0, begin=-2.5)
    c.sail_ship('M690 112 L1245 272', 945, 184, 105, dur=6.0, begin=-5.5)
    c.port(140, 272, 'Origin · day 0')
    c.port(690, 112, 'Transfer', below=False)
    c.port(1245, 272, 'Destination')
    c.text(390, 160, 'Day 1 → 3', 24, TEAL, 600, 'middle')
    c.text(1005, 160, 'Day 4 → 6', 24, TEAL, 600, 'middle')
    c.tag(500, 230, 'Earliest: day 6', width=390, delay=0.36)
    c.tag(140, 450, 'Booking 1', SKY, 300, delay=0.44)
    c.tag(960, 450, 'Booking 2', TEAL, 300, delay=0.52)
    return c.finish()


def replanning():
    c = Canvas('replanning', 'Illustrative replanning: a 1.5-day saving is accepted with live prediction (1-day threshold) but rejected with the average model (2-day threshold).')
    c.container(35, 40, 66)
    c.ship(145, 20, 125, drift=22, dur=4.6)
    c.text(330, 80, 'Illustrative example', 24, MIST, 600)
    c.text(35, 190, 'Current', 26, MIST, 600)
    c.line(250, 180, 1150, 180, MIST, 5, arrow=True, delay=0.18)
    c.flow_dot('M250 180 H1140', MIST, r=5, dur=4.6)
    c.text(1170, 190, 'Day 10.0', 27, MIST, 600)
    c.text(35, 280, 'Candidate', 26, TEAL, 600)
    c.line(250, 270, 925, 270, TEAL, 5, arrow=True, delay=0.32)
    c.flow_dot('M250 270 H915', TEAL, r=6, dur=2.9)
    c.text(945, 280, 'Day 8.5', 27, TEAL, 600)
    c.line(925, 318, 1150, 318, AMBER, 3, cls='svg-draw', delay=0.46)
    c.text(1037, 355, '1.5 days saved', 26, AMBER, 700, 'middle')
    c.rect(35, 385, 635, 95, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.50)
    c.check(80, 432)
    c.text(115, 442, 'Live: ≥ 1 day → replan', 26, TEAL, 600)
    c.rect(730, 385, 640, 95, stroke=AMBER, cls='svg-pop', delay=0.58)
    c.cross(775, 432, AMBER)
    c.text(810, 442, 'Average: ≥ 2 days → keep', 26, AMBER, 600)
    return c.finish()


def berths():
    c = Canvas('berths', 'Illustrative berth priority: cargo TEU times age in hours plus wait hours times 3,612; vessel A scores 8,412 and gets the berth.')
    c.text(700, 45, 'Σ (TEU × age h) + wait h × 3,612', 30, FOAM, 600, 'middle')
    for idx, (y, name, teu, age, cargo, total, color) in enumerate([(175, 'A', 100, 48, 4800, 8412, TEAL), (320, 'B', 200, 12, 2400, 6012, MIST)]):
        c.ship(20, y - 55, 145, drift=10, dur=4.2 + idx * 0.7)
        c.text(185, y - 10, f'Vessel {name}', 26, color, 600)
        c.text(185, y + 24, f'{teu} TEU · {age} h', 22, MIST)
        c.rect(470, y - 44, cargo / 22, 42, color, color, 5, cls='bar-x', delay=0.18 + idx * 0.14)
        c.rect(470 + cargo / 22, y - 44, 3612 / 22, 42, SKY, SKY, 5, cls='bar-x', delay=0.28 + idx * 0.14)
        c.text(1010, y - 8, f'{total:,}', 36, color, 700, 'end')
    c.path('M1030 165 H1140 V250', TEAL, 5, arrow=True, delay=0.45)
    c.flow_dot('M1030 165 H1140 V250', TEAL, r=5, dur=2.6)
    c.rect(1120, 260, 260, 120, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.52)
    c.shift_ship(1080, 1175, 272, 148, y_from=198, dur=7.2)
    c.text(1250, 420, 'Berth → A', 26, TEAL, 600, 'middle')
    c.rect(40, 440, 24, 24, TEAL, TEAL, 3)
    c.text(78, 460, 'Cargo', 23, MIST)
    c.rect(220, 440, 24, 24, SKY, SKY, 3)
    c.text(258, 460, 'Wait', 23, MIST)
    return c.finish()


def spacing():
    c = Canvas('spacing', 'Schematic: bunched vessels create long waits; a temporary delay path evens temporal headways in days.')
    c.text(25, 42, 'Before: bunched', 28, CORAL, 600)
    c.line(60, 150, 1335, 150, LINE, 4, cls='svg-draw', delay=0.14)
    for x, drift in [(60, 8), (165, 10), (270, 8), (1155, 16)]:
        c.ship(x, 80, 105, drift=drift, dur=3.8)
    c.line(400, 118, 1110, 118, CORAL, 3, arrow=True, delay=0.26)
    c.text(752, 100, 'Long gap', 24, CORAL, 600, anchor='middle')
    c.text(25, 232, 'After: even headways', 28, VIOLET, 600)
    c.line(60, 335, 1335, 335, LINE, 4, cls='svg-draw', delay=0.30)
    for x_from, x_to in [(60, 60), (165, 415), (270, 765), (1155, 1115)]:
        c.shift_ship(x_from, x_to, 265, 105, dur=8.0)
    c.path('M240 150 Q300 230 460 265', TEAL, 3, '8 7', arrow=True)
    for i, (label, col) in enumerate([('≥ 1.5 d gap', TEAL), ('≤ 2.5 d delay', TEAL), ('0.5-cycle cooldown', TEAL), ('Pause near disruptions', CORAL)]):
        c.tag(15 + i * 345, 420, label, col, 325, delay=0.40 + i * 0.06)
    return c.finish()


def recovery():
    c = Canvas('recovery', 'After the 40-day Tanger Med closure, 7 of 8 vessels left within 2 days, most nearly empty; v3 spaces vessels at or below 50 percent of usual load after 0.25 cycles.')
    c.text(20, 40, 'Observed (h3): 7 of 8 vessels in < 2 days', 26, CORAL, 600)
    c.line(30, 180, 1015, 180, LINE, 4, cls='svg-draw', delay=0.14)
    c.line(1090, 180, 1375, 180, LINE, 4, cls='svg-draw', delay=0.22)
    c.ship(38, 92, 155, drift=10, dur=4.4)
    c.text(122, 232, '4,284 TEU', 25, AMBER, 700, 'middle')
    for x in [255, 368, 481, 594, 707, 820]:
        c.ship(x, 125, 90, loaded=False, drift=7, dur=3.6)
    c.text(595, 232, '6–135 TEU each', 25, TEAL, 600, 'middle')
    c.path('M1025 166 l15 28 l15 -28 l15 28', MIST, 3)
    c.ship(1190, 95, 145, drift=10, dur=4.8)
    c.text(1268, 232, '+40 days', 25, MIST, 600, 'middle')
    c.text(20, 300, 'v3 response (schematic)', 26, VIOLET, 600)
    c.line(45, 416, 1365, 416, LINE, 4, cls='svg-draw', delay=0.32)
    c.ship(38, 342, 155, drift=18, dur=4.6)
    for x_from, x_to in [(255, 290), (368, 490), (481, 690), (594, 890), (707, 1090), (820, 1270)]:
        c.shift_ship(x_from, x_to, 366, 90, loaded=False, dur=8.4)
    c.text(650, 470, '≤ 50% usual load', 25, TEAL, 600, 'middle')
    c.text(1190, 470, '0.25-cycle guard', 25, TEAL, 600, 'middle')
    return c.finish()
