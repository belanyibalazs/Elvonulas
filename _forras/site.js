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
