"""Omar's problem framing and Andrés's development story."""
from .svg import *


def welcome():
    c=Canvas('welcome','A container vessel changes course around a disrupted route.',300)
    c.path('M70 200 C350 200 470 200 700 200 S1100 200 1330 200',CORAL,4,'12 12')
    c.path('M70 200 C350 -20 850 -20 1330 200',TEAL,6,arrow=True)
    c.port(70,200,'Disruption');c.port(1330,200,'Recovery')
    c.ship(610,35,185)
    c.cross(710,200,r=20)
    c.text(700,275,'Read the network. Change the plan. Keep cargo moving.',26,MIST,anchor='middle')
    return c.finish()


def challenge():
    c=Canvas('challenge','Four decisions act on one shipping journey: choose a berth, detour around a slow leg, book services, and revise a transfer.')
    c.path('M110 240 H420 Q700 20 920 240 H1280',TEAL,6)
    c.line(420,240,920,240,CORAL,4,'10 10');c.cross(680,240,r=18)
    for x,n in [(110,'Origin'),(420,'Port call'),(920,'Transfer'),(1280,'Destination')]:c.port(x,240,n)
    c.ship(220,180,135);c.ship(770,115,100)
    c.container(85,185);c.container(900,185)
    for x,n,label,detail in [(30,'1','Assign a berth','Which vessel goes first?'),(370,'2','Create a detour','Which path avoids delay?'),(710,'3','Book the cargo','Which services reach the destination?'),(1050,'4','Replan a booking','Is a better connection available?')]:
        c.circle(x+25,365,22,DEEP,TEAL);c.text(x+25,373,n,23,TEAL,600,'middle')
        c.text(x+60,373,label,24,FOAM,600)
        # Keep the explanation short enough for the quarter-width column.
        if n=='3':detail='Which services connect?'
        if n=='4':detail='Is there a better connection?'
        c.text(x+5,420,detail,21,MIST)
    c.tag(30,20,'20 ports',width=200);c.tag(255,20,'9 services',width=200);c.tag(480,20,'41 vessels',width=200)
    c.text(1370,49,'SIMULATED NETWORK',19,MIST,anchor='end')
    return c.finish()


def observations():
    c=Canvas('observations','Four observations: visible future disruptions, uneven vessel gaps, 3.5 percent utilization, and cargo stalled by failed bookings.')
    for x,y in [(0,0),(720,0),(0,260),(720,260)]:c.rect(x,y,680,230)
    c.text(25,35,'01  We can see disruptions ahead',25,TEAL,600)
    c.line(40,125,635,125,MIST,3,arrow=True);c.rect(420,80,160,65,CORAL,CORAL,8)
    c.text(500,120,'Event',24,DEEP,600,'middle');c.circle(160,125,8,TEAL)
    c.text(160,174,'Prepare now',23,TEAL,anchor='middle');c.text(500,174,'Starts later',23,MIST,anchor='middle')
    c.text(745,35,'02  Seven-day releases ≠ even gaps',25,TEAL,600)
    c.line(760,150,1360,150,LINE,3)
    for x in [770,850,940,1240]:c.ship(x,90,95)
    c.text(900,194,'0.4-day gap',23,AMBER,anchor='middle');c.text(1150,194,'up to 7 days',23,AMBER,anchor='middle')
    c.text(25,295,'03  Timing matters more than capacity',25,TEAL,600)
    # A 200-cell hold: exactly seven filled cells represents 3.5%.
    for i in range(200):c.rect(32+(i%25)*15,330+(i//25)*14,11,10,TEAL if i<7 else DEEP,LINE,1)
    c.text(470,392,'3.5%',54,TEAL,700);c.text(470,430,'utilization',23,MIST)
    c.text(745,295,'04  Failed bookings can stop cargo',25,TEAL,600)
    c.container(765,352,65);c.line(850,375,1010,375,AMBER,4,arrow=True)
    c.cross(1060,375,r=22);c.line(1100,375,1340,375,MIST,3,'8 10')
    c.text(1040,436,'No booking → prolonged wait',23,MIST,anchor='middle')
    return c.finish()


def loss():
    c=Canvas('loss','Compare cargo transit time with a disruption-free baseline. Shorter weighted time produces negative loss; lower is better.')
    c.text(10,40,'Same network + same seed',25,MIST)
    c.text(10,125,'Default, no disruptions',26,FOAM,600);c.rect(400,88,900,52,MIST,MIST,8)
    c.text(10,220,'Our strategy, disrupted',26,TEAL,600);c.rect(400,183,630,52,TEAL,TEAL,8)
    c.line(1030,260,1300,260,TEAL,3);c.line(1030,248,1030,272,TEAL);c.line(1300,248,1300,272,TEAL)
    c.text(1165,304,'Faster cargo',26,TEAL,600,'middle')
    c.text(400,168,'TEU-weighted transit time',20,MIST)
    c.line(140,395,1260,395,MIST,3,arrow=True)
    c.circle(700,395,9,FOAM);c.text(700,441,'0',30,FOAM,700,'middle')
    c.text(365,383,'NEGATIVE LOSS',26,TEAL,600,'middle');c.text(365,441,'Better than the baseline',23,TEAL,anchor='middle')
    c.text(1040,383,'POSITIVE LOSS',26,CORAL,600,'middle');c.text(1040,441,'Worse than the baseline',23,CORAL,anchor='middle')
    return c.finish()


def starting_point():
    c=Canvas('starting-point','The tailored strategy activates only in its known scenario. In seven different cases it falls back to default, averaging plus 33.30 loss.')
    c.rect(40,185,270,110);c.text(175,230,'Incoming scenario',27,FOAM,600,'middle');c.text(175,267,'ports · fleet · events',22,MIST,anchor='middle')
    c.line(310,240,475,240,SKY,4,arrow=True)
    c.path('M650 115 L825 240 L650 365 L475 240 Z',SKY,3,fill=NAVY)
    c.text(650,226,'Exact known',27,FOAM,600,'middle');c.text(650,261,'disruptions?',27,FOAM,600,'middle')
    c.path('M650 115 V65 H990',TEAL,4,arrow=True);c.text(820,49,'YES',23,TEAL,600)
    c.path('M650 365 V430 H990',CORAL,4,arrow=True);c.text(820,413,'NO',23,CORAL,600)
    c.rect(1015,10,350,145,stroke=TEAL);c.text(1190,50,'Tailored response',26,TEAL,600,'middle');c.text(1190,107,'−4.43',48,TEAL,700,'middle');c.text(1190,140,'Known scenario',21,MIST,anchor='middle')
    c.rect(1015,345,350,145,stroke=CORAL);c.text(1190,385,'Default response',26,CORAL,600,'middle');c.text(1190,442,'+33.30',48,CORAL,700,'middle');c.text(1190,475,'Mean of seven varied cases',21,MIST,anchor='middle')
    return c.finish()


def principles():
    c=Canvas('principles','Generality adapts to different networks, anticipation acts before an event, and safe failure bypasses only the failed component.')
    for i,t in enumerate(['GENERALITY','ANTICIPATION','SAFE FAILURE']):c.text(220+i*480,35,t,26,TEAL,600,'middle')
    # Same reasoning applied to two differently labelled networks.
    for dx,dy,names in [(30,115,['A','B','C']),(210,255,['X','Y','Z'])]:
        for a,b in [((dx+25,dy+25),(dx+175,dy+25)),((dx+175,dy+25),(dx+90,dy+100)),((dx+90,dy+100),(dx+25,dy+25))]:c.line(*a,*b,SKY,3)
        for x,y,n in [(dx+25,dy+25,names[0]),(dx+175,dy+25,names[1]),(dx+90,dy+100,names[2])]:c.circle(x,y,20,DEEP,SKY);c.text(x,y+7,n,20,FOAM,anchor='middle')
    c.line(175,215,235,265,TEAL,3,arrow=True);c.text(220,450,'Read the current context',24,MIST,anchor='middle')
    c.line(500,230,900,230,MIST,3,arrow=True);c.rect(740,170,110,100,CORAL,CORAL,8)
    c.ship(520,160,110);c.path('M580 170 Q610 90 750 100',TEAL,4,arrow=True)
    c.text(600,310,'Prepare',25,TEAL,600,'middle');c.text(795,310,'Event',25,CORAL,600,'middle');c.text(700,450,'Act before a voyage is delayed',24,MIST,anchor='middle')
    c.rect(1030,130,265,80,stroke=CORAL);c.text(1162,179,'Component error',25,CORAL,600,'middle')
    c.line(1162,210,1162,300,CORAL,3,arrow=True);c.rect(1030,310,265,80,stroke=TEAL);c.text(1162,360,'Default decision',25,TEAL,600,'middle')
    c.text(1170,450,'Other components continue',24,MIST,anchor='middle')
    return c.finish()


def architecture():
    c=Canvas('architecture','One configuration and shared state support six components. A tracking or route failure also disables live prediction and clears routing trees.')
    c.tag(525,0,'One configuration',width=350)
    c.line(700,44,700,100,TEAL,3,arrow=True)
    c.rect(390,105,620,110,stroke=TEAL);c.text(700,150,'SHARED NETWORK STATE',30,TEAL,600,'middle');c.text(700,187,'Routes · disruptions · vessel movements · caches',22,MIST,anchor='middle')
    labels=['Initialization','Route changes','Tracking','Cargo routing','Replanning','Spacing']
    for i,label in enumerate(labels):
        x=15+i*233
        c.path(f'M700 215 V245 H{x+105} V280',LINE,2)
        color=CORAL if label=='Tracking' else SKY
        c.rect(x,285,210,65,stroke=color);c.text(x+105,325,label,22,color,600,'middle')
    c.path('M586 350 V395 H955',CORAL,3,arrow=True)
    c.text(25,430,'Each component has its own failure switch.',24,MIST)
    c.rect(975,375,410,110,stroke=CORAL)
    c.text(1180,408,'If routes or tracking fail:',23,CORAL,600,'middle');c.text(1180,444,'disable live predictions',23,FOAM,anchor='middle');c.text(1180,473,'and clear routing trees',23,FOAM,anchor='middle')
    return c.finish()


def versions():
    c=Canvas('versions','The original general strategy routes cargo by arrival time, version two spaces vessels, and version three improves recovery by spacing lightly loaded vessels.')
    for i,(title,label) in enumerate([('ORIGINAL','Route by arrival time'),('VERSION 2','Space the fleet'),('VERSION 3','Recover after disruption')]):
        x=i*475;c.text(x+220,45,title,25,TEAL,600,'middle');c.text(x+220,440,label,24,MIST,anchor='middle')
    c.path('M30 315 L195 145 L400 315',TEAL,5);c.line(30,315,400,315,CORAL,3,'8 10')
    c.port(30,315,'A');c.port(195,145,'B');c.port(400,315,'C');c.container(185,200)
    c.line(495,315,910,315,LINE,4)
    for x in [500,615,730,845]:c.ship(x,250,75)
    c.text(700,200,'Even service intervals',23,TEAL,anchor='middle')
    c.line(965,315,1375,315,LINE,4)
    c.ship(970,233,120)
    for x in [1110,1205,1300]:c.ship(x,250,75,loaded=False)
    c.text(1180,180,'Protect loaded cargo',23,AMBER,anchor='middle');c.text(1180,215,'Spread light vessels',23,TEAL,anchor='middle')
    c.line(425,250,470,250,TEAL,3,arrow=True);c.line(925,250,960,250,TEAL,3,arrow=True)
    return c.finish()
