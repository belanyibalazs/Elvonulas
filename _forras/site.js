{
const $=s=>document.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const stack=[];
function push(k){history.pushState({k},'');stack.push(k)}
function wire(root){$$('.gal',root).forEach(g=>{const tr=g.querySelector('.track'),n=tr.children.length,c=g.querySelector('.cnt');
 tr.addEventListener('scroll',()=>{c.textContent=(Math.round(tr.scrollLeft/tr.clientWidth)+1)+' / '+n},{passive:true});
 $$('.sl',g).forEach(b=>b.addEventListener('click',()=>lbOpen(g,+b.dataset.i)))})}
const sh=$('#sheet'),shin=$('#shin');
function shOpen(card){shin.innerHTML=card.querySelector('template').innerHTML;wire(shin);sh.scrollTop=0;sh.classList.add('open');document.body.style.overflow='hidden';push('sh')}
function shClose(){sh.classList.remove('open');document.body.style.overflow=''}
$$('.info').forEach(b=>b.onclick=()=>shOpen(b.closest('.card')));
$('#shx').onclick=()=>history.back();
const lb=$('#lb'),lbtr=$('#lbtr'),lbt=$('#lbt');let cur=[];
function upd(){lbt.textContent=(Math.round(lbtr.scrollLeft/lbtr.clientWidth)+1)+' / '+cur.length}
function lbOpen(g,i){cur=JSON.parse(g.dataset.photos);
 lbtr.innerHTML=cur.map(u=>'<div class=lb-s><img src="'+u.replace('im_w=1200','im_w=1440').replace(/"/g,'&quot;')+'" alt=""></div>').join('');
 lb.classList.add('open');document.body.style.overflow='hidden';requestAnimationFrame(()=>{lbtr.scrollLeft=i*lbtr.clientWidth;upd()});push('lb')}
function lbClose(){lb.classList.remove('open');lbtr.innerHTML='';if(!sh.classList.contains('open'))document.body.style.overflow=''}
lbtr.addEventListener('scroll',upd,{passive:true});
lbtr.addEventListener('click',e=>{const s=e.target.closest('.lb-s');if(!s||e.target.tagName!=='IMG')return;
 if(s.classList.toggle('z')){const r=e.target.getBoundingClientRect(),fx=(e.clientX-r.left)/r.width,fy=(e.clientY-r.top)/r.height;requestAnimationFrame(()=>{s.scrollLeft=fx*s.scrollWidth-s.clientWidth/2;s.scrollTop=fy*s.scrollHeight-s.clientHeight/2})}});
const go=d=>lbtr.scrollBy({left:d*lbtr.clientWidth,behavior:'smooth'});
$('#lbx').onclick=()=>history.back();$('#lbp').onclick=()=>go(-1);$('#lbn').onclick=()=>go(1);
addEventListener('popstate',()=>{const k=stack.pop();if(k==='lb')lbClose();else if(k==='sh')shClose()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&stack.length)history.back();if(lb.classList.contains('open')){if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)}});
wire($('#grid'));
let f='all',so='n';const grid=$('#grid');
function apply(){const cs=$$('.card',grid);cs.sort((a,b)=>a.dataset[so]-b.dataset[so]).forEach(c=>grid.appendChild(c));cs.forEach(c=>c.hidden=!(f==='all'||c.dataset.g===f))}
$$('[data-f]').forEach(b=>b.onclick=()=>{$$('[data-f]').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;apply()});
$$('[data-s]').forEach(b=>b.onclick=()=>{$$('[data-s]').forEach(x=>x.classList.remove('on'));b.classList.add('on');so=b.dataset.s;apply()});
}
{
// ===== Szavazás: Google Űrlap (írás) + a válasz-táblázat (olvasás) =====
const FORM='https://docs.google.com/forms/d/e/1FAIpQLSd3nI9wf722lt15s4FlAJTIvLl2zamMzAHg-gw0b_hrGRsIXA/formResponse',ENTRY='entry.1951509208';
const SHEET='https://docs.google.com/spreadsheets/d/1Iu5IWS3S-jg-o7MT6vAH3a4mhIBnw5NI6J5ZmZ8yxr0/gviz/tq?tqx=out:csv';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const ls={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
let me=ls.get('elv_me','');let remote={};let local=ls.get('elv_local',[]);// local: [{n,k,v,t}]
function parseCSV(t){const rows=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c=='"'){if(t[i+1]=='"'){f+='"';i++}else q=false}else f+=c}else if(c=='"')q=true;else if(c==','){r.push(f);f=''}else if(c=='\n'){r.push(f);rows.push(r);r=[];f=''}else if(c!='\r')f+=c}if(f||r.length){r.push(f);rows.push(r)}return rows}
async function load(){try{const res=await fetch(SHEET+'&_='+Date.now());if(!res.ok)throw 0;const rows=parseCSV(await res.text()).slice(1);const ev=[];
 rows.forEach(r=>{try{const o=JSON.parse(r[1]);if(o&&o.n&&o.k)ev.push(o)}catch(e){}});ev.sort((a,b)=>a.t-b.t);remote={};ev.forEach(o=>{(remote[o.k]??={})[o.n.trim()]=o.v});
 local=local.filter(l=>!ev.some(o=>o.n===l.n&&o.k===l.k&&o.t>=l.t));ls.set('elv_local',local)}catch(e){}render()}
function state(){const s=JSON.parse(JSON.stringify(remote));local.forEach(o=>{(s[o.k]??={})[o.n]=o.v});return s}
function names(){const set=new Set();Object.values(state()).forEach(m=>Object.keys(m).forEach(n=>set.add(n)));return[...set]}
function render(){const s=state();$$('.vote').forEach(v=>{const k=v.dataset.k,m=s[k]||{},likers=Object.keys(m).filter(n=>m[n]);
 const b=v.querySelector('.like'),on=!!(me&&m[me]);b.setAttribute('aria-pressed',on);b.querySelector('.h').textContent=on?'♥':'♡';
 v.querySelector('.who').innerHTML=likers.length?'Tetszik: '+likers.map(n=>'<b>'+n.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')+'</b>').join(', '):'';
 const card=v.closest('.card');card.dataset.v=-likers.length;const h=card.querySelector('.hearts');h.hidden=!likers.length;h.textContent='♥ '+likers.length})}
async function send(k,v){const o={n:me,k,v,t:Date.now()};local.push(o);ls.set('elv_local',local);render();
 try{await fetch(FORM,{method:'POST',mode:'no-cors',body:new URLSearchParams({[ENTRY]:JSON.stringify(o)})})}catch(e){}}
const wd=$('#wd'),wdi=$('#wdi');let pending=null;
function ask(then){pending=then;wdi.value=me;$('#wdn').innerHTML=names().map(n=>'<button>'+n.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')+'</button>').join('');
 $$('#wdn button').forEach(b=>b.onclick=()=>{wdi.value=b.textContent});wd.hidden=false;setTimeout(()=>wdi.focus(),50)}
$('#wdc').onclick=()=>{wd.hidden=true;pending=null};
$('#wdo').onclick=()=>{const n=wdi.value.trim();if(!n)return wdi.focus();me=n.charAt(0).toUpperCase()+n.slice(1);ls.set('elv_me',me);wd.hidden=true;meLine();const p=pending;pending=null;p&&p()};
wdi.addEventListener('keydown',e=>{if(e.key==='Enter')$('#wdo').click()});
$$('.vote .like').forEach(b=>b.onclick=()=>{const k=b.closest('.vote').dataset.k;const go=()=>{const m=state()[k]||{};send(k,m[me]?0:1)};me?go():ask(go)});
function meLine(){let el=$('#meline');if(!el){el=document.createElement('p');el.id='meline';el.className='me';$('header').appendChild(el)}
 el.innerHTML=me?'Szavazol mint <b>'+me.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')+'</b> · <a id=chg>nem te vagy?</a>':'Jelöld szívvel, ami tetszik – a többiek is látják.';
 const c=$('#chg');if(c)c.onclick=()=>ask(render)}
meLine();render();load();setInterval(load,60000);addEventListener('visibilitychange',()=>{if(!document.hidden)load()});
}
