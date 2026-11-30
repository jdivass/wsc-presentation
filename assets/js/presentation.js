(function(){
/* bubbles */
const bb=document.getElementById('bubbles');
for(let i=0;i<26;i++){const d=document.createElement('div');d.className='bub';const z=4+Math.random()*12;d.style.width=d.style.height=z+'px';d.style.left=Math.random()*100+'%';d.style.animationDuration=(10+Math.random()*16)+'s';d.style.animationDelay=(-Math.random()*20)+'s';bb.appendChild(d);}
/* split headings into words */
document.querySelectorAll('.split').forEach(h=>{
  let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t));return;}const s=document.createElement('span');s.className='w';s.style.animationDelay=(0.08+i++*0.07)+'s';s.textContent=t;f.appendChild(s);});c.replaceWith(f);}else walk(c);});};walk(h);});
const slides=[...document.querySelectorAll('.slide')];let laneTimer=null;
function count(el){const target=parseFloat(el.dataset.count),dec=+(el.dataset.dec||0),pre=el.dataset.prefix||'',suf=el.dataset.suffix||'';const t0=performance.now(),d=1500;
  const fmt=v=>(v<0?'−':pre)+Math.abs(v).toFixed(dec)+suf;
  (function step(t){const k=Math.min(1,(t-t0)/d),e=1-Math.pow(1-k,3);el.textContent=fmt(target*e);if(k<1)requestAnimationFrame(step);})(t0);}
function show(s){
  slides.forEach(slide=>slide.classList.toggle('active',slide===s));
  s.querySelectorAll('[data-count]').forEach(el=>{el.textContent='0';setTimeout(()=>count(el),700);});
  s.querySelectorAll('.draw').forEach(p=>{p.style.transition='none';p.style.strokeDashoffset=2000;setTimeout(()=>{p.style.transition='stroke-dashoffset 2.2s ease';p.style.strokeDashoffset=0;},600);});
  clearInterval(laneTimer);
  const lane=s.querySelector('.lane');
  if(lane){setTimeout(()=>playLane(lane.id),700);laneTimer=setInterval(()=>playLane(lane.id),7500);}
  if(s.querySelector('#chart'))setTimeout(drawChart,600);
  if(s.querySelector('#routes'))drawRoutes();
}
/* network */
const P={"Los Angeles":[60,190],"New Jersey":[250,150],"Cartagena":[240,270],"Rotterdam":[430,95],"Hamburg":[465,78],"Tanger Med":[400,185],"Piraeus":[500,170],"Jebel Ali":[600,225],"Colombo":[675,295],"Singapore":[750,335],"Jakarta":[760,385],"Laem Chabang":[730,270],"Ho Chi Minh City":[770,285],"Shenzhen":[795,240],"Xiamen":[812,222],"Kaohsiung":[838,236],"Shanghai":[830,190],"Qingdao":[828,158],"Tianjin":[812,135],"Busan":[868,165]};
const R={S1:["Shanghai","Shenzhen","Singapore","Colombo","Piraeus","Tanger Med","Rotterdam","Hamburg"],S2:["Tianjin","Qingdao","Shanghai","Xiamen","Shenzhen","Kaohsiung","Busan"],S3:["Singapore","Ho Chi Minh City","Laem Chabang"],S4:["Shanghai","Kaohsiung","Los Angeles"],S5:["Shanghai","Shenzhen","Singapore","Colombo","New Jersey"],S6:["Hamburg","Rotterdam","Tanger Med","New Jersey","Cartagena"],S7:["Singapore","Colombo","Jebel Ali","Piraeus"],S8:["Singapore","Jakarta"],S9:["Tianjin","Qingdao","Busan","Los Angeles"]};
const C=["#2ee6c5","#5aa9ff","#ffc24b","#ff6b5e","#a78bfa","#34d399","#f472b6","#93c5fd","#fbbf24"];const ns='http://www.w3.org/2000/svg';
const gR=document.getElementById('routes'),gP=document.getElementById('ports'),gM=document.getElementById('movers');
Object.entries(R).forEach(([k,ports],i)=>{const pts=ports.map(p=>P[p]);let d='M'+pts[0].join(' ');
  for(let j=1;j<pts.length;j++){const a=pts[j-1],b=pts[j];const mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2-Math.min(60,Math.abs(a[0]-b[0])*.12);d+=' Q'+mx+' '+my+' '+b.join(' ');}
  const path=document.createElementNS(ns,'path');path.setAttribute('d',d);path.setAttribute('stroke',C[i]);path.setAttribute('opacity','.6');path.id='rt'+k;gR.appendChild(path);
  const dot=document.createElementNS(ns,'circle');dot.setAttribute('r','7');dot.setAttribute('fill',C[i]);
  const am=document.createElementNS(ns,'animateMotion');am.setAttribute('dur',(7+i*1.2)+'s');am.setAttribute('repeatCount','indefinite');am.setAttribute('keyPoints','0;1;0');am.setAttribute('keyTimes','0;.5;1');am.setAttribute('calcMode','linear');
  const mp=document.createElementNS(ns,'mpath');mp.setAttribute('href','#rt'+k);am.appendChild(mp);dot.appendChild(am);gM.appendChild(dot);});
Object.entries(P).forEach(([n,[x,y]],k)=>{const c=document.createElementNS(ns,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r','5');c.setAttribute('fill','#e8f3fb');
  const a=document.createElementNS(ns,'animate');a.setAttribute('attributeName','r');a.setAttribute('values','5;9;5');a.setAttribute('dur','2.4s');a.setAttribute('begin',(k*0.13)+'s');a.setAttribute('repeatCount','indefinite');c.appendChild(a);gP.appendChild(c);});
function drawRoutes(){[...gR.children].forEach((p,i)=>{const L=p.getTotalLength();p.style.transition='none';p.style.strokeDasharray=L;p.style.strokeDashoffset=L;setTimeout(()=>{p.style.transition='stroke-dashoffset 1.8s ease '+(i*0.18)+'s';p.style.strokeDashoffset=0;},500);});}
/* lanes */
const lanes={laneA:[{s:3,e:3},{s:8,e:27},{s:12,e:51},{s:63,e:76}],
 laneB:[{s:4,e:4,full:1,t:'4,284 TEU'},{s:6,e:16,t:'135 TEU'},{s:8,e:28,t:'28 TEU'},{s:10,e:40,t:'25 TEU'},{s:12,e:52,t:'28 TEU'},{s:14,e:64,t:'6 TEU'},{s:16,e:76,t:'17 TEU'},{s:86,e:88,full:1,t:'+40 days'}]};
function playLane(id){const lane=document.getElementById(id);if(!lane)return;lane.querySelectorAll('.vessel').forEach(v=>v.remove());const w=lane.clientWidth||1380;
  const vs=lanes[id].map(sh=>{const v=document.createElement('div');v.className='vessel';v.style.transition='none';v.style.left=(sh.s/100*(w-110))+'px';
    v.innerHTML='<svg width="110" height="55"><use href="#'+(sh.full||id==='laneA'?'ship':'shipempty')+'"/></svg>'+(sh.t?'<span>'+sh.t+'</span>':'');lane.appendChild(v);return [v,sh];});
  setTimeout(()=>vs.forEach(([v,sh])=>{v.style.transition='';v.style.left=(sh.e/100*(w-110))+'px';}),1400);}
/* chart */
const data=[["Round 2 official",34.57,-28.61],["Long ocean detours",46.74,-48.56],["Hub closure",83.55,-35.26],["Scarce fleet, +40% demand",17.42,-108.86],["Renamed, slower network",15.61,-62.73],["40-day port closure",123.13,-4.27]];
function drawChart(){const ch=document.getElementById('chart');ch.innerHTML='';const max=125;
  data.forEach(([n,d,v],k)=>{const row=document.createElement('div');row.className='row';
    row.innerHTML='<div class="name">'+n+'</div><div class="track"><div class="zero"></div><div class="b def"><em>+'+d.toFixed(2)+'</em></div><div class="b v3"><em>−'+Math.abs(v).toFixed(2)+'</em></div></div>';ch.appendChild(row);
    setTimeout(()=>{row.querySelector('.def').style.width=(Math.min(d,max)/max*50)+'%';},120+k*220);
    setTimeout(()=>{row.querySelector('.v3').style.width=(Math.min(Math.abs(v),max)/max*50)+'%';},900+k*220);});}
Reveal.on('ready', event => show(event.currentSlide));
Reveal.on('slidechanged', event => show(event.currentSlide));
Reveal.initialize({width:1600,height:900,margin:0,hash:true,slideNumber:true,transition:'fade',plugins:[RevealNotes]});
})();
