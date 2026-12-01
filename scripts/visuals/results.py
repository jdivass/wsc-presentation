"""Marcelo's reported results, with data-backed axes and clearly separated sets."""
from .svg import *


def reference(rows):
    c=Canvas('reference-results','Reference scenario loss: default plus 34.57, original general minus 15.94, v2 minus 21.35 and v3 minus 28.61. The earlier tailored strategy reached minus 4.43.')
    row=next(r for r in rows if r['scenario']=='r2' and r['seed']==2026)
    zero=230;scale=4.4
    c.line(60,zero,1340,zero,MIST,2);c.text(50,zero+7,'0',23,MIST,anchor='end')
    for x,key,label,col in [(200,'default','Default',CORAL),(530,'original','Original general',SKY),(860,'v2','v2',SKY),(1190,'v3','v3',TEAL)]:
        value=row[key];end=zero-value*scale
        c.rect(x-85,min(zero,end),170,abs(value)*scale,col,col,6)
        c.text(x,end+(-20 if value>0 else 45),num(value),39,col,700,'middle')
        c.text(x,460,label,27,FOAM,600,'middle')
    tailored=zero+4.43*scale;c.line(60,tailored,1340,tailored,AMBER,2,'8 7')
    c.text(690,36,'Earlier tailored solution: −4.43',24,AMBER,anchor='middle')
    c.text(30,93,'Worse',21,CORAL);c.text(30,390,'Better',21,TEAL)
    return c.finish()


def scenarios(rows):
    c=Canvas('scenario-results','Same-scale loss comparison: hub closure plus 83.55 to minus 35.26, scarce fleet plus 17.42 to minus 108.86, and stress case plus 123.13 to minus 4.27. Stress-case v2 is plus 40.54.')
    scale=c.axis(380,1300,425,-125,140,[-100,-50,0,50,100])
    c.line(scale(0),30,scale(0),415,MIST,2,'6 7')
    for i,(key,label) in enumerate([('a2','Hub closure'),('a3','Scarce fleet'),('h3','Long closure + overlap')]):
        y=95+i*135;r=next(x for x in rows if x['scenario']==key and x['seed']==2026)
        c.text(10,y+8,label,27,FOAM,600);c.line(scale(r['v3']),y,scale(r['default']),y,LINE,7)
        for version,color in [('default',CORAL),('v3',TEAL)]:
            x=scale(r[version]);c.circle(x,y,11,color);c.text(x,y-25,num(r[version]),29,color,600,'middle')
        if key=='h3':c.circle(scale(r['v2']),y,8,AMBER);c.text(scale(r['v2']),y+36,'v2 '+num(r['v2']),23,AMBER,anchor='middle')
    c.text(440,495,'← better',24,TEAL);c.text(1300,495,'worse →',24,CORAL,anchor='end')
    return c.finish()


def all_runs(rows,summaries):
    c=Canvas('summary','All 15 scenario-seed combinations improve from v2 to v3, with more delivered cargo in every case. Mean loss decreases from minus 24.00 to minus 39.43.')
    c.text(15,32,'Each line is one scenario–seed comparison',26,MIST)
    for i,row in enumerate(rows):
        x=30+i*92
        y=lambda v: 80+(45-v)/160*240
        c.line(x,y(row['v2']),x+45,y(row['v3']),TEAL,3)
        c.circle(x,y(row['v2']),5,MIST);c.circle(x+45,y(row['v3']),6,TEAL)
        c.text(x+20,355,row['scenario'],18,MIST,anchor='middle');c.text(x+20,380,str(row['seed']),17,MIST,anchor='middle')
    c.tag(15,420,'15 / 15 lower losses',width=360);c.tag(410,420,'15 / 15 more delivered cargo',width=485)
    s=summaries['mean_15'];c.text(1170,438,'Mean loss',22,MIST,anchor='middle');c.text(1170,480,f'{num(s["v2"])} → {num(s["v3"])}',35,TEAL,700,'middle')
    c.text(1370,32,'Gray: v2 · teal: v3 · down is better',22,TEAL,anchor='end')
    return c.finish()


def common(summaries):
    c=Canvas('common-results','Eleven common combinations: average loss improves minus 16.67 to minus 28.62 to minus 42.73. Worst-case loss improves plus 48.05 to plus 40.54 to minus 4.27.')
    for j,(key,title,lo,hi) in enumerate([('mean_11','AVERAGE LOSS',-50,10),('worst_11','WORST CASE',-15,55)]):
        start=j*720;c.text(start+320,35,title,27,TEAL,600,'middle')
        y=lambda v: 355-(v-lo)/(hi-lo)*260
        c.line(start+50,y(0),start+620,y(0),MIST,2,'6 7');c.text(start+625,y(0)+7,'0',21,MIST)
        data=summaries[key];xs=[start+100,start+320,start+540]
        vals=[data[k] for k in ['original','v2','v3']]
        for i in range(2):c.line(xs[i],y(vals[i]),xs[i+1],y(vals[i+1]),TEAL,4)
        for x,v,label in zip(xs,vals,['Original','v2','v3']):
            c.circle(x,y(v),10,TEAL if v<0 else CORAL);c.text(x,y(v)-24,num(v),34,TEAL if v<0 else CORAL,700,'middle');c.text(x,425,label,25,FOAM,600,'middle')
    c.text(700,485,'Same 11 combinations for all three versions · lower is better',26,MIST,anchor='middle')
    return c.finish()


def robust(summaries):
    c=Canvas('robust-results','Reported robust scores on seven team cases: original minus 8.68, v2 minus 23.45, v3 minus 37.08. The best parallel alternative reports plus 4.18.')
    scale=c.axis(370,1330,440,-40,8,[-40,-30,-20,-10,0])
    c.line(scale(0),10,scale(0),425,MIST,2,'6 7')
    for i,(key,label,color) in enumerate([('original','Original general',SKY),('v2','Version 2',SKY),('v3','Version 3',TEAL),('parallel_alternative','Parallel alternative',CORAL)]):
        y=45+i*105;v=summaries['robust_7'][key];x=scale(v);z=scale(0)
        c.text(15,y+15,label,27,FOAM,600);c.rect(min(x,z),y-15,abs(x-z),40,color,color,5);c.text(x-15 if v<0 else x+15,y+15,num(v),31,color,700,'end' if v<0 else 'start')
    c.text(700,498,'Mean + variability penalty + worst-case penalty',25,MIST,anchor='middle')
    return c.finish()


def lessons():
    c=Canvas('lessons','Three lessons recalled visually: adapt to the current network, anticipate and revise the route, and inspect the worst case to discover almost-empty vessel bunching.')
    for i,(title,sub) in enumerate([('GENERALITY','Read the network you have'),('ANTICIPATE + REVISE','Prepare, then update the plan'),('LEARN FROM THE WORST','Inspect individual departures')]):
        x=i*475;c.text(x+220,40,title,25,TEAL,600,'middle');c.text(x+220,450,sub,24,MIST,anchor='middle')
    for x,y in [(45,195),(200,125),(360,225),(160,340)]:
        c.line(200,230,x,y,SKY,3);c.circle(x,y,14,FOAM)
    c.circle(200,230,27,TEAL);c.path('M80 100 Q190 20 335 100',TEAL,3,arrow=True)
    c.path('M510 280 H890',CORAL,3,'8 10');c.cross(695,280,r=18)
    c.path('M510 280 Q700 50 890 280',TEAL,5,arrow=True);c.ship(630,125,140)
    c.circle(1160,235,130,DEEP,SKY);c.line(1255,330,1350,425,SKY,12)
    c.ship(1035,175,125)
    for x in [1170,1245]:c.ship(x,205,70,loaded=False)
    c.text(1170,300,'Nearly empty',23,AMBER,600,'middle')
    return c.finish()


def limitations():
    c=Canvas('limitations','Results are from simulation. Recovery still loses about 17 points between measured days 120 and 210. Only four of ten scenarios have more than one seed.')
    c.rect(0,40,420,380);c.text(210,88,'SIMULATION',27,TEAL,600,'middle')
    c.path('M50 230 L195 145 L340 260 L140 330 Z',SKY,4)
    for x,y in [(50,230),(195,145),(340,260),(140,330)]:c.circle(x,y,9,FOAM)
    c.text(210,385,'Evidence within tested conditions',21,MIST,anchor='middle')
    c.text(695,85,'Recovery still costs',27,CORAL,600,'middle');c.line(470,300,920,300,MIST,3)
    c.rect(535,170,270,130,CORAL,CORAL,6);c.text(670,222,'≈17 points',37,DEEP,700,'middle');c.text(670,263,'lost during recovery',20,DEEP,anchor='middle')
    c.text(535,340,'Day 120',23,MIST,anchor='middle');c.text(805,340,'Day 210',23,MIST,anchor='middle')
    c.text(1180,85,'Seed coverage',27,TEAL,600,'middle')
    for i in range(10):
        x=1020+(i%5)*75;y=160+(i//5)*100;c.circle(x,y,22,TEAL if i<4 else DEEP,TEAL if i<4 else LINE)
    c.text(1170,350,'4 / 10',60,TEAL,700,'middle');c.text(1170,396,'scenarios with multiple seeds',21,MIST,anchor='middle')
    return c.finish()


def next_steps():
    c=Canvas('next-steps','Next experiments: sweep the light-vessel threshold from 0.3 to 0.7, test zero post-disruption protection, and validate every scenario with two seeds.')
    c.text(20,35,'01  Nearly empty threshold',28,TEAL,600)
    c.line(70,125,1330,125,MIST,3)
    for i,v in enumerate([.3,.4,.5,.6,.7]):
        x=70+i*315;c.circle(x,125,12 if v==.5 else 8,TEAL if v==.5 else MIST);c.text(x,171,f'{v:.1f}',25,TEAL if v==.5 else MIST,600,'middle')
    c.text(700,91,'Delivered: 0.5 × usual load',23,TEAL,anchor='middle')
    c.text(20,255,'02  Recovery protection',28,TEAL,600);c.tag(40,292,'¼ cycle',AMBER,230);c.line(290,314,440,314,TEAL,3,arrow=True);c.tag(465,292,'Test zero',TEAL,230)
    c.text(790,255,'03  Two seeds for every scenario',28,TEAL,600)
    for i,label in enumerate(['r2','a1','a2','a3','a5','a6','a7','a8','h2','h3']):
        x=800+i*59;c.text(x,305,label,18,MIST,anchor='middle');c.circle(x,340,11,DEEP,TEAL);c.circle(x,385,11,DEEP,TEAL)
    c.text(790,445,'Target: ten scenarios × two seeds',24,MIST)
    return c.finish()


def closing():
    c=Canvas('closing','A continuous route links a general strategy, anticipation, replanning and recovery.',220)
    c.path('M60 100 Q270 10 480 100 T900 100 T1340 100',TEAL,5,arrow=True)
    for x,label in [(60,'General'),(480,'Anticipate'),(900,'Replan'),(1340,'Recover')]:c.port(x,100,label)
    c.ship(625,30,145)
    return c.finish()
