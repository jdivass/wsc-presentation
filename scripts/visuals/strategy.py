"""Julián's four-stage explanation: concrete network and scheduling diagrams."""
from .svg import *


def understanding():
    c = Canvas(
        'understanding',
        'Illustrative berth closure overlap across 3 berths in days showing partial versus full port closure, alongside nominal route cycle duration and headway in days.',
    )
    c.text(25, 34, 'Port vs. berth closures (3 berths · illustrative)', 25, ROSE, 600)
    for i, (start, end) in enumerate([(230, 610), (335, 725), (440, 645)]):
        y = 84 + i * 74
        c.text(25, y + 24, f'Berth {i + 1}', 22, MIST)
        c.line(165, y + 14, 785, y + 14, LINE, 3)
        c.rect(start, y - 4, end - start, 36, CORAL, CORAL, 5, cls='bar-x', delay=0.16 + i * 0.10)

    c.axis(165, 785, 312, 0, 40, [0, 10, 20, 30, 40])
    c.text(785, 365, 'Time (days)', 18, MIST, anchor='end')

    c.line(440, 68, 440, 382, CORAL, 2, '5 8')
    c.line(610, 68, 610, 382, CORAL, 2, '5 8')
    c.rect(395, 382, 260, 52, DEEP, CORAL, 6, cls='svg-pop svg-glow-coral', delay=0.48)
    c.text(525, 415, 'All 3 berths = port closed', 21, CORAL, 600, 'middle')
    c.text(25, 474, '1–2 berths closed = partial capacity, not full port closure', 21, MIST)

    c.text(1110, 34, 'Nominal service cycle & headway', 25, VIOLET, 600, 'middle')
    loop = 'M940 160 Q1100 42 1270 160 Q1360 285 1120 325 Q900 295 940 160'
    c.path(loop, SKY, 4, cls='svg-draw', delay=0.22)
    c.sail_ship(loop, 1050, 80, 95, dur=10.5, begin=-1.6)
    c.sail_ship(loop, 1240, 236, 82, dur=10.5, begin=-5.1)
    c.sail_ship(loop, 940, 266, 82, dur=10.5, begin=-8.6)
    for x, y, n, below in [(940, 160, 'Port A', False), (1270, 160, 'Port B', False), (1120, 325, 'Port C', True)]:
        c.port(x, y, n, below=below)
    c.text(1115, 426, 'Headway (days) = cycle (days) ÷ vessels', 23, TEAL, 600, 'middle')
    c.text(1115, 466, 'Distance (nm) ÷ speed (20 knots) + 0.334 days/call', 20, MIST, anchor='middle')
    return c.finish()


def detours():
    c = Canvas(
        'detours',
        'Illustrative detour around a leg with a 5x sailing-time multiplier using up to 8 existing legs, activated 3 days early when detour sailing plus port calls plus a 1-day margin beats the disrupted leg.',
    )
    c.text(20, 30, 'Illustrative example · search up to 8 existing shipping legs', 21, VIOLET, 600)
    c.line(130, 250, 1170, 250, CORAL, 5, '12 10')
    c.flow_dot('M130 250 L1170 250', CORAL, r=5, dur=21.0, begin=-4.0)
    c.text(650, 295, 'Disrupted leg: sailing-time multiplier ×5 (illustrative)', 23, CORAL, 600, 'middle')
    detour_path = 'M130 250 L420 114 L850 114 L1170 250'
    c.path(detour_path, TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship(detour_path, 585, 54, 115, dur=8.4, begin=-4.0, extra_begins=(-8.2,))
    for x, y, n in [(130, 250, 'Port A'), (420, 114, 'Intermediate port'), (850, 114, 'Intermediate port'), (1170, 250, 'Port B')]:
        c.port(x, y, n, below=y != 114)
    c.container(40, 182, 55)
    c.tag(430, 172, '≤ 8 existing legs only', width=410, delay=0.34)
    c.text(1292, 118, 'Dijkstra', 28, VIOLET, 600, 'middle')
    c.text(1292, 154, 'avoids slow legs', 19, MIST, anchor='middle')
    c.text(1292, 182, '& closed ports', 19, MIST, anchor='middle')

    c.line(45, 397, 610, 397, MIST, 3, arrow=True, delay=0.28)
    c.rect(285, 370, 270, 45, CORAL, CORAL, 5, cls='bar-x', delay=0.36)
    c.raw(f'<circle class="port-ping" cx="175" cy="397" r="10" fill="none" stroke="{TEAL}" stroke-width="2"/>')
    c.circle(175, 397, 8, TEAL)
    c.text(175, 446, 'Activate detour', 21, TEAL, 600, anchor='middle')
    c.text(310, 353, 'Disruption window (days)', 20, CORAL, anchor='start')
    c.text(230, 484, '3.0 days lead time', 21, TEAL, 600, anchor='middle')

    c.rect(670, 352, 710, 132, stroke=TEAL, cls='svg-pop', delay=0.44)
    c.text(1025, 395, 'Detour sailing (days) + port calls (days) + 1.0 day', 25, TEAL, 600, 'middle')
    c.text(1025, 434, '< disrupted-leg sailing time (days)', 24, FOAM, 600, anchor='middle')
    c.text(1025, 467, '1.0-day minimum gain margin over added leg & call time', 18, MIST, anchor='middle')
    return c.finish()


def prediction():
    c = Canvas(
        'prediction',
        'Live vessel tracking updates queue and port-call durations in days over a 200-day prediction horizon, falling back to 0.78 times expected headway in days if mean prediction error exceeds 1.5 days after 60 vessel arrivals.',
    )
    c.rect(15, 12, 360, 224, cls='svg-pop', delay=0.10)
    c.text(35, 48, 'LIVE TRACKING (DAYS)', 21, VIOLET, 600)
    c.ship(35, 70, 100, drift=14, dur=4.0)
    c.text(152, 98, 'Arrival queue delay', 21, FOAM, 600)
    c.text(152, 126, 'EMA α=0.05 · [−0.5, +3.0 d]', 17, MIST)
    c.ship(35, 148, 100, loaded=False, drift=18, dur=4.6)
    c.text(152, 176, 'Port-call duration', 21, FOAM, 600)
    c.text(152, 204, 'EMA α=0.2 (nom. 0.334 d)', 17, MIST)
    c.line(382, 128, 465, 128, TEAL, 4, arrow=True, delay=0.22)
    c.flow_dot('M382 128 H460', TEAL, r=4, dur=2.2)

    c.text(490, 42, 'Project port calls · 200-day prediction horizon', 27, VIOLET, 600)
    c.text(490, 74, 'Origin buffer: 0.02 days · Transshipment buffer: 0.25 days + 0.01 days / day ahead', 18, MIST)
    c.line(490, 212, 1365, 212, MIST, 3, arrow=True, delay=0.26)
    c.text(1365, 240, 'Time (days)', 18, MIST, anchor='end')
    c.container(535, 145, 45)
    c.line(560, 190, 560, 272, AMBER, 2)
    c.text(560, 308, 'Cargo ready (t₀)', 21, AMBER, 600, anchor='middle')
    c.ship(750, 142, 115, drift=-16, dur=4.4)
    c.line(810, 187, 810, 272, TEAL, 3)
    c.text(810, 308, 'First feasible vessel', 21, TEAL, 600, 'middle')
    c.ship(1115, 142, 115, loaded=False, drift=-14, dur=5.2)
    c.line(1175, 190, 1175, 272, MIST, 2)
    c.text(1175, 308, 'Later vessel (days)', 21, MIST, anchor='middle')
    book_arc = 'M560 146 Q685 74 810 144'
    c.path(book_arc, TEAL, 4, arrow=True, delay=0.38)
    c.flow_dot(book_arc, AMBER, r=6, dur=2.8)
    c.text(685, 102, 'Book + buffer', 20, TEAL, 600, 'middle')

    c.rect(15, 355, 625, 125, stroke=AMBER, cls='svg-pop', delay=0.44)
    c.text(327, 396, 'Accuracy gate after 60 vessel arrivals', 25, AMBER, 600, 'middle')
    c.text(327, 434, 'Mean prediction error > 1.5 days?', 24, FOAM, 600, anchor='middle')
    c.text(327, 464, '(Error threshold in days ≠ 200-day lookahead horizon)', 17, MIST, anchor='middle')
    c.line(640, 418, 780, 418, AMBER, 3, arrow=True, delay=0.52)
    c.flow_dot('M640 418 H775', AMBER, r=5, dur=2.6)
    c.text(710, 397, 'YES', 21, AMBER, 600, 'middle')
    c.rect(795, 355, 590, 125, stroke=TEAL, cls='svg-pop', delay=0.58)
    c.text(1090, 396, 'Fallback: average waiting model', 25, TEAL, 600, 'middle')
    c.text(1090, 434, 'Wait (days) = 0.78 × expected headway (days)', 23, FOAM, 600, anchor='middle')
    c.text(1090, 464, '0.78 is a dimensionless headway fraction', 17, MIST, anchor='middle')
    return c.finish()


def routing():
    c = Canvas(
        'routing',
        'Illustrative earliest-arrival routing in days: direct service waits 7 days and arrives on day 9, whereas a two-service transshipment path departs day 1, waits 1 day at transfer, and arrives on day 6.',
    )
    c.text(20, 32, 'Illustrative example · Earliest-arrival tree minimizes arrival time (days), not distance (nm)', 21, VIOLET, 600)
    c.path('M140 272 Q690 465 1245 272', MIST, 4, '9 10')
    c.flow_dot('M140 272 Q690 465 1245 272', MIST, r=4, dur=9.5)
    c.text(692, 408, 'Direct service: wait 7 days → depart day 7 → arrive day 9', 24, MIST, anchor='middle')

    c.path('M140 272 L690 112 L1245 272', TEAL, 6, arrow=True, delay=0.18)
    c.sail_ship('M140 272 L690 112', 335, 184, 105, dur=6.0, begin=-2.5)
    c.sail_ship('M690 112 L1245 272', 945, 184, 105, dur=6.0, begin=-5.5)
    c.raw(f'<circle class="port-ping" cx="140" cy="272" r="13" fill="none" stroke="{FOAM}" stroke-width="2"/>')
    c.circle(140, 272, 13, DEEP, FOAM, cls='svg-pop')
    c.text(140, 344, 'Origin · ready day 0', 22, FOAM, 600, 'middle')
    c.port(690, 112, 'Transshipment · wait 1 day (days 3→4)', below=False)
    c.raw(f'<circle class="port-ping" cx="1245" cy="272" r="13" fill="none" stroke="{FOAM}" stroke-width="2"/>')
    c.circle(1245, 272, 13, DEEP, FOAM, cls='svg-pop')
    c.text(1245, 344, 'Destination · day 6', 22, FOAM, 600, 'middle')

    c.text(390, 152, 'Wait 1 d · depart day 1 → arrive day 3', 21, TEAL, 600, 'middle')
    c.text(1005, 152, 'Depart day 4 → arrive day 6', 21, TEAL, 600, 'middle')
    c.tag(445, 248, 'Earliest arrival: day 6 (3 days faster)', width=495, delay=0.36)
    c.tag(45, 448, 'Booking 1 · Service A (days 1–3)', SKY, 610, delay=0.44)
    c.tag(745, 448, 'Booking 2 · Service B (days 4–6)', TEAL, 610, delay=0.52)
    return c.finish()


def replanning():
    c = Canvas(
        'replanning',
        'Illustrative replanning comparison between absolute arrival day 10.0 and day 8.5 (1.5 days saved): accepted under live prediction (1.0-day threshold) and rejected under the average model (2.0-day threshold).',
    )
    c.container(35, 42, 66)
    c.ship(145, 22, 125, drift=22, dur=4.6)
    c.text(330, 62, 'Illustrative example · Onboard + waiting cargo at berth start', 24, FOAM, 600)
    c.text(330, 94, 'Compares absolute predicted arrival day vs. time saved (days)', 19, MIST)

    c.text(35, 182, 'Current booking', 24, MIST, 600)
    c.line(330, 172, 1180, 172, MIST, 5, arrow=True, delay=0.18)
    c.flow_dot('M330 172 H1170', MIST, r=5, dur=4.6)
    c.text(1195, 181, 'Arrive day 10.0', 25, MIST, 600)

    c.text(35, 272, 'Candidate route', 24, TEAL, 600)
    c.line(330, 262, 955, 262, TEAL, 5, arrow=True, delay=0.32)
    c.flow_dot('M330 262 H945', TEAL, r=6, dur=2.9)
    c.text(970, 271, 'Arrive day 8.5', 25, TEAL, 600)

    c.line(955, 308, 1180, 308, AMBER, 3, cls='svg-draw', delay=0.46)
    c.line(955, 296, 955, 320, AMBER, 2)
    c.line(1180, 296, 1180, 320, AMBER, 2)
    c.text(1067, 348, 'Time saved: 1.5 days', 25, AMBER, 700, 'middle')

    c.rect(35, 382, 635, 106, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.50)
    c.check(75, 434)
    c.text(110, 422, 'With live prediction: REPLAN', 25, TEAL, 600)
    c.text(110, 462, '1.5 days saved ≥ 1.0-day minimum gain', 22, FOAM)

    c.rect(725, 382, 645, 106, stroke=AMBER, cls='svg-pop', delay=0.58)
    c.cross(765, 434, AMBER)
    c.text(802, 422, 'Without live prediction: KEEP PLAN', 25, AMBER, 600)
    c.text(802, 462, '1.5 days saved < 2.0-day minimum gain', 22, FOAM)
    return c.finish()


def berths():
    c = Canvas(
        'berths',
        'Illustrative berth priority calculation: Priority score equals sum of cargo TEU times cargo age in hours plus vessel waiting hours times 3,612. Vessel A scores 8,412 versus Vessel B at 6,012.',
    )
    c.text(20, 36, 'Score = Σ (cargo volume [TEU] × cargo age [hours]) + vessel wait [hours] × 3,612', 26, FOAM, 600)
    c.text(20, 68, 'Illustrative example · Weight 3,612 scales 1 waiting hour to 3,612 TEU·hours · Output: composite priority score', 18, VIOLET)

    for idx, (y, name, teu, age, cargo, total, color) in enumerate([
        (165, 'A', 100, 48, 4800, 8412, TEAL),
        (308, 'B', 200, 12, 2400, 6012, MIST),
    ]):
        c.ship(20, y - 55, 145, drift=10, dur=4.2 + idx * 0.7)
        c.text(180, y - 12, f'Vessel {name} (illustrative)', 24, color, 600)
        c.text(180, y + 22, f'{teu} TEU · {age} h age · 1 h wait', 20, MIST)
        c.rect(555, y - 46, cargo / 24, 42, color, color, 5, cls='bar-x', delay=0.18 + idx * 0.14)
        c.rect(555 + cargo / 24, y - 46, 3612 / 24, 42, SKY, SKY, 5, cls='bar-x', delay=0.28 + idx * 0.14)
        c.text(555, y + 22, f'{cargo:,} (TEU·h) + 3,612 (wait term)', 19, MIST)
        c.text(1050, y - 16, f'{total:,}', 33, color, 700, 'end')
        c.text(1050, y + 14, 'priority score', 16, MIST, 'end')

    c.path('M1065 152 H1155 V248', TEAL, 5, arrow=True, delay=0.45)
    c.flow_dot('M1065 152 H1155 V248', TEAL, r=5, dur=2.6)
    c.rect(1130, 258, 250, 120, stroke=TEAL, cls='svg-pop svg-glow-pulse', delay=0.52)
    c.shift_ship(1090, 1178, 272, 148, y_from=198, dur=7.2)
    c.text(1255, 412, 'Free berth → Vessel A', 23, TEAL, 600, 'middle')

    c.rect(25, 442, 24, 24, TEAL, TEAL, 3)
    c.text(62, 462, 'Cargo term: Σ (TEU × age in hours)', 21, MIST)
    c.rect(520, 442, 24, 24, SKY, SKY, 3)
    c.text(558, 462, 'Waiting term: vessel wait (hours) × 3,612', 21, MIST)
    return c.finish()


def spacing():
    c = Canvas(
        'spacing',
        'Schematic temporal headway diagram in days: bunched vessels create long temporal waits, whereas a temporary up-to-4-leg delay path restores even headways in days across the route cycle.',
    )
    c.text(25, 38, 'Before: bunched arrivals → uneven temporal headway (days) · Schematic', 26, CORAL, 600)
    c.line(60, 142, 1335, 142, LINE, 4, cls='svg-draw', delay=0.14)
    for x, drift in [(60, 8), (165, 10), (270, 8), (1155, 16)]:
        c.ship(x, 72, 105, drift=drift, dur=3.8)
    c.line(395, 112, 1110, 112, CORAL, 3, arrow=True, delay=0.26)
    c.text(752, 92, 'Long temporal headway gap (days) before next departure', 22, CORAL, 600, anchor='middle')
    c.text(1335, 172, 'Temporal position in route cycle (days, not geographic distance) →', 17, MIST, anchor='end')

    c.text(25, 224, 'After: ≤4-leg temporary delay path spreads headways (days), then restores route', 26, VIOLET, 600)
    c.line(60, 326, 1335, 326, LINE, 4, cls='svg-draw', delay=0.30)
    for x_from, x_to in [(60, 60), (165, 415), (270, 765), (1155, 1115)]:
        c.shift_ship(x_from, x_to, 256, 105, dur=8.0)
    c.path('M240 142 Q300 222 460 256', TEAL, 3, '8 7', arrow=True)
    c.text(695, 382, 'One temporary longer section → automatic return to base loop', 22, MIST, anchor='middle')

    c.tag(15, 438, 'Min gain: 1.5 days', width=255, delay=0.40)
    c.tag(285, 438, 'Extra cap: 2.5 days', width=265, delay=0.46)
    c.tag(565, 438, 'Cooldown: 0.5 route cycles', width=345, delay=0.52)
    c.tag(925, 438, 'Guards: 1.5 cyc+10 d pre · 0.25 post', CORAL, 460, delay=0.58)
    return c.finish()


def recovery():
    c = Canvas(
        'recovery',
        'Observed after the 40-day Tanger Med closure: 7 of 8 vessels depart in less than 2 days (one with 4,284 TEU, six with 6 to 135 TEU per vessel) and the 8th follows 40 days later. Schematic v3 response spaces vessels at or below 50 percent of usual departure load after 0.25 route cycles.',
    )
    c.text(20, 36, 'OBSERVED (40-day Tanger Med closure): 7 of 8 vessels depart in < 2 days · Schematic timing', 24, CORAL, 600)
    c.line(30, 176, 1015, 176, LINE, 4, cls='svg-draw', delay=0.14)
    c.line(1090, 176, 1375, 176, LINE, 4, cls='svg-draw', delay=0.22)
    c.ship(38, 88, 155, drift=10, dur=4.4)
    c.text(122, 226, '1 vessel: 4,284 TEU', 24, AMBER, 700, 'middle')
    for x in [255, 368, 481, 594, 707, 820]:
        c.ship(x, 121, 90, loaded=False, drift=7, dur=3.6)
    c.text(595, 226, '6 vessels: 6–135 TEU per vessel', 24, TEAL, 600, 'middle')
    c.path('M1025 162 l15 28 l15 -28 l15 28', MIST, 3)
    c.ship(1190, 91, 145, drift=10, dur=4.8)
    c.text(1268, 226, '8th: +40 days', 24, MIST, 600, 'middle')

    c.text(20, 302, 'v3 RESPONSE (schematic): space nearly empty vessels; protect loaded cargo', 24, VIOLET, 600)
    c.line(45, 416, 1365, 416, LINE, 4, cls='svg-draw', delay=0.32)
    c.ship(38, 342, 155, drift=18, dur=4.6)
    for x_from, x_to in [(255, 290), (368, 490), (481, 690), (594, 890), (707, 1090), (820, 1270)]:
        c.shift_ship(x_from, x_to, 366, 90, loaded=False, dur=8.4)
    c.text(145, 466, 'Loaded: 2.5-day cap', 21, AMBER, 600, anchor='middle')
    c.text(650, 466, 'Nearly empty: ≤ 50% of usual departure load (TEU)', 21, TEAL, 600, 'middle')
    c.text(650, 492, '(EMA α=0.1 usual departure load, NOT vessel max capacity)', 17, MIST, 'middle')
    c.text(1195, 466, 'Post-guard: 0.25 route cycles', 21, TEAL, 600, 'middle')
    return c.finish()
