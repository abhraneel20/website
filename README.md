<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tune In — The Evolution of Wireless (1G to 7G)</title>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@400;500;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--ink:#17120d;--panel:#241c14;--panel2:#2e241a;--cream:#f4e9d3;--mut:#b9a98c;--amber:#ffb23e;--red:#e5533d;--teal:#4fd1b5;--violet:#b48cff;--line:rgba(244,233,211,.16)}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--ink);color:var(--cream);font-family:'DM Sans',sans-serif;line-height:1.6;overflow-x:hidden;
background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.015) 0 2px,transparent 2px 4px)}
h1,h2,h3{font-family:'Bebas Neue',sans-serif;font-weight:400;letter-spacing:.03em}
.mono{font-family:'Space Mono',monospace}
header{position:sticky;top:0;z-index:20;background:rgba(23,18,13,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav{max-width:1150px;margin:auto;padding:.7rem 1.2rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:.6rem}
.logo{font-family:'Bebas Neue';font-size:1.7rem;color:var(--amber);text-decoration:none;letter-spacing:.06em}
nav a{color:var(--mut);text-decoration:none;font-size:.88rem;margin-left:1.1rem}nav a:hover{color:var(--amber)}
.wrap{max-width:1150px;margin:auto;padding:0 1.2rem}
section{padding:3.5rem 0}
.tag{font-family:'Space Mono';font-size:.72rem;letter-spacing:.15em;text-transform:uppercase;color:var(--amber)}
h2{font-size:clamp(2.2rem,5vw,3.3rem);line-height:1.05;margin:.2rem 0 .6rem}
.lead{color:var(--mut);max-width:680px;margin-bottom:1.8rem}
.hero{padding:3rem 0 1rem;text-align:center}
.hero h1{font-size:clamp(3rem,10vw,7rem);line-height:.95;color:var(--cream)}
.hero h1 em{font-style:normal;color:var(--amber)}
.hero p{color:var(--mut);max-width:620px;margin:1rem auto 1.8rem}
.radio{background:linear-gradient(180deg,var(--panel2),var(--panel));border:2px solid #4a3a28;border-radius:22px;padding:1.4rem 1.4rem 1.8rem;box-shadow:0 20px 50px rgba(0,0,0,.5),inset 0 0 30px rgba(0,0,0,.4)}
.scale{position:relative;height:70px;margin:0 14px;border-bottom:2px solid #5a4630}
.tick{position:absolute;bottom:0;transform:translateX(-50%);text-align:center;cursor:pointer}
.tick i{display:block;width:2px;height:26px;background:var(--mut);margin:0 auto 4px}
.tick b{font-family:'Bebas Neue';font-size:1.4rem;font-weight:400;color:var(--mut);transition:.2s}
.tick.on b{color:var(--amber);text-shadow:0 0 12px var(--amber)}.tick.on i{background:var(--amber);height:38px}
.needle{position:absolute;bottom:-2px;width:3px;height:64px;background:var(--red);box-shadow:0 0 10px var(--red);transform:translateX(-50%);transition:left .45s cubic-bezier(.3,1.4,.5,1);pointer-events:none}
input[type=range]{width:100%;margin-top:1.3rem;accent-color:var(--amber);cursor:pointer}
.led{display:flex;justify-content:space-between;font-family:'Space Mono';font-size:.78rem;color:var(--mut);margin-top:.5rem;flex-wrap:wrap;gap:.4rem}
canvas{width:100%;height:150px;display:block;background:#0d0a07;border:1px solid #4a3a28;border-radius:10px;margin-top:1.1rem}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:1.6rem;margin-top:1.5rem}
.stat{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;margin:1rem 0 1.4rem}
.stat div{background:var(--ink);border:1px solid var(--line);border-radius:10px;padding:.7rem .85rem}
.stat small{font-family:'Space Mono';font-size:.66rem;color:var(--amber);text-transform:uppercase;display:block}
.stat span{font-size:.92rem}
.badge{display:inline-block;font-family:'Space Mono';font-size:.7rem;padding:.2rem .7rem;border-radius:99px;text-transform:uppercase;border:1px solid}
.b-established{color:var(--teal);border-color:var(--teal)}.b-projected{color:var(--amber);border-color:var(--amber);border-style:dashed}.b-speculative{color:var(--violet);border-color:var(--violet);border-style:dotted}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
.cols h4{font-family:'Space Mono';font-size:.75rem;text-transform:uppercase;margin-bottom:.4rem}
.cols ul{padding-left:1.1rem;color:var(--mut);font-size:.88rem}.cols li{margin-bottom:.3rem}
.split{display:grid;grid-template-columns:1.5fr 1fr;gap:1.6rem}
.up{border-left:4px solid var(--amber);padding:.5rem 1rem;margin:1rem 0;background:rgba(255,178,62,.07);border-radius:0 8px 8px 0;font-size:.92rem}
#ill{width:100%;background:#0d0a07;border:1px solid var(--line);border-radius:12px}
.tl{position:relative;margin-left:14px;border-left:3px solid #5a4630}
.ti{position:relative;padding:0 0 1.5rem 1.8rem;cursor:pointer}
.ti::before{content:'';position:absolute;left:-11px;top:6px;width:19px;height:19px;border-radius:50%;background:var(--ink);border:3px solid var(--c)}
.ti.on::before{background:var(--c);box-shadow:0 0 14px var(--c)}
.ti h3{font-size:1.7rem}.ti .yr{font-family:'Space Mono';font-size:.78rem;color:var(--mut)}
.ti p{color:var(--mut);font-size:.9rem}
.ti.future{opacity:.85}.ti.future::before{border-style:dashed}
.divider{margin:.4rem 0 1.2rem 1.8rem;font-family:'Space Mono';font-size:.72rem;color:var(--amber);text-transform:uppercase;letter-spacing:.1em}
.ctl{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:1rem}
select{width:100%;background:var(--ink);color:var(--cream);border:1px solid var(--line);border-radius:8px;padding:.6rem;font-family:'Space Mono'}
.cr{display:grid;grid-template-columns:100px 1fr 1fr;gap:.8rem;padding:.6rem 0;border-bottom:1px solid var(--line);font-size:.86rem}
.cr b{font-family:'Space Mono';font-size:.72rem;color:var(--amber);text-transform:uppercase;font-weight:400}
.bar{margin:.55rem 0}.bar .m{display:flex;justify-content:space-between;font-family:'Space Mono';font-size:.74rem;margin-bottom:.2rem}
.trk{height:12px;background:var(--ink);border-radius:99px;border:1px solid var(--line);overflow:hidden}.fil{height:100%;width:0}
.btn{background:var(--amber);color:var(--ink);border:none;border-radius:8px;padding:.65rem 1.3rem;font-family:'Space Mono';font-weight:700;cursor:pointer}
.two{display:grid;grid-template-columns:1fr 1fr;gap:1.4rem}
.fcard{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:1.5rem}
.fcard h3{font-size:2rem}.fcard ul{padding-left:1.2rem;color:var(--mut);margin-top:.7rem;font-size:.92rem}.fcard li{margin-bottom:.4rem}
.warn{background:rgba(180,140,255,.1);border:1px solid var(--violet);border-radius:10px;padding:1rem 1.2rem;margin-bottom:1.4rem;font-size:.92rem}
table{width:100%;border-collapse:collapse;font-size:.85rem;min-width:720px}
th,td{padding:.7rem .8rem;text-align:left;border-bottom:1px solid var(--line)}
th{font-family:'Space Mono';font-size:.7rem;text-transform:uppercase;color:var(--amber)}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:var(--panel)}
.refs{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.refs li{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:.9rem 1.1rem;font-size:.88rem}
.refs a{color:var(--teal);word-break:break-all;font-family:'Space Mono';font-size:.76rem}
footer{border-top:1px solid var(--line);padding:1.8rem 0;text-align:center;color:var(--mut);font-size:.82rem}
@media(max-width:900px){.stat{grid-template-columns:1fr 1fr}.cols,.split,.two,.refs{grid-template-columns:1fr}.tick b{font-size:1rem}}
@media(max-width:520px){nav a{margin-left:.6rem}.stat{grid-template-columns:1fr}}
</style>
</head>
<body>
<header><div class="nav"><a class="logo" href="#">TUNE IN ▸ 1G–7G</a>
<nav><a href="#dial">Dial</a><a href="#timeline">Timeline</a><a href="#compare">Compare</a><a href="#future">6G &amp; 7G</a><a href="#refs">Sources</a></nav></div></header>

<main class="wrap">
<section class="hero" id="dial">
<span class="tag">An interactive journey through the spectrum</span>
<h1>FROM CRACKLING VOICE<br>TO <em>TERAHERTZ</em></h1>
<p>Turn the dial to tune into each generation of mobile communication. Where the lines turn dashed, the facts end and the predictions start.</p>
<div class="radio">
<div class="scale" id="scale"><div class="needle" id="needle"></div></div>
<input type="range" id="slider" min="0" max="6" step="1" value="4" aria-label="Select generation">
<div class="led"><span id="lAnth"></span><span id="lFreq"></span><span id="lRate"></span></div>
<canvas id="rf" width="1000" height="150"></canvas>
</div>
</section>

<section id="explorer">
<div class="panel">
<div style="display:flex;gap:.8rem;align-items:center;flex-wrap:wrap"><h2 id="dN" style="margin:0"></h2><span class="badge" id="dS"></span><span class="mono" style="color:var(--mut);font-size:.82rem" id="dE"></span></div>
<div class="split"><div>
<p class="lead" id="dD" style="margin:.6rem 0 0"></p>
<div class="up"><b>Major improvement:</b> <span id="dU"></span></div>
<div class="stat"><div><small>Frequencies</small><span id="dF"></span></div><div><small>Peak data rate</small><span id="dR"></span></div><div><small>Technology</small><span id="dT"></span></div><div><small>Latency</small><span id="dL"></span></div></div>
<div class="cols"><div><h4 style="color:var(--teal)">Advantages</h4><ul id="dA"></ul></div><div><h4 style="color:var(--red)">Limitations</h4><ul id="dLi"></ul></div><div><h4 style="color:var(--amber)">Applications</h4><ul id="dAp"></ul></div></div>
</div>
<div><svg id="ill" viewBox="0 0 260 230"></svg><p class="mono" style="font-size:.7rem;color:var(--mut);margin-top:.5rem" id="ilN"></p></div></div>
</div>
</section>

<section id="timeline">
<span class="tag">Timeline</span><h2>Four decades on one line</h2>
<p class="lead">Solid dots are deployed technologies. Dashed dots are research directions that may change. Click any entry to tune the dial.</p>
<div class="tl" id="tl"></div>
</section>

<section id="compare">
<span class="tag">Compare</span><h2>Generation vs generation</h2>
<div class="two">
<div class="fcard"><div class="ctl"><select id="sA"></select><select id="sB"></select></div><div id="cmp"></div></div>
<div class="fcard"><h3>Download race</h3><p class="mono" style="color:var(--mut);font-size:.78rem;margin-bottom:.6rem">Uses each generation's peak rate (real speeds are lower).</p>
<select id="size"><option value="5">Song · 5 MB</option><option value="1500" selected>HD movie · 1.5 GB</option><option value="50000">Game · 50 GB</option></select>
<div style="margin:.8rem 0"><button class="btn" id="run">▶ START RACE</button></div><div id="race"></div></div>
</div>
<div class="tw" style="margin-top:1.4rem"><table><thead><tr><th>Gen</th><th>Years</th><th>Technology</th><th>Frequencies</th><th>Peak rate</th><th>Latency</th><th>Status</th></tr></thead><tbody id="tb"></tbody></table></div>
</section>

<section id="future">
<span class="tag">Beyond today</span><h2>6G and 7G: what's next?</h2>
<div class="warn"><b>Read carefully:</b> 1G to 5G are deployed technologies. 6G is a <b>projection</b> (standards work is under way, commercial use is expected around 2030). 7G is only a <b>speculative concept</b> with no standard, timeline or agreed figures.</div>
<div class="two">
<div class="fcard"><h3>6G <span class="badge b-projected">Projected</span></h3><ul><li>ITU approved the IMT-2030 framework for 6G in 2023</li><li>Research targets: peak rates of 100 Gbps to 1 Tbps, latency around 0.1 ms</li><li>Sub-THz bands (above 100 GHz) alongside mid-band spectrum</li><li>Integrated sensing and communication, AI-native design</li><li>Satellite (non-terrestrial) networks integrated with cellular</li></ul></div>
<div class="fcard"><h3>7G <span class="badge b-speculative">Speculative</span></h3><ul><li>No definition exists; these are ideas, not predictions</li><li>Seamless space, air, ground and undersea coverage</li><li>Possible use of optical or quantum-assisted links</li><li>Immersive holographic presence and brain-interface concepts</li><li>Ambient, energy-harvesting devices that need no battery</li></ul></div>
</div>
</section>

<section id="refs">
<span class="tag">Sources</span><h2>References</h2>
<ul class="refs">
<li><b>3GPP</b>: releases and specifications (4G, 5G, 5G-Advanced, 6G studies)<br><a href="https://www.3gpp.org" target="_blank" rel="noopener">https://www.3gpp.org</a></li>
<li><b>ITU-R</b>: IMT-2020 (5G) and IMT-2030 (6G) recommendations<br><a href="https://www.itu.int/en/ITU-R" target="_blank" rel="noopener">https://www.itu.int/en/ITU-R</a></li>
<li><b>GSMA</b>: mobile industry reports and 5G data<br><a href="https://www.gsma.com" target="_blank" rel="noopener">https://www.gsma.com</a></li>
<li><b>IEEE Communications Society</b>: research on 5G, 6G and beyond<br><a href="https://www.comsoc.org" target="_blank" rel="noopener">https://www.comsoc.org</a></li>
<li><b>Ericsson</b>: Mobility Report and technology history<br><a href="https://www.ericsson.com/en/reports-and-papers/mobility-report" target="_blank" rel="noopener">https://www.ericsson.com/en/reports-and-papers/mobility-report</a></li>
<li><b>TRAI (India)</b>: telecom policy and spectrum data<br><a href="https://www.trai.gov.in" target="_blank" rel="noopener">https://www.trai.gov.in</a></li>
</ul>
<p class="mono" style="color:var(--mut);font-size:.74rem;margin-top:1rem">Data rates are theoretical peak figures; real-world speeds vary.</p>
</section>
</main>
<footer>Tune In · Activity 1 · Evolution of Wireless Communication</footer>

<script>
const G=[
{n:'1G',era:'1979–1990s',yr:'1979',st:'established',c:'#b9a98c',h:'First mobile phones',f:'800–900 MHz',r:'2.4 kbps',mb:.0024,l:'Not specified',t:'Analog FM, FDMA',d:'The first cellular networks (NTT Japan 1979, NMT 1981, AMPS 1983) carried analog voice only.',u:'Wireless voice calls that could hand over between cells.',a:['First true mobile telephony','Cell-to-cell handover'],li:['Unencrypted, easy to eavesdrop','Low capacity, poor quality','Bulky, expensive phones'],ap:['Car phones','Basic voice calls']},
{n:'2G',era:'1991–2000s',yr:'1991',st:'established',c:'#4fd1b5',h:'Digital voice and SMS',f:'900 / 1800 MHz (GSM)',r:'9.6 kbps (GSM) to ~384 kbps (EDGE)',mb:.384,l:'300–1000 ms',t:'GSM (TDMA), CDMA, GPRS/EDGE',d:'GSM launched in Finland in 1991 with digital voice, encryption and the Short Message Service.',u:'Digital signals: clearer calls, encryption, SMS, first mobile data.',a:['Encrypted digital voice','SMS and MMS','Better spectrum efficiency'],li:['Very slow data','Poor web browsing'],ap:['Text messaging','WAP browsing']},
{n:'3G',era:'2001–2010s',yr:'2001',st:'established',c:'#ffb23e',h:'Mobile internet',f:'~2 GHz band',r:'~2 Mbps (UMTS) to 42 Mbps (HSPA+)',mb:21,l:'100–500 ms',t:'WCDMA, CDMA2000, HSPA',d:'First launched commercially by NTT DoCoMo (2001). Brought mobile internet, video calling and early smartphones.',u:'Packet data fast enough for web, email and video calls.',a:['Mobile broadband','Video calling','Global roaming'],li:['High battery drain','Costly spectrum licences'],ap:['Smartphone apps','Mobile email and GPS']},
{n:'4G',era:'2009–today',yr:'2009',st:'established',c:'#e5533d',h:'All-IP broadband (LTE)',f:'700 MHz – 2.6 GHz',r:'100 Mbps – 1 Gbps (LTE-A)',mb:300,l:'20–50 ms',t:'OFDMA, MIMO, all-IP LTE',d:'LTE networks launched in Scandinavia in 2009. An all-IP network made HD video and app ecosystems practical.',u:'Much faster than 3G with far lower latency.',a:['HD streaming','VoLTE','Low latency'],li:['Cannot serve massive IoT','Congestion in dense areas'],ap:['Video streaming','Ride hailing','Social video']},
{n:'5G',era:'2019–today',yr:'2019',st:'established',c:'#4fd1b5',h:'Ultra-fast, low-latency, massive IoT',f:'Sub-6 GHz and mmWave (24–52 GHz+)',r:'Up to 20 Gbps (ITU target)',mb:10000,l:'1–10 ms (about 1 ms in URLLC)',t:'5G NR, massive MIMO, beamforming, slicing',d:'Deployed widely from 2019. 5G-Advanced (3GPP Release 18) improves it further from 2024.',u:'Three service types: faster mobile broadband, ultra-reliable low latency, massive IoT.',a:['Multi-Gbps speeds','Very low latency','Network slicing'],li:['mmWave has short range','Dense, costly infrastructure'],ap:['Smart factories','AR/VR','Remote operations']},
{n:'6G',era:'~2030 (projected)',yr:'~2030',st:'projected',c:'#ffb23e',h:'AI-native, sensing networks',f:'Mid-band plus sub-THz (>100 GHz)',r:'100 Gbps – 1 Tbps (research target)',mb:1000000,l:'~0.1–1 ms (target)',t:'AI-native air interface, ISAC, RIS',d:'Under research and early standardization. All values here are targets, not delivered performance.',u:'Targets: a network that also senses its environment, built-in AI, satellite integration.',a:['Terabit-class speeds (target)','Sensing built in','Near-global coverage'],li:['THz range is very short','High energy use','Not yet standardized'],ap:['Digital twins','Holographic communication','Autonomous systems']},
{n:'7G',era:'2040+ (speculative)',yr:'2040+',st:'speculative',c:'#b48cff',h:'A concept, not a plan',f:'Undefined',r:'Undefined (speculative)',mb:10000000,l:'Undefined',t:'Concepts only: space-air-ground-sea, quantum links',d:'7G has no definition, standard or timeline. It is a space for imagining what comes after 6G.',u:'Purely conceptual: seamless coverage everywhere and radically new interfaces.',a:['Complete coverage (idea)','Extreme capacity (idea)'],li:['No standard exists','Physics and energy are unknowns'],ap:['Research ideas only']}];
const $=id=>document.getElementById(id);let cur=4,t=0;
const sc=$('scale');
G.forEach((g,i)=>{const e=document.createElement('div');e.className='tick';e.style.left=(i/6*100)+'%';e.innerHTML='<b>'+g.n+'</b><i></i>';e.onclick=()=>go(i);sc.appendChild(e)});
const tl=$('tl');
G.forEach((g,i)=>{if(i===5){const d=document.createElement('div');d.className='divider';d.textContent='▼ Below this line: projections, not established facts';tl.appendChild(d)}
const e=document.createElement('div');e.className='ti'+(g.st!=='established'?' future':'');e.dataset.i=i;e.style.setProperty('--c',g.c);e.innerHTML='<span class="yr">'+g.yr+'</span><h3>'+g.n+' · '+g.h+'</h3><p>'+g.d+'</p>';e.onclick=()=>{go(i);$('dial').scrollIntoView()};tl.appendChild(e)});
const L=(id,a)=>$(id).innerHTML=a.map(x=>'<li>'+x+'</li>').join('');
function go(i){cur=i;const g=G[i];$('slider').value=i;
document.querySelectorAll('.tick').forEach((x,j)=>x.classList.toggle('on',j===i));
document.querySelectorAll('.ti').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));
$('needle').style.left=(i/6*100)+'%';
$('lAnth').textContent='STATION: '+g.n;$('lFreq').textContent='FREQ: '+g.f;$('lRate').textContent='PEAK: '+g.r.split('(')[0].trim();
$('dN').textContent=g.n+' — '+g.h;$('dS').textContent=g.st;$('dS').className='badge b-'+g.st;$('dE').textContent=g.era;
$('dD').textContent=g.d;$('dU').textContent=g.u;$('dF').textContent=g.f;$('dR').textContent=g.r;$('dT').textContent=g.t;$('dL').textContent=g.l;
L('dA',g.a);L('dLi',g.li);L('dAp',g.ap);ill(i)}
$('slider').oninput=e=>go(+e.target.value);
function ill(i){const g=G[i];let s='<circle cx="130" cy="70" r="6" fill="'+g.c+'"/><path d="M130 76 L112 190 M130 76 L148 190 M118 140 H142" stroke="'+g.c+'" stroke-width="3" fill="none"/>';
const dash=i>=5?'stroke-dasharray="5 5"':'';
for(let k=1;k<=i+1&&k<=6;k++)s+='<circle cx="130" cy="70" r="'+(k*17)+'" fill="none" stroke="'+g.c+'" opacity="'+(.85-k*.1)+'" '+dash+'/>';
const n=Math.min(2+i*2,12);for(let k=0;k<n;k++){const a=Math.PI*(.12+.76*k/(n-1)),r=70+(k%3)*12,x=130+Math.cos(a)*r*1.5,y=150+Math.sin(a)*38;s+='<rect x="'+(x-4)+'" y="'+(y-4)+'" width="8" height="8" rx="2" fill="'+g.c+'"/>'}
$('ill').innerHTML=s;$('ilN').textContent='Illustration: more coverage rings and connected devices with each generation'+(i>=5?' (dashed = concept)':'')}
const cv=$('rf'),cx=cv.getContext('2d');
function w(x,i,t){const p=x*.03-t;switch(i){case 0:return Math.sin(p+2*Math.sin(p*.12));case 1:return Math.sign(Math.sin(p*.7))*.7;case 2:return Math.sin(p)*.5+.5*Math.sin(p*7.3)*Math.sin(p*2.1);
case 3:{let s=0;for(let k=1;k<=5;k++)s+=Math.sin(p*k*1.3+k)/k;return s*.6}case 4:return Math.sin(p*3)*(.5+.5*Math.sin(p*.3));
case 5:{let s=0;for(let k=1;k<=8;k++)s+=Math.sin(p*k*2+k*1.7)/k;return s*.5}default:return Math.sin(p*5)*Math.sin(p*1.7)+.3*Math.sin(p*13)}}
function draw(){const W=cv.width,H=cv.height;cx.fillStyle='#0d0a07';cx.fillRect(0,0,W,H);cx.strokeStyle='rgba(244,233,211,.07)';cx.setLineDash([]);for(let y=0;y<H;y+=30){cx.beginPath();cx.moveTo(0,y);cx.lineTo(W,y);cx.stroke()}
cx.strokeStyle=G[cur].c;cx.lineWidth=2;cx.beginPath();for(let x=0;x<W;x++){const y=H/2+w(x,cur,t)*H*.34;x?cx.lineTo(x,y):cx.moveTo(x,y)}cx.stroke();t+=.05;requestAnimationFrame(draw)}
G.forEach((g,i)=>['sA','sB'].forEach(id=>{const o=document.createElement('option');o.value=i;o.textContent=g.n;$(id).appendChild(o)}));$('sA').value=3;$('sB').value=4;
const fm=n=>n>=100?Math.round(n).toLocaleString():n>=1?n.toFixed(1):n.toFixed(2);
function cmp(){const a=G[$('sA').value],b=G[$('sB').value];
$('cmp').innerHTML=[['Years','era'],['Frequency','f'],['Peak rate','r'],['Latency','l'],['Tech','t'],['Status','st']].map(r=>'<div class="cr"><b>'+r[0]+'</b><div>'+a[r[1]]+'</div><div>'+b[r[1]]+'</div></div>').join('')+'<p class="mono" style="font-size:.78rem;margin-top:.8rem;color:var(--amber)">'+b.n+' peak rate ≈ '+fm(b.mb/a.mb)+'× '+a.n+((a.st!=='established'||b.st!=='established')?' (includes projected or speculative figures)':'')+'</p>'}
$('sA').onchange=$('sB').onchange=cmp;
function tf(s){return s<.001?(s*1e6).toFixed(0)+' µs':s<1?(s*1e3).toFixed(1)+' ms':s<60?s.toFixed(1)+' s':s<3600?(s/60).toFixed(1)+' min':s<86400?(s/3600).toFixed(1)+' h':(s/86400).toFixed(1)+' days'}
function mk(){$('race').innerHTML=G.map((g,i)=>'<div class="bar"><div class="m"><span>'+g.n+(g.st!=='established'?' *':'')+'</span><span id="rt'+i+'">—</span></div><div class="trk"><div class="fil" id="rf'+i+'" style="background:'+g.c+'"></div></div></div>').join('')+'<p class="mono" style="font-size:.7rem;color:var(--mut)">* projected or speculative figure</p>'}
let tm;$('run').onclick=()=>{clearInterval(tm);mk();const mb=+$('size').value,ts=G.map(g=>mb*8/g.mb),lg=ts.map(s=>Math.log10(s*1e3+1)),mx=Math.max(...lg),du=lg.map(l=>.4+3.4*l/mx);let el=0;
tm=setInterval(()=>{el+=.05;let dn=true;G.forEach((g,i)=>{const p=Math.min(el/du[i],1);$('rf'+i).style.width=p*100+'%';if(p<1)dn=false;else $('rt'+i).textContent=tf(ts[i])});if(dn)clearInterval(tm)},50)};
$('tb').innerHTML=G.map(g=>'<tr><td><b>'+g.n+'</b></td><td>'+g.era+'</td><td>'+g.t+'</td><td>'+g.f+'</td><td>'+g.r+'</td><td>'+g.l+'</td><td><span class="badge b-'+g.st+'">'+g.st+'</span></td></tr>').join('');
go(4);cmp();mk();draw();
</script>
</body>
</html>
