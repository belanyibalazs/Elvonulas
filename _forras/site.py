# Srácos elvonulás 2027 – WEBOLDAL (GitHub Pages: belanyibalazs/Elvonulas)
# Futtatás: python3 site.py  ->  site/index.html  (+ a PDF-et külön kell bemásolni elvonulas-2027.pdf néven)
# Adatok: data.py (H, KIESETT, DATUM) + fotok.json (képek). Dizájn: letisztult, Apple-ihletésű.
import os, json, shutil
from data import *

def best(x): return min(p for p in (x['pa'], x['pb']) if p) + x['extra']
def pf(x): return round(best(x) / 5)
def mins(a):  # "2 óra 6 perc" -> 126
    import re
    h = re.search(r'(\d+) óra', a); m = re.search(r'(\d+) perc', a)
    return (int(h.group(1)) if h else 0) * 60 + (int(m.group(1)) if m else 0)
def short(a): return a.replace(' óra ', ' ó ').replace(' óra', ' ó').replace(' perc', ' p')

GNEV = {'top': 'Ajánlott', 'jo': 'Jó választás', 'komp': 'Kompromisszummal', 'extra': 'Dézsa nélkül'}
order = [x for g, _ in GROUPS for x in H if x['g'] == g]

def photos(x):
    u = FOTOK.get(x['k']) or []
    loc = [f'img/{x["k"]}{i}.jpg' for i in range(3) if os.path.exists(f'img/{x["k"]}{i}.jpg')]
    return u, loc

def prices(x):
    rows = []
    if x['pa'] and x['pa'] == x['pb']: rows.append(('Mindkét dátum', x['pa']))
    else:
        if x['pb']: rows.append(('Máj. 1–4. (szo–k)', x['pb']))
        if x['pa']: rows.append(('Ápr. 30. – máj. 3. (p–h)', x['pa']))
    return ''.join(f'<div class=row><span>{d}</span><b>{ft(p)} Ft</b></div>' for d, p in rows)

def rat(e):
    if '·' not in e: return '<b>Új</b><span>nincs értékelés</span>'
    a, b = e.split(' · ', 1); return f'<b>{E(a)}</b><span>{E(b)}</span>'

def card(x, n):
    urls, loc = photos(x)
    src = urls or loc
    slides = ''.join(f'<button class=sl data-i={i} aria-label="Kép {i+1} megnyitása"><img loading=lazy src="{E(u)}" alt="" onerror="this.onerror=null;this.src=\'{E(loc[0]) if loc else ""}\'"></button>' for i, u in enumerate(src))
    wl = ''.join(f'<span class=tag>{E(w)}</span>' for w in x['wl']) or '<span class="tag no">Nincs dézsa</span>'
    ex = f'<p class=note>{E(x["et"])} – a fejenkénti ár ezzel együtt értendő.</p>' if x['extra'] else ''
    data = json.dumps(src)
    return f'''<article class=card id="{x["k"]}" data-g="{x["g"]}" data-p="{pf(x)}" data-t="{mins(x["auto"])}" data-n="{n}">
<div class=gal data-photos='{E(data)}'><div class=track>{slides}</div><span class=cnt>{len(src)} kép</span></div>
<div class=body>
<p class=eyebrow>{E(x["tag"])}</p>
<h3>{E(x["n"])}</h3>
<p class=loc>{E(x["pl"])}</p>
<div class=stats>
 <div><b>{ft(pf(x))} Ft</b><span>fejenként</span></div>
 <div><b>{E(short(x["auto"]))}</b><span>autóval</span></div>
 <div>{rat(x["ert"])}</div>
</div>
<div class=tags>{wl}</div>
<details><summary>Részletek</summary>
 <div class=prices><p class=lbl>Egész ház, 3 éj, 5 fő</p>{prices(x)}{ex}</div>
 <dl><dt>Ágyak</dt><dd>{E(x["agy"])}</dd><dt>Környezet</dt><dd>{E(x["kor"])}</dd><dt>Lemondás</dt><dd>{E(x["lem"])}</dd></dl>
 <div class=pc><p class=pro><b>Ami jó</b>{E(x["jo"])}</p><p class=con><b>Amire figyelj</b>{E(x["rossz"])}</p></div>
 <p class=ask><b>Kérdezd meg:</b> {E(x["kerd"])}</p>
</details>
<a class=cta href="{E(x["url"])}" target=_blank rel=noopener>Megnézem: {E(x["site"])} ↗</a>
</div></article>'''

top = [x for x in H if x['g'] == 'top']
def topcard(x, i):
    urls, loc = photos(x); s = (urls or loc)[0]
    return f'''<a class=hero-card href="#{x["k"]}"><img src="{E(s)}" alt="" onerror="this.onerror=null;this.src='{E(loc[0]) if loc else ""}'"><div class=hc-txt>
<span class=rank>{i}</span><p class=eyebrow light>{E(x["tag"])}</p><h3>{E(x["n"])}</h3><p>{ft(pf(x))} Ft/fő · {E(short(x["auto"]))} autóval</p></div></a>'''

def trow(x):
    w = min(100, pf(x) / 600)
    return f'<a class=tr href="#{x["k"]}"><span class=tn>{E(x["n"])}<small>{E(GNEV[x["g"]])}</small></span><span class=bar><i style="width:{w:.0f}%"></i></span><b>{ft(pf(x))}</b><span class=tt>{E(short(x["auto"]))}</span></a>'

CSS = '''
:root{--bg:#fff;--bg2:#f5f5f7;--ink:#1d1d1f;--mute:#6e6e73;--line:#d2d2d7;--acc:#1f6b45;--acc2:#e8f2ec;--warn:#b4532a;--warn2:#fbeee8;
--f:-apple-system,BlinkMacSystemFont,"SF Pro Text","Inter","Segoe UI",Roboto,Helvetica,Arial,sans-serif;--fd:-apple-system,BlinkMacSystemFont,"SF Pro Display","Inter","Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:64px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.47 var(--f);letter-spacing:-.022em;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
nav{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.78);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(0,0,0,.08)}
nav .wrap{display:flex;align-items:center;gap:20px;height:52px}
nav .brand{font-weight:600;font-size:17px;margin-right:auto}
nav a.l{font-size:14px;color:var(--mute)}nav a.pdf{font-size:14px;font-weight:600;color:#fff;background:var(--acc);padding:6px 14px;border-radius:980px}
@media(max-width:560px){nav a.l{display:none}}
header{padding:56px 0 28px;text-align:center}
.kick{font-size:17px;font-weight:600;color:var(--acc);margin:0 0 6px}
h1{font:700 clamp(40px,8vw,72px)/1.04 var(--fd);letter-spacing:-.035em;margin:0}
.lead{font-size:clamp(19px,2.6vw,24px);line-height:1.35;color:var(--mute);max-width:640px;margin:16px auto 0;letter-spacing:-.02em}
.facts{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:26px}
.facts span{background:var(--bg2);border-radius:980px;padding:8px 16px;font-size:15px}
.facts b{font-weight:600}
section{padding:56px 0}section.alt{background:var(--bg2)}
h2{font:700 clamp(30px,5vw,48px)/1.08 var(--fd);letter-spacing:-.03em;margin:0 0 8px}
.sub{color:var(--mute);font-size:19px;margin:0 0 28px}
.eyebrow{font-size:13px;font-weight:600;color:var(--acc);margin:0 0 4px;letter-spacing:-.01em}
.verdict{background:var(--bg2);border-radius:22px;padding:26px 26px 24px;margin-top:34px;text-align:left}
.verdict h3{font:700 24px/1.2 var(--fd);margin:0 0 8px;letter-spacing:-.025em}.verdict p{margin:0;color:#424245}
.heros{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
@media(max-width:820px){.heros{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 8px;scrollbar-width:none}.heros::-webkit-scrollbar{display:none}.hero-card{flex:0 0 82%;scroll-snap-align:center}}
.hero-card{position:relative;border-radius:22px;overflow:hidden;aspect-ratio:4/5;background:#ccc;color:#fff}
.hero-card img{width:100%;height:100%;object-fit:cover;transition:transform .5s}.hero-card:hover img{transform:scale(1.03)}
.hc-txt{position:absolute;inset:auto 0 0 0;padding:22px;background:linear-gradient(transparent,rgba(0,0,0,.72))}
.hc-txt h3{font:700 26px/1.1 var(--fd);margin:0 0 4px;letter-spacing:-.025em}.hc-txt p{margin:0;font-size:15px}.hc-txt .eyebrow{color:#d6f0de}
.rank{position:absolute;top:-38px;left:22px;width:28px;height:28px;border-radius:50%;background:#fff;color:var(--ink);font-weight:700;font-size:15px;display:grid;place-items:center}
.cmp{background:#fff;border-radius:22px;padding:8px 22px}
.tr{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr) 70px 54px;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid #e8e8ed;font-size:16px}
.tr:last-child{border:0}.tr small{display:block;color:var(--mute);font-size:13px}.tr b{text-align:right;font-weight:600}.tt{text-align:right;color:var(--mute);font-size:14px;white-space:nowrap}
.bar{height:6px;background:#e8e8ed;border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;background:var(--acc);border-radius:6px}
.legend{color:var(--mute);font-size:14px;margin:12px 4px 0}
@media(max-width:560px){.tr{grid-template-columns:minmax(0,1fr) 62px 58px;gap:10px}.tr .bar{display:none}}
.ctrl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:22px}
.seg{display:flex;gap:4px;background:#e8e8ed;padding:4px;border-radius:12px;overflow-x:auto;scrollbar-width:none;max-width:100%}.seg::-webkit-scrollbar{display:none}
.seg button{border:0;background:none;font:500 14px var(--f);padding:8px 14px;border-radius:9px;color:var(--ink);white-space:nowrap;cursor:pointer;min-height:36px}
.seg button.on{background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.12);font-weight:600}
select{font:500 15px var(--f);border:1px solid var(--line);border-radius:10px;padding:8px 12px;background:#fff;color:var(--ink);min-height:40px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:22px}
.card{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06);display:flex;flex-direction:column}
.card[hidden]{display:none}
.gal{position:relative}
.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;aspect-ratio:4/3;background:#e8e8ed}.track::-webkit-scrollbar{display:none}
.sl{flex:0 0 100%;scroll-snap-align:start;border:0;padding:0;background:none;cursor:zoom-in}
.sl img{width:100%;height:100%;object-fit:cover}
.cnt{position:absolute;right:12px;bottom:12px;background:rgba(0,0,0,.55);color:#fff;font-size:12px;font-weight:600;padding:4px 10px;border-radius:980px;backdrop-filter:blur(8px);pointer-events:none}
.dots{position:absolute;left:0;right:0;bottom:14px;display:flex;justify-content:center;gap:6px;pointer-events:none}.dots i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.55)}.dots i.on{background:#fff}
.body{padding:20px 22px 22px;display:flex;flex-direction:column;flex:1}
.body h3{font:700 24px/1.15 var(--fd);letter-spacing:-.025em;margin:0}
.loc{color:var(--mute);margin:2px 0 16px;font-size:15px}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;border-top:1px solid #e8e8ed;border-bottom:1px solid #e8e8ed;padding:14px 0}
.stats div{display:flex;flex-direction:column}.stats b{font-size:18px;font-weight:600;letter-spacing:-.02em}.stats span{font-size:12px;color:var(--mute)}
.stats div:first-child b{color:var(--acc)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 6px}.tag{font-size:13px;font-weight:500;background:var(--acc2);color:var(--acc);padding:4px 10px;border-radius:980px}.tag.no{background:var(--warn2);color:var(--warn)}
details{margin-top:6px;border-top:1px solid #e8e8ed}
summary{list-style:none;cursor:pointer;padding:14px 0;font-weight:600;color:var(--acc);display:flex;justify-content:space-between;align-items:center;min-height:44px}
summary::-webkit-details-marker{display:none}summary:after{content:"+";font-size:22px;font-weight:400;transition:transform .2s}details[open] summary:after{transform:rotate(45deg)}
.prices{background:var(--bg2);border-radius:14px;padding:14px 16px;margin-bottom:14px}.lbl{margin:0 0 6px;font-size:13px;color:var(--mute)}
.row{display:flex;justify-content:space-between;gap:10px;padding:3px 0;font-size:15px}.row b{font-weight:600}
.note{font-size:13px;color:#8a5a12;margin:8px 0 0}
dl{margin:0 0 12px;display:grid;grid-template-columns:96px minmax(0,1fr);gap:8px 12px;font-size:15px}dt{color:var(--mute)}dd{margin:0}
.pc{display:grid;gap:8px}.pc p{margin:0;border-radius:14px;padding:12px 14px;font-size:15px}.pc b{display:block;font-size:13px;margin-bottom:2px}
.pro{background:var(--acc2)}.pro b{color:var(--acc)}.con{background:var(--warn2)}.con b{color:var(--warn)}
.ask{font-size:15px;color:#424245;margin:12px 0 4px}
.cta{margin-top:auto;display:block;text-align:center;background:var(--ink);color:#fff;border-radius:980px;padding:13px;font-weight:600;font-size:16px;margin-top:16px}
.cta:hover{background:#000}
.info{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.box{background:#fff;border-radius:22px;padding:24px}.box h3{font:700 21px/1.2 var(--fd);margin:0 0 10px;letter-spacing:-.02em}
.box ul{margin:0;padding-left:18px;color:#424245}.box li{margin:6px 0;font-size:15px}.box li a{color:var(--acc);text-decoration:underline}
footer{padding:28px 0 48px;color:var(--mute);font-size:13px;text-align:center}
/* lightbox */
.lb{position:fixed;inset:0;z-index:50;background:#000;display:none;flex-direction:column}.lb.open{display:flex}
.lb-top{display:flex;justify-content:space-between;align-items:center;color:#fff;padding:12px 16px;padding-top:max(12px,env(safe-area-inset-top));font-size:15px}
.lb-top button,.lb-nav button{background:rgba(255,255,255,.14);border:0;color:#fff;width:44px;height:44px;border-radius:50%;font-size:22px;cursor:pointer}
.lb-track{flex:1;display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.lb-track::-webkit-scrollbar{display:none}
.lb-s{flex:0 0 100%;scroll-snap-align:center;overflow:auto;display:flex;align-items:center;justify-content:center;touch-action:pan-x pan-y pinch-zoom}
.lb-s img{max-width:100%;max-height:100%;object-fit:contain;cursor:zoom-in;transition:max-width .2s}
.lb-s.z{display:block}.lb-s.z img{max-width:none;max-height:none;width:220%;cursor:zoom-out}
.lb-nav{position:absolute;top:50%;left:12px;right:12px;display:flex;justify-content:space-between;pointer-events:none}.lb-nav button{pointer-events:auto}
@media(hover:none){.lb-nav{display:none}}
.lb-hint{color:#aaa;text-align:center;font-size:13px;padding:10px;padding-bottom:max(10px,env(safe-area-inset-bottom))}
'''

segs = [('all', 'Mind'), ('top', 'Ajánlott'), ('jo', 'Jó választás'), ('komp', 'Kompromisszum'), ('extra', 'Dézsa nélkül')]
html_doc = f'''<!DOCTYPE html><html lang=hu><head><meta charset=utf-8>
<title>Srácos elvonulás 2027</title>
<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name=description content="Szállások a srácos elvonuláshoz – erdő, dézsa, 5 fő, 3 éjszaka.">
<link rel=icon href="icon.png"><link rel=apple-touch-icon href="icon.png"><link rel=manifest href="manifest.json">
<meta name=theme-color content="#ffffff"><meta name=apple-mobile-web-app-capable content=yes><meta name=apple-mobile-web-app-title content="Elvonulás">
<meta property=og:title content="Srácos elvonulás 2027"><meta property=og:description content="{len(H)} szállás, árakkal, képekkel, autós idővel."><meta property=og:image content="img/aframe0.jpg">
<style>{CSS}</style></head><body>
<nav><div class=wrap><a class=brand href="#">Elvonulás 2027</a><a class=l href="#ajanlas">Ajánlás</a><a class=l href="#osszes">Összes hely</a><a class=l href="#tudnivalok">Tudnivalók</a><a class=pdf href="elvonulas-2027.pdf">PDF</a></div></nav>
<header class=wrap>
<p class=kick>Ápr. 30. – máj. 4. · 5 fő · 3 éjszaka</p>
<h1>Erdő. Dézsa.<br>Srácok.</h1>
<p class=lead>{sum(1 for x in H if x['g']!='extra')} ház saját dézsával vagy jakuzzival, a fejenkénti 60 ezres kereten belül – és {sum(1 for x in H if x['g']=='extra')} nagyon olcsó, dézsa nélkül.</p>
<div class=facts><span>Keret <b>≤ 60 000 Ft/fő</b></span><span>Autóval <b>46 perc – 2,5 óra</b></span><span>Frissítve <b>{E(DATUM)}</b></span></div>
<div class=verdict><p class=eyebrow>Saját ajánlásom</p><h3>{E(H[0]["n"])} – {ft(pf(H[0]))} Ft/fő</h3>
<p>Tényleg az erdő közepén, saját dézsával és szaunával, 2 óra autóval. Ha a kinti vécé nem fér bele, a <b>Chata Koskónia</b> az olcsóbb, kényelmesebb párja; ha közel akartok maradni, az <b>Évi Vendégház</b> 51 percre van.</p></div>
</header>
<section id=ajanlas><div class=wrap><h2>A három legjobb.</h2><p class=sub>Koppints rá a részletekért.</p>
<div class=heros>{"".join(topcard(x, i+1) for i, x in enumerate(top))}</div></div></section>
<section class=alt><div class=wrap><h2>Egy pillantásra.</h2><p class=sub>Fejenkénti ár, az olcsóbbik dátummal. A csík a 60 ezres kerethez mér.</p>
<div class=cmp>{"".join(trow(x) for x in sorted(H, key=pf))}</div></div></section>
<section id=osszes><div class=wrap><h2>Az összes hely.</h2><p class=sub>Koppints a képre a nagyításhoz, húzd oldalra a többihez.</p>
<div class=ctrl><div class=seg role=tablist>{"".join(f'<button data-f="{k}" class="{"on" if k=="all" else ""}">{t}</button>' for k,t in segs)}</div>
<select id=sort aria-label="Rendezés"><option value=n>Ajánlás szerint</option><option value=p>Legolcsóbb elöl</option><option value=t>Legközelebbi elöl</option></select></div>
<div class=grid id=grid>{"".join(card(x, i) for i, x in enumerate(order))}</div></div></section>
<section class=alt id=tudnivalok><div class=wrap><h2>Jó tudni.</h2><div class=info>
<div class=box><h3>Foglalás előtt</h3><ul>
<li>Az árak és a szabad dátumok a {E(DATUM)}-i állapotot mutatják – foglalás előtt nézzétek meg újra.</li>
<li>Írjátok meg előre: 5 barát, pihenés, nem buli. Több helyen ez feltétel.</li>
<li>Szlovákiába autópálya-matrica kell. Hosszú hétvégén számoljatok +20–40 perccel.</li>
<li>Az autós idő a Kodály köröndtől, forgalom nélkül értendő (Google Térkép).</li></ul></div>
<div class=box><h3>Megnéztük, de kiesett</h3><ul>{"".join(f'<li><a href="{E(u)}" target=_blank rel=noopener>{E(n)}</a> – {E(w)}</li>' for n, w, u in KIESETT)}</ul></div>
</div></div></section>
<footer class=wrap>Frissítve: {E(DATUM)} · Kedden és pénteken automatikusan frissül · <a href="elvonulas-2027.pdf" style="text-decoration:underline">PDF letöltése</a></footer>
<div class=lb id=lb role=dialog aria-modal=true aria-label="Képnézegető"><div class=lb-top><span id=lbt></span><button id=lbx aria-label="Bezárás">✕</button></div>
<div class=lb-track id=lbtr></div><div class=lb-nav><button id=lbp aria-label="Előző">‹</button><button id=lbn aria-label="Következő">›</button></div>
<div class=lb-hint>Húzd oldalra · koppints a nagyításhoz</div></div>
<script>
{{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
// dots + counter on card galleries
$$('.gal').forEach(g=>{{const tr=g.querySelector('.track'),n=tr.children.length,c=g.querySelector('.cnt');
 const d=document.createElement('div');d.className='dots';d.innerHTML='<i></i>'.repeat(Math.min(n,8));g.appendChild(d);d.children[0]?.classList.add('on');
 tr.addEventListener('scroll',()=>{{const i=Math.round(tr.scrollLeft/tr.clientWidth);[...d.children].forEach((x,j)=>x.classList.toggle('on',j===i));c.textContent=(i+1)+' / '+n}},{{passive:true}});
 c.textContent='1 / '+n;}});
// lightbox
const lb=$('#lb'),lbtr=$('#lbtr'),lbt=$('#lbt');let cur=[],name='';
function upd(){{const i=Math.round(lbtr.scrollLeft/lbtr.clientWidth);lbt.textContent=name+' · '+(i+1)+' / '+cur.length}}
function open(card,i){{const g=card.querySelector('.gal');cur=JSON.parse(g.dataset.photos);name=card.querySelector('h3').textContent;
 lbtr.innerHTML=cur.map(u=>'<div class=lb-s><img src="'+u.replace(/im_w=1200/,'im_w=1440').replace(/"/g,'&quot;')+'" alt=""></div>').join('');
 lb.classList.add('open');document.body.style.overflow='hidden';requestAnimationFrame(()=>{{lbtr.scrollLeft=i*lbtr.clientWidth;upd()}});history.pushState({{lb:1}},'')}}
function close(){{if(!lb.classList.contains('open'))return;lb.classList.remove('open');document.body.style.overflow='';lbtr.innerHTML=''}}
function go(d){{lbtr.scrollBy({{left:d*lbtr.clientWidth,behavior:'smooth'}})}}
$$('.sl').forEach(b=>b.addEventListener('click',()=>open(b.closest('.card'),+b.dataset.i)));
lbtr.addEventListener('scroll',upd,{{passive:true}});
lbtr.addEventListener('click',e=>{{const s=e.target.closest('.lb-s');if(!s||e.target.tagName!=='IMG')return;
 if(s.classList.contains('z')){{s.classList.remove('z')}}else{{const r=e.target.getBoundingClientRect(),fx=(e.clientX-r.left)/r.width,fy=(e.clientY-r.top)/r.height;s.classList.add('z');
 requestAnimationFrame(()=>{{s.scrollLeft=fx*s.scrollWidth-s.clientWidth/2;s.scrollTop=fy*s.scrollHeight-s.clientHeight/2}})}}}});
$('#lbx').onclick=()=>history.back();$('#lbp').onclick=()=>go(-1);$('#lbn').onclick=()=>go(1);
addEventListener('popstate',close);
addEventListener('keydown',e=>{{if(!lb.classList.contains('open'))return;if(e.key==='Escape')history.back();if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)}});
// filter + sort
let f='all';const grid=$('#grid');
function apply(){{const k=$('#sort').value;const cs=$$('.card');cs.sort((a,b)=>(+a.dataset[k])-(+b.dataset[k])).forEach(c=>grid.appendChild(c));
 cs.forEach(c=>c.hidden=!(f==='all'||c.dataset.g===f))}}
$$('.seg button').forEach(b=>b.onclick=()=>{{$$('.seg button').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;apply()}});
$('#sort').onchange=apply;
}}
</script></body></html>'''
os.makedirs('site', exist_ok=True)
open('site/index.html', 'w').write(html_doc)
print('ok', len(order))
