{
const $=s=>document.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const stack=[];let lockY=0,locks=0;
function lock(){if(locks++)return;lockY=scrollY;const b=document.body.style;b.position='fixed';b.top=-lockY+'px';b.left='0';b.right='0';b.width='100%';b.overflow='hidden'}
function unlock(){if(!locks||--locks)return;const b=document.body.style;b.position=b.top=b.left=b.right=b.width=b.overflow='';scrollTo(0,lockY)}
function push(k){history.pushState({k},'');stack.push(k)}
function wire(root){$$('.gal',root).forEach(g=>{const tr=g.querySelector('.track'),n=tr.children.length,c=g.querySelector('.cnt');
 tr.addEventListener('scroll',()=>{c.textContent=(Math.round(tr.scrollLeft/tr.clientWidth)+1)+' / '+n},{passive:true});
 $$('.sl',g).forEach(b=>b.addEventListener('click',()=>lbOpen(g,+b.dataset.i)))})}
const sh=$('#sheet'),shin=$('#shin');
function shOpen(card){shin.innerHTML=card.querySelector('template').innerHTML;wire(shin);sh.scrollTop=0;sh.classList.add('open');lock();push('sh')}
function shClose(){sh.classList.remove('open');unlock()}
$$('.info').forEach(b=>b.onclick=()=>shOpen(b.closest('.card')));
$('#shx').onclick=()=>history.back();
const lb=$('#lb'),lbtr=$('#lbtr'),lbt=$('#lbt');let cur=[];
function upd(){lbt.textContent=(Math.round(lbtr.scrollLeft/lbtr.clientWidth)+1)+' / '+cur.length}
function lbOpen(g,i){cur=JSON.parse(g.dataset.photos);
 lbtr.innerHTML=cur.map(u=>'<div class=lb-s><img src="'+u.replace('im_w=1200','im_w=1440').replace(/"/g,'&quot;')+'" alt=""></div>').join('');
 lb.classList.add('open');lock();requestAnimationFrame(()=>{lbtr.scrollLeft=i*lbtr.clientWidth;upd()});push('lb')}
function lbClose(){lb.classList.remove('open');lbtr.innerHTML='';unlock()}
lbtr.addEventListener('scroll',upd,{passive:true});
lbtr.addEventListener('click',e=>{const s=e.target.closest('.lb-s');if(!s||e.target.tagName!=='IMG')return;
 if(s.classList.toggle('z')){const r=e.target.getBoundingClientRect(),fx=(e.clientX-r.left)/r.width,fy=(e.clientY-r.top)/r.height;requestAnimationFrame(()=>{s.scrollLeft=fx*s.scrollWidth-s.clientWidth/2;s.scrollTop=fy*s.scrollHeight-s.clientHeight/2})}});
const go=d=>lbtr.scrollBy({left:d*lbtr.clientWidth,behavior:'smooth'});
$('#lbx').onclick=()=>history.back();$('#lbp').onclick=()=>go(-1);$('#lbn').onclick=()=>go(1);
addEventListener('popstate',()=>{const k=stack.pop();if(k==='lb')lbClose();else if(k==='sh')shClose()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&stack.length)history.back();if(lb.classList.contains('open')){if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)}});
wire($('#grid'));
let f='all',so='n';const grid=$('#grid');
const F={j:0,e:0,z:0,p:60000,t:180},F0=JSON.stringify(F);try{Object.assign(F,JSON.parse(localStorage.getItem('elv_flt')||'{}'))}catch(e){}
const pr=$('#pr'),tr=$('#tr'),fmtP=v=>v.toLocaleString('hu-HU').replace(/\u00a0/g,' ')+' Ft',fmtT=m=>m<60?m+' perc':Math.floor(m/60)+' óra'+(m%60?' '+m%60+' perc':'');
function ok(c){const d=c.dataset;return(!F.j||d.j==='1')&&(!F.e||d.e==='1')&&(!F.z||d.z==='1')&&+d.p<=F.p&&+d.t<=F.t}
function apply(){const cs=$$('.card',grid);cs.sort((a,b)=>a.dataset[so]-b.dataset[so]).forEach(c=>grid.appendChild(c));let n=0;cs.forEach(c=>{const v=(f==='all'||c.dataset.g===f)&&ok(c);c.hidden=!v;n+=v});
 $$('[data-x]').forEach(b=>{const on=!!F[b.dataset.x];b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);b.querySelector('small').textContent=on?'✓ csak ilyen':'mindegy'});
 pr.value=F.p;tr.value=F.t;$('#pv').textContent=fmtP(F.p);$('#tv').textContent=fmtT(F.t);
 const act=JSON.stringify(F)!==F0;$('#fc').textContent=act||f!=='all'?n+' / '+cs.length+' ház látszik':cs.length+' ház';$('#frs').hidden=!act;$('#empty').hidden=n>0;
 try{localStorage.setItem('elv_flt',JSON.stringify(F))}catch(e){}}
$$('[data-x]').forEach(b=>b.onclick=()=>{F[b.dataset.x]=F[b.dataset.x]?0:1;apply()});
pr.oninput=()=>{F.p=+pr.value;apply()};tr.oninput=()=>{F.t=+tr.value;apply()};
$('#frs').onclick=()=>{Object.assign(F,JSON.parse(F0));apply()};

$$('[data-f]').forEach(b=>b.onclick=()=>{$$('[data-f]').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;apply()});
$$('[data-s]').forEach(b=>b.onclick=()=>{$$('[data-s]').forEach(x=>x.classList.remove('on'));b.classList.add('on');so=b.dataset.s;apply()});apply();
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
 rows.forEach(r=>{try{const o=JSON.parse(r[1]);if(o&&o.n&&o.k)ev.push(o)}catch(e){}});ev.sort((a,b)=>a.t-b.t);remote={};ev.forEach(o=>{(remote[o.k]??={})[o.n.trim()]={v:o.v,r:o.r||'',p:o.p||[]}});
 local=local.filter(l=>!ev.some(o=>o.n===l.n&&o.k===l.k&&o.t>=l.t));ls.set('elv_local',local)}catch(e){}render()}
function state(){const s=JSON.parse(JSON.stringify(remote));local.forEach(o=>{(s[o.k]??={})[o.n]={v:o.v,r:o.r||'',p:o.p||[]}});return s}
function names(){const set=new Set();Object.values(state()).forEach(m=>Object.keys(m).forEach(n=>set.add(n)));return[...set]}
const esc=x=>String(x).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
function render(){const s=state();$$('#grid .card').forEach(card=>{const k=card.id,m=s[k]||{},ns=Object.keys(m);
 const likers=ns.filter(n=>m[n].v===1),haters=ns.filter(n=>m[n].v===-1),mine=me&&m[me]?m[me].v:0;
 card.querySelector('.like').setAttribute('aria-pressed',mine===1);card.querySelector('.nope').setAttribute('aria-pressed',mine===-1);
 let h='';if(likers.length)h+='<span class=yes>♥ '+likers.map(esc).join(', ')+'</span>';
 if(haters.length)h+='<span class=no>👎 '+haters.map(n=>'<b>'+esc(n)+'</b>'+(m[n].r?': '+esc(m[n].r):'')).join(' · ')+'</span>';
 card.querySelector('.who').innerHTML=h;card.dataset.v=haters.length*1-likers.length*2});renderPrefs(s)}
function renderPrefs(s){const m=(s||state())._pref||{},ns=Object.keys(m).filter(n=>m[n].v===2);const pl=$('#pl');if(!pl)return;
 pl.innerHTML=ns.length?ns.map(n=>'<div class=pi><b>'+esc(n)+'</b>'+(m[n].p.length?'<span class=pt>'+m[n].p.map(esc).join(' · ')+'</span>':'')+(m[n].r?'<span class=pr>„'+esc(m[n].r)+'”</span>':'')+'</div>').join(''):'<p class=pe>Még senki nem írt. Légy te az első!</p>';
 if(me&&m[me]&&!pdirty){$$('#pc button').forEach(b=>b.classList.toggle('on',m[me].p.includes(b.textContent)));$('#pt').value=m[me].r||''}}

async function send(k,v,r,p){const o={n:me,k,v,t:Date.now()};if(r)o.r=r;if(p)o.p=p;local.push(o);ls.set('elv_local',local);render();
 try{await fetch(FORM,{method:'POST',mode:'no-cors',body:new URLSearchParams({[ENTRY]:JSON.stringify(o)})})}catch(e){}}
const wd=$('#wd'),wdi=$('#wdi');let pending=null;
function ask(then){pending=then;wdi.value=me;$('#wdn').innerHTML=names().map(n=>'<button>'+n.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')+'</button>').join('');
 $$('#wdn button').forEach(b=>b.onclick=()=>{wdi.value=b.textContent});wd.hidden=false;setTimeout(()=>wdi.focus(),50)}
$('#wdc').onclick=()=>{wd.hidden=true;pending=null};
$('#wdo').onclick=()=>{const n=wdi.value.trim();if(!n)return wdi.focus();me=n.charAt(0).toUpperCase()+n.slice(1);ls.set('elv_me',me);wd.hidden=true;meLine();const p=pending;pending=null;p&&p()};
wdi.addEventListener('keydown',e=>{if(e.key==='Enter')$('#wdo').click()});
const cur=k=>{const m=state()[k]||{};return m[me]?m[me].v:0};
$$('#grid .like').forEach(b=>b.onclick=e=>{e.stopPropagation();const k=b.closest('.card').id;const go=()=>send(k,cur(k)===1?0:1);me?go():ask(go)});
const rd=$('#rd'),rdi=$('#rdi');let rk=null;
function why(k){rk=k;rdi.value='';$('#rdt').textContent=document.getElementById(k).querySelector('.nm').textContent;$$('#rdc button').forEach(b=>b.classList.remove('on'));rd.hidden=false}
$$('#rdc button').forEach(b=>b.onclick=()=>{b.classList.toggle('on')});
$('#rdx').onclick=()=>{rd.hidden=true;rk=null};
$('#rdo').onclick=()=>{const chips=$$('#rdc button.on').map(b=>b.textContent),t=rdi.value.trim();const r=[...chips,t].filter(Boolean).join(', ').slice(0,140);rd.hidden=true;send(rk,-1,r||'');rk=null};
$$('#grid .nope').forEach(b=>b.onclick=e=>{e.stopPropagation();const k=b.closest('.card').id;const go=()=>{cur(k)===-1?send(k,0):why(k)};me?go():ask(go)});
function meLine(){let el=$('#meline');if(!el){el=document.createElement('p');el.id='meline';el.className='me';$('#status').appendChild(el)}
 el.innerHTML=me?'Szavazol mint <b>'+me.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';')+'</b> · <a id=chg>nem te vagy?</a>':'Jelöld szívvel, ami tetszik, 👎-vel, ami nem – a többiek is látják.';
 const c=$('#chg');if(c)c.onclick=()=>ask(render)}
let pdirty=false;$$('#pc button').forEach(b=>b.onclick=()=>{b.classList.toggle('on');pdirty=true});$('#pt').oninput=()=>{pdirty=true};
$('#ps').onclick=()=>{const go=()=>{const p=$$('#pc button.on').map(b=>b.textContent),r=$('#pt').value.trim().slice(0,300);if(!p.length&&!r){$('#pok').textContent='Jelölj be valamit vagy írj pár szót.';return}send('_pref',2,r,p);pdirty=false;$('#pok').textContent='Elmentve ✓ – köszi!'};me?go():ask(go)};
meLine();render();load();setInterval(load,60000);addEventListener('visibilitychange',()=>{if(!document.hidden)load()});
}
document.querySelectorAll('.t3').forEach(b=>b.onclick=()=>{const c=document.getElementById(b.dataset.k);if(c){const i=c.querySelector('.info');i&&i.click()}});
