/* Original shipping illustrations, controlled by the active Reveal slide. */
(() => {
  'use strict';
  const ns = 'http://www.w3.org/2000/svg';
  const ports = {"Los Angeles":[60,190],"New Jersey":[250,150],"Cartagena":[240,270],"Rotterdam":[430,95],"Hamburg":[465,78],"Tanger Med":[400,185],"Piraeus":[500,170],"Jebel Ali":[600,225],"Colombo":[675,295],"Singapore":[750,335],"Jakarta":[760,385],"Laem Chabang":[730,270],"Ho Chi Minh City":[770,285],"Shenzhen":[795,240],"Xiamen":[812,222],"Kaohsiung":[838,236],"Shanghai":[830,190],"Qingdao":[828,158],"Tianjin":[812,135],"Busan":[868,165]};
  const routes = {S1:["Shanghai","Shenzhen","Singapore","Colombo","Piraeus","Tanger Med","Rotterdam","Hamburg"],S2:["Tianjin","Qingdao","Shanghai","Xiamen","Shenzhen","Kaohsiung","Busan"],S3:["Singapore","Ho Chi Minh City","Laem Chabang"],S4:["Shanghai","Kaohsiung","Los Angeles"],S5:["Shanghai","Shenzhen","Singapore","Colombo","New Jersey"],S6:["Hamburg","Rotterdam","Tanger Med","New Jersey","Cartagena"],S7:["Singapore","Colombo","Jebel Ali","Piraeus"],S8:["Singapore","Jakarta"],S9:["Tianjin","Qingdao","Busan","Los Angeles"]};
  const colors = ['#2ee6c5', '#5aa9ff', '#ffc24b', '#ff6b5e', '#a78bfa', '#34d399', '#f472b6', '#93c5fd', '#fbbf24'];
  // These paths illustrate connections, not geographic scale or complete service loops.
  const lanes = {
    laneA: [{ start: 3, end: 3 }, { start: 8, end: 27 }, { start: 12, end: 51 }, { start: 63, end: 76 }],
    laneB: [
      { start: 4, end: 4, full: true, label: '4,284 TEU' },
      { start: 6, end: 16, label: '135 TEU' },
      { start: 8, end: 28, label: '28 TEU' },
      { start: 10, end: 40, label: '25 TEU' },
      { start: 12, end: 52, label: '28 TEU' },
      { start: 14, end: 64, label: '6 TEU' },
      { start: 16, end: 76, label: '17 TEU' },
      { start: 86, end: 88, full: true, label: '+40 days' },
    ],
  };

  function svg(tag, attributes) {
    const node = document.createElementNS(ns, tag);
    Object.entries(attributes).forEach(([key, value]) => node.setAttribute(key, value));
    return node;
  }

  function initialize() {
    const routeGroup = document.getElementById('routes');
    const portGroup = document.getElementById('ports');
    const moverGroup = document.getElementById('movers');
    if (!routeGroup || routeGroup.childElementCount) return;
    Object.entries(routes).forEach(([name, stops], index) => {
      const points = stops.map(port => ports[port]);
      let pathData = `M${points[0].join(' ')}`;
      points.slice(1).forEach((point, i) => {
        const previous = points[i];
        const x = (previous[0] + point[0]) / 2;
        const y = (previous[1] + point[1]) / 2 - Math.min(60, Math.abs(previous[0] - point[0]) * 0.12);
        pathData += ` Q${x} ${y} ${point.join(' ')}`;
      });
      routeGroup.append(svg('path', { d: pathData, stroke: colors[index], opacity: 0.6, id: `rt${name}` }));
      const dot = svg('circle', { r: 7, fill: colors[index] });
      const motion = svg('animateMotion', {
        dur: `${7 + index * 1.2}s`, repeatCount: 'indefinite',
        keyPoints: '0;1;0', keyTimes: '0;.5;1', calcMode: 'linear',
      });
      motion.append(svg('mpath', { href: `#rt${name}` }));
      dot.append(motion);
      moverGroup.append(dot);
    });
    Object.entries(ports).forEach(([name, [x, y]]) => {
      const circle = svg('circle', { cx: x, cy: y, r: 5, fill: '#e8f3fb' });
      const title = svg('title', {});
      title.textContent = name;
      circle.append(title);
      portGroup.append(circle);
    });
  }

  function renderLane(lane, animate, later) {
    lane.querySelectorAll('.vessel').forEach(vessel => vessel.remove());
    const width = lane.clientWidth || 1380;
    const vessels = lanes[lane.id].map(ship => {
      const vessel = document.createElement('div');
      vessel.className = 'vessel';
      vessel.style.transition = 'none';
      vessel.style.left = `${(animate ? ship.start : ship.end) / 100 * (width - 110)}px`;
      const drawing = svg('svg', { width: 110, height: 55 });
      drawing.append(svg('use', { href: ship.full || lane.id === 'laneA' ? '#ship' : '#shipempty' }));
      vessel.append(drawing);
      if (ship.label) {
        const label = document.createElement('span');
        label.textContent = ship.label;
        vessel.append(label);
      }
      lane.append(vessel);
      return [vessel, ship];
    });
    if (animate) later(() => vessels.forEach(([vessel, ship]) => {
      vessel.style.transition = '';
      vessel.style.left = `${ship.end / 100 * (width - 110)}px`;
    }), 1400);
  }

  function show(slide, animate, later) {
    const lane = slide.querySelector('.lane');
    if (lane) {
      const play = () => {
        renderLane(lane, animate, later);
        if (animate) later(play, 7500);
      };
      play();
    }
    slide.querySelectorAll('.draw, #routes path').forEach(path => {
      const length = path.getTotalLength();
      path.style.transition = 'none';
      path.style.strokeDasharray = length;
      path.style.strokeDashoffset = animate ? length : 0;
      if (animate) later(() => {
        path.style.transition = 'stroke-dashoffset 2s ease';
        path.style.strokeDashoffset = 0;
      }, 300);
    });
  }

  window.WSCDiagrams = { initialize, show };
})();
