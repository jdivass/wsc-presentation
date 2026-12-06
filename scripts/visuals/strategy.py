"""Julián's four-stage explanation: concrete network and scheduling diagrams."""
from .svg import *


def understanding():
    c = Canvas('understanding', 'A port is fully closed only when all berth-closure windows overlap. Route intervals come from loop duration divided by the number of vessels.')
    c.text(30, 35, 'Read closure windows by berth', 27, ROSE, 600)
    for i, (start, end) in enumerate([(220, 620), (330, 730), (440, 650)]):
        y = 100 + i * 85
        c.text(25, y + 28, f'Berth {i + 1}', 23, MIST)
        c.line(170, y + 15, 780, y + 15, LINE, 3)
        c.rect(start, y - 5, end - start, 40, CORAL, CORAL, 5, cls='bar-x', delay=0.16 + i * 0.10)
    c.rect(440, 330, 180, 55, DEEP, CORAL, 6, cls='svg-pop svg-glow-coral', delay=0.48)
    c.line(440, 75, 440, 330, CORAL, 2, '5 8')
    c.line(620, 75, 620, 330, CORAL, 2, '5 8')
    c.text(530, 365, 'Port closed', 24, CORAL, 600, 'middle')
    c.text(170, 445, 'One berth closed ≠ the whole port closed', 25, MIST)

    c.text(1090, 35, 'Read the service loop', 27, VIOLET, 600, 'middle')
    loop = 'M940 160 Q1100 40 1270 160 Q1360 290 1120 330 Q900 300 940 160'
    c.path(loop, SKY, 4, cls='svg-draw', delay=0.22)
    # Three vessels circulate evenly around the service loop (static fallbacks preserve their three loop positions).
    c.sail_ship(loop, 1050, 80, 95, dur=10.5, begin=-1.6)
    c.sail_ship(loop, 1240, 240, 82, dur=10.5, begin=-5.1)
    c.sail_ship(loop, 940, 270, 82, dur=10.5, begin=-8.6)
    for x, y, n, below in [(940, 160, 'A', False), (1270, 160, 'B', False), (1120, 330, 'C', True)]:
        c.port(x, y, n, below=below)
    c.text(1100, 427, 'Interval = loop time ÷ fleet size', 25, TEAL, 600, 'middle')
    c.text(1100, 467, 'Legs + speed + port calls', 23, MIST, anchor='middle')
    return c.finish()


def detours():
    c = Canvas('detours', 'A route detours along existing legs before a slow-leg event. The alternative must beat the delayed leg even after port calls and a one-day margin.')
    c.line(130, 250, 1170, 250, CORAL, 5, '12 10')
    c.flow_dot('M130 250 L1170 250', CORAL, r=5, dur=21.0, begin=-4.0)
    c.text(650, 295, 'Slowed leg ×5', 25, CORAL, 600, 'middle')
    detour_path = 'M130 250 L420 112 L850 112 L1170 250'
    c.path(detour_path, TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship(detour_path, 585, 52, 115, dur=8.4, begin=-4.0, extra_begins=(-8.2,))
    for x, y, n in [(130, 250, 'A'), (420, 112, 'Intermediate port'), (850, 112, 'Intermediate port'), (1170, 250, 'B')]:
        c.port(x, y, n, below=y != 112)
    c.container(40, 180, 55)
    c.tag(430, 171, 'Existing legs only', width=410, delay=0.34)
    c.text(1290, 120, 'Dijkstra', 29, VIOLET, 600, 'middle')
    c.text(1290, 157, 'avoids slow legs', 20, MIST, anchor='middle')
    c.text(1290, 184, 'and closed ports', 20, MIST, anchor='middle')
    c.line(50, 397, 600, 397, MIST, 3, arrow=True, delay=0.28)
    c.rect(270, 370, 270, 45, CORAL, CORAL, 5, cls='bar-x', delay=0.36)
    c.raw(f'<circle class="port-ping" cx="180" cy="397" r="10" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    c.circle(180, 397, 8, TEAL)
    c.text(180, 448, 'Detour starts', 23, TEAL, anchor='middle')
    c.text(270, 353, 'Event starts', 22, CORAL, anchor='middle')
    c.text(222, 490, '3 days early', 22, TEAL, anchor='middle')
    c.rect(710, 355, 660, 125, stroke=TEAL, cls='svg-pop', delay=0.44)
    c.text(1040, 398, 'Alternative + port calls + 1 day', 29, TEAL, 600, 'middle')
    c.text(1040, 444, '< congested-leg travel time', 27, FOAM, anchor='middle')
    return c.finish()


def prediction():
    c = Canvas('prediction', 'Observed arrivals and departures update predictions. Cargo catches the first feasible vessel; inaccurate predictions trigger the average model.')
    c.rect(15, 15, 340, 210, cls='svg-pop', delay=0.10)
    c.text(40, 53, 'LEARN FROM MOVEMENTS', 22, VIOLET, 600)
    c.ship(45, 75, 105, drift=14, dur=4.0)
    c.text(165, 105, 'Arrival', 25, FOAM, 600)
    c.text(165, 138, 'Learn queue delay', 19, MIST)
    c.ship(45, 150, 105, loaded=False, drift=18, dur=4.6)
    c.text(165, 180, 'Departure', 25, FOAM, 600)
    c.text(165, 210, 'Learn call duration', 19, MIST)
    c.line(365, 130, 460, 130, TEAL, 4, arrow=True, delay=0.22)
    c.flow_dot('M365 130 H455', TEAL, r=4, dur=2.2)

    c.text(500, 45, 'Project port calls up to 200 days ahead', 28, VIOLET, 600)
    c.line(500, 210, 1350, 210, MIST, 3, arrow=True, delay=0.26)
    c.container(545, 143, 45)
    c.line(570, 190, 570, 275, AMBER, 2)
    c.text(570, 315, 'Cargo ready', 23, AMBER, anchor='middle')
    c.ship(740, 140, 115, drift=-16, dur=4.4)
    c.line(800, 185, 800, 275, TEAL, 3)
    c.text(800, 315, 'First feasible vessel', 23, TEAL, 600, 'middle')
    c.ship(1110, 140, 115, loaded=False, drift=-14, dur=5.2)
    c.line(1170, 190, 1170, 275, MIST, 2)
    c.text(1170, 315, 'Later departure', 23, MIST, anchor='middle')
    book_arc = 'M570 145 Q685 65 800 143'
    c.path(book_arc, TEAL, 4, arrow=True, delay=0.38)
    c.flow_dot(book_arc, AMBER, r=6, dur=2.8)
    c.text(680, 93, 'Book', 22, TEAL, 600, 'middle')

    c.rect(15, 365, 620, 110, stroke=AMBER, cls='svg-pop', delay=0.44)
    c.text(325, 407, 'Check error after 60 arrivals', 27, AMBER, 600, 'middle')
    c.text(325, 447, 'Mean error > 1.5 days?', 25, FOAM, anchor='middle')
    c.line(635, 420, 780, 420, AMBER, 3, arrow=True, delay=0.52)
    c.flow_dot('M635 420 H775', AMBER, r=5, dur=2.6)
    c.text(705, 397, 'YES', 21, AMBER, 600, 'middle')
    c.rect(800, 365, 570, 110, stroke=TEAL, cls='svg-pop', delay=0.58)
    c.text(1085, 407, 'Use average waiting time', 27, TEAL, 600, 'middle')
    c.text(1085, 447, '0.78 × interval between vessels', 25, FOAM, anchor='middle')
    return c.finish()


def routing():
    c = Canvas('routing', 'Illustrative booking: direct service arrives on day 9, while a transfer path arrives on day 6. Earliest-arrival routing selects the transfer and creates two bookings.')
    c.path('M140 270 Q680 480 1240 270', MIST, 4, '9 10')
    c.flow_dot('M140 270 Q680 480 1240 270', MIST, r=4, dur=9.5)
    c.text(700, 414, 'Direct: depart day 7 → arrive day 9', 26, MIST, anchor='middle')
    c.path('M140 270 L690 100 L1240 270', TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship('M140 270 L690 100', 335, 178, 105, dur=6.0, begin=-2.5)
    c.sail_ship('M690 100 L1240 270', 945, 178, 105, dur=6.0, begin=-5.5)
    c.raw(f'<circle class="port-ping" cx="140" cy="270" r="13" fill="none" stroke="{FOAM}" stroke-width="2"/>')
    c.circle(140, 270, 13, DEEP, FOAM, cls='svg-pop')
    c.text(140, 350, 'Origin · day 0', 23, FOAM, 600, 'middle')
    c.port(690, 100, 'Transfer', below=False)
    c.raw(f'<circle class="port-ping" cx="1240" cy="270" r="13" fill="none" stroke="{FOAM}" stroke-width="2"/>')
    c.circle(1240, 270, 13, DEEP, FOAM, cls='svg-pop')
    c.text(1240, 350, 'Destination', 23, FOAM, 600, 'middle')
    c.text(400, 145, 'Depart 1 → arrive 3', 24, TEAL, 600, 'middle')
    c.text(995, 145, 'Depart 4 → arrive 6', 24, TEAL, 600, 'middle')
    c.tag(480, 250, 'Earliest arrival: day 6', width=450, delay=0.36)
    c.tag(50, 450, 'Booking 1 · origin → transfer', SKY, 600, delay=0.44)
    c.tag(750, 450, 'Booking 2 · transfer → destination', TEAL, 600, delay=0.52)
    return c.finish()


def replanning():
    c = Canvas('replanning', 'Illustrative rebooking gain of 1.5 days: accept with live predictions because it exceeds one day, but retain the current plan in average mode because the threshold is two days.')
    c.container(35, 50, 70)
    c.ship(150, 28, 130, drift=22, dur=4.6)
    c.text(360, 82, 'Onboard + waiting cargo', 26, FOAM, 600)
    c.text(35, 185, 'Current booking', 25, MIST)
    c.line(340, 175, 1250, 175, MIST, 5, arrow=True, delay=0.18)
    c.flow_dot('M340 175 H1240', MIST, r=5, dur=4.6)
    c.text(1280, 184, 'Day 10', 27, MIST, 600)
    c.text(35, 275, 'New connection', 25, TEAL, 600)
    c.line(340, 265, 1000, 265, TEAL, 5, arrow=True, delay=0.32)
    c.flow_dot('M340 265 H990', TEAL, r=6, dur=2.9)
    c.text(1030, 275, 'Day 8.5', 27, TEAL, 600)
    c.line(1000, 310, 1250, 310, AMBER, 3, cls='svg-draw', delay=0.46)
    c.text(1125, 350, '1.5 days earlier', 27, AMBER, 600, 'middle')
    c.rect(35, 385, 620, 100, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.50)
    c.check(75, 435)
    c.text(110, 425, 'Live model: change the booking', 27, TEAL, 600)
    c.text(110, 465, '1.5-day gain ≥ 1-day threshold', 24, MIST)
    c.rect(735, 385, 630, 100, stroke=AMBER, cls='svg-pop', delay=0.58)
    c.cross(775, 435, AMBER)
    c.text(810, 425, 'Average model: keep the plan', 27, AMBER, 600)
    c.text(810, 465, '1.5-day gain < 2-day threshold', 24, MIST)
    return c.finish()


def berths():
    c = Canvas('berths', 'Illustrative berth priority: vessel A scores 8,412 and vessel B 6,012 using cargo TEU times age plus vessel waiting hours times 3,612. Vessel A receives the free berth.')
    c.text(20, 40, 'Priority = Σ (TEU × cargo age in hours) + waiting hours × 3,612', 28, FOAM, 600)
    for idx, (y, name, teu, age, cargo, total, color) in enumerate([
        (145, 'A', 100, 48, 4800, 8412, TEAL),
        (295, 'B', 200, 12, 2400, 6012, MIST),
    ]):
        c.ship(20, y - 55, 150, drift=10, dur=4.2 + idx * 0.7)
        c.text(185, y - 12, f'Vessel {name}', 26, color, 600)
        c.text(185, y + 25, f'{teu} TEU · {age} hours old', 22, MIST)
        c.rect(485, y - 50, cargo / 20, 45, color, color, 5, cls='bar-x', delay=0.18 + idx * 0.14)
        c.rect(485 + cargo / 20, y - 50, 3612 / 20, 45, SKY, SKY, 5, cls='bar-x', delay=0.28 + idx * 0.14)
        c.text(485, y + 26, 'Both vessels waited 1 hour', 21, MIST)
        c.text(1000, y - 14, f'{total:,}', 34, color, 700, 'end')
    c.path('M1040 135 H1140 V245', TEAL, 5, arrow=True, delay=0.45)
    c.flow_dot('M1040 135 H1140 V245', TEAL, r=5, dur=2.6)
    c.rect(1130, 255, 240, 120, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.52)
    c.shift_ship(1085, 1170, 270, 150, y_from=195, dur=7.2)
    c.text(1250, 410, 'Free berth → A', 25, TEAL, 600, 'middle')
    c.rect(30, 430, 25, 25, TEAL, TEAL, 3)
    c.text(70, 452, 'Cargo volume × age', 23, MIST)
    c.rect(460, 430, 25, 25, SKY, SKY, 3)
    c.text(500, 452, 'Vessel waiting contribution', 23, MIST)
    return c.finish()


def spacing():
    c = Canvas('spacing', 'Bunched vessels create long gaps. A temporary longer leg spreads service, then the vessel returns to its route. Spacing is suspended around disruptions.')
    c.text(25, 42, 'Before: bunched vessels, then a long wait', 28, CORAL, 600)
    c.line(60, 145, 1325, 145, LINE, 4, cls='svg-draw', delay=0.14)
    for x, drift in [(60, 8), (165, 10), (270, 8), (1150, 16)]:
        c.ship(x, 75, 105, drift=drift, dur=3.8)
    c.line(400, 113, 1100, 113, CORAL, 3, arrow=True, delay=0.26)
    c.text(745, 95, 'Cargo waits for the next vessel', 24, CORAL, anchor='middle')

    c.text(25, 225, 'After: spread service across the route cycle', 28, VIOLET, 600)
    c.line(60, 330, 1325, 330, LINE, 4, cls='svg-draw', delay=0.30)
    for x_from, x_to in [(60, 60), (165, 410), (270, 760), (1150, 1110)]:
        c.shift_ship(x_from, x_to, 260, 105, dur=8.0)
    c.path('M240 145 Q300 225 460 260', TEAL, 3, '8 7', arrow=True)
    c.text(630, 385, 'One longer section → return to the original route', 24, MIST, anchor='middle')
    c.tag(20, 440, 'Delay cap: 2.5 days', width=340, delay=0.40)
    c.tag(395, 440, 'Cooldown: ½ cycle', width=340, delay=0.48)
    c.tag(770, 440, 'Pause around disruptions', CORAL, 600, delay=0.56)
    return c.finish()


def recovery():
    c = Canvas('recovery', 'Observed after the 40-day Tanger Med closure: seven of eight vessels depart within less than two days, one carrying 4,284 TEU and six carrying 6 to 135 TEU; the eighth comes 40 days later. The fix spaces light vessels and resumes after a quarter cycle.')
    c.text(20, 38, 'OBSERVED: seven of eight vessels leave in less than two days', 26, CORAL, 600)
    c.line(30, 180, 1015, 180, LINE, 4, cls='svg-draw', delay=0.14)
    c.line(1090, 180, 1375, 180, LINE, 4, cls='svg-draw', delay=0.22)
    c.ship(40, 92, 155, drift=10, dur=4.4)
    c.text(120, 235, '4,284 TEU', 27, AMBER, 600, 'middle')
    for x in [250, 365, 480, 595, 710, 825]:
        c.ship(x, 125, 90, loaded=False, drift=7, dur=3.6)
    c.text(590, 235, 'Six vessels: only 6–135 TEU each', 27, TEAL, 600, 'middle')
    c.path('M1025 166 l15 28 l15 -28 l15 28', MIST, 3)
    c.ship(1195, 95, 145, drift=10, dur=4.8)
    c.text(1270, 235, '+40 days', 27, MIST, 600, 'middle')

    c.text(20, 310, 'RESPONSE: spread light vessels; protect the heavily loaded vessel', 26, VIOLET, 600)
    c.line(50, 425, 1360, 425, LINE, 4, cls='svg-draw', delay=0.32)
    c.ship(40, 350, 155, drift=18, dur=4.6)
    for x_from, x_to in [(250, 290), (365, 490), (480, 690), (595, 890), (710, 1090), (825, 1270)]:
        c.shift_ship(x_from, x_to, 375, 90, loaded=False, dur=8.4)
    c.text(150, 480, 'Keep moving', 23, AMBER, anchor='middle')
    c.text(650, 480, 'Light ≤ ½ usual load', 24, TEAL, 600, 'middle')
    c.text(1150, 480, 'Resume after ¼ cycle', 24, TEAL, 600, 'middle')
    return c.finish()
