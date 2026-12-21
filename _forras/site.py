import re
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

def gallery(x, cls):
    urls, loc = photos(x); src = urls or loc
    fb = E(loc[0]) if loc else ''
    sl = ''.join(f'<button class=sl data-i={i} aria-label="Kép {i+1}"><img {"loading=lazy " if i else ""}src="{E(u)}" alt="" onerror="this.onerror=null;this.src=\'{fb}\'"></button>' for i, u in enumerate(src))
    return f'<div class="gal {cls}" data-photos=\'{E(json.dumps(src))}\'><div class=track>{sl}</div><span class=cnt>1 / {len(src)}</span></div>'

from urllib.parse import quote
PIN = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 6.1 12.3 6.4 12.6a.8.8 0 0 0 1.2 0C12.9 21.3 19 14.2 19 9a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></svg>'
def maplink(x, cls='map'):
    q, exact = MAPS.get(x['k'], (x['pl'], False))
    u = 'https://www.google.com/maps/search/?api=1&query=' + quote(q)
    t = 'Térkép' if exact else 'Térkép (környék)'
    return f'<a class={cls} href="{u}" target=_blank rel=noopener aria-label="{t}: {E(x["n"])}">{PIN}<span>{t}</span></a>'

BADGE = {'top': 'Ajánlott', 'extra': 'Dézsa nélkül'}

def sheet(x):
    ex = f'<p class=note>{E(x["et"])}. A fejenkénti ár ezzel együtt értendő.</p>' if x['extra'] else ''
    rows = [('Ágyak', x['agy']), ('Környezet', x['kor']), ('Értékelés', x['ert']), ('Lemondás', x['lem']),
            ('Autóval', x['auto'] + (f' · {x["km"]}' if x['km'] else '') + ', Solymártól')]
    dl = ''.join(f'<dt>{a}</dt><dd>{E(v)}</dd>' for a, v in rows)
    w0 = E((x['wl'] or ['–'])[0])
    return f'''{gallery(x, "big")}
<div class=sh-body>
<div class=sh-head><p class=kick>{E(x["tag"])}</p>
<h2>{E(x["n"])}</h2>
<p class=sh-loc>{E(x["pl"])}</p><p class=sh-map>{maplink(x, "map big")}</p>
<div class=big3><div><i>💸</i><b>{ft(pf(x))} Ft</b><span>fejenként</span></div><div><i>🚗</i><b>{E(short(x["auto"]))}</b><span>autóval</span></div><div><i>🔥</i><b>{w0}</b><span>wellness</span></div></div></div>
<div class=box><h4>💰 Ár az egész házra · 3 éj · 5 fő</h4>{prices(x)}{ex}</div>
<div class=box><h4>📋 Röviden</h4><dl>{dl}</dl></div>
<div class="box good"><h4>👍 Ami jó</h4><p>{E(x["jo"])}</p></div>
<div class="box bad"><h4>⚠️ Amire figyelj</h4><p>{E(x["rossz"])}</p></div>
<div class="box ask"><h4>💬 Kérdezd meg a házigazdát</h4><p>{E(x["kerd"])}</p></div>
</div>
<div class=sh-cta><a class=cta href="{E(x["url"])}" target=_blank rel=noopener>Megnézem: {E(x["site"])} ↗</a></div>'''

HEART = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path class=hp d="M12 20.5s-7.5-4.6-9.3-9.2C1.4 8 3.6 4.5 7.1 4.5c2 0 3.6 1.1 4.9 2.8 1.3-1.7 2.9-2.8 4.9-2.8 3.5 0 5.7 3.5 4.4 6.8C19.5 15.9 12 20.5 12 20.5Z"/></svg>'
THUMB = '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path class=tp d="M10 15H5.5A2.5 2.5 0 0 1 3 12.2l1.2-6A2.5 2.5 0 0 1 6.7 4H14v10l-3.2 5.3a1.5 1.5 0 0 1-2.7-1.2L10 15Zm4-11h3a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2h-3"/></svg>'
def top3_html():
    out = []
    for i, (k, why, risk) in enumerate(TOP3, 1):
        x = next(h for h in H if h['k'] == k)
        img = (FOTOK.get(k) or [f'img/{k}0.jpg'])[0]
        out.append(f'''<button class=t3 data-k="{k}"><span class=t3n>{i}</span>
<span class=t3i><img src="{E(img)}" alt="" onerror="this.onerror=null;this.src='img/{k}0.jpg'"></span>
<span class=t3b><span class=t3h><b>{E(x["n"])}</b><em>{ft(pf(x))} Ft/fő</em></span>
<span class=t3m>🚗 {E(x["auto"])} · {E(", ".join(x["wl"]))}</span>
<span class=t3w><i>Miért:</i> {E(why)}</span><span class=t3r><i>Figyelj:</i> {E(risk)}</span></span></button>''')
    return '<section class=top3><h2>A top 3</h2><p class=t3s>Az én sorrendem: első szempont a nagy, 5 főnek is kényelmes jakuzzi, utána a hely, az ár és a távolság.</p>' + ''.join(out) + '</section>'

def card(x, n):
    b = BADGE.get(x['g'])
    badge = f'<span class="badge {x["g"]}">{b}</span>' if b else ''
    wl = ', '.join(x['wl']) or 'nincs dézsa'
    q, exact = MAPS.get(x['k'], (x['pl'], False))
    mu = 'https://www.google.com/maps/search/?api=1&query=' + quote(q)
    return f'''<article class=card id="{x["k"]}" data-g="{x["g"]}" data-p="{pf(x)}" data-t="{mins(x["auto"])}" data-j="{1 if any(re.search(r"dézsa|jakuzzi|pezsgő|masszázskád", w, re.I) for w in x["wl"]) else 0}" data-e="{1 if x["k"] in ERDO else 0}" data-z="{1 if any(re.search(r"szauna", w, re.I) for w in x["wl"]) else 0}" data-n="{n}" data-v="0">
<div class=ph>{gallery(x, "")}{badge}
<button class=like aria-pressed=false aria-label="Tetszik">{HEART}</button>
<button class=nope aria-pressed=false aria-label="Nem tetszik">{THUMB}</button>
<a class=pin href="{mu}" target=_blank rel=noopener aria-label="Térkép{"" if exact else " (környék)"}">{PIN}</a></div>
<button class=info>
<span class=l1><span class=nm>{E(x["n"])}</span><span class=pr>{ft(pf(x))} Ft</span></span>
<span class=l2><span>{E(x["pl"])}</span><span class=pf>/fő</span></span>
<span class=meta><span class=car>🚗 {E(x["auto"])}</span>{"".join(f"<span class=tg>{E(w)}</span>" for w in x["wl"]) or "<span class='tg no'>nincs dézsa</span>"}</span>
<span class=pros><span class=p>{E(x["jo"])}</span><span class=m>{E(x["rossz"])}</span></span>
<span class=who></span>
<span class=go>Részletek és foglalás<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
</button>
<template>{sheet(x)}</template>
</article>'''

CSS = open('site.css').read()
JS = open('site.js').read()

chips = [('all', 'Mind'), ('top', 'Ajánlott'), ('jo', 'Jó'), ('komp', 'Kompromisszum'), ('extra', 'Dézsa nélkül')]
sorts = [('n', 'Ajánlás'), ('v', 'Legtöbb szív'), ('p', 'Legolcsóbb'), ('t', 'Legközelebb')]
chip_html = ''.join(f'<button data-f="{k}"{" class=on" if k == "all" else ""}>{t}</button>' for k, t in chips) + '<span class=sep></span>' + \
            ''.join(f'<button data-s="{k}"{" class=on" if k == "n" else ""}>{t}</button>' for k, t in sorts)
kies = ''.join(f'<li><a href="{E(u)}" target=_blank rel=noopener>{E(n)}</a> – {E(w)}</li>' for n, w, u in KIESETT)
HERO = (FOTOK.get('aframe') or ['img/aframe0.jpg'])[0].replace('im_w=1200','im_w=1600')
ndez = sum(1 for x in H if x['g'] != 'extra')
html_doc = f'''<!DOCTYPE html><html lang=hu><head><meta charset=utf-8>
<title>Srácos elvonulás 2027</title>
<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name=description content="Szállások a srácos elvonuláshoz – erdő, dézsa, 5 fő, 3 éjszaka.">
<link rel=icon href="icon.png"><link rel=apple-touch-icon href="icon.png"><link rel=manifest href="manifest.json">
<meta name=theme-color content="#ffffff"><meta name=apple-mobile-web-app-capable content=yes><meta name=apple-mobile-web-app-title content="Elvonulás">
<meta property=og:title content="Srácos elvonulás 2027"><meta property=og:description content="{len(H)} szállás képekkel, árakkal, autós idővel.">
<style>{CSS}</style></head><body>
<header class=hero>
<div class=hero-txt><h1>Elvonulás 2027</h1><p class=hero-sub>Ápr. 30. – máj. 4. · {len(H)} ház · koppints egyre a részletekért</p></div>
</header>
<main class=wrap>
<section class="facts flt">
<button class="fact tg" data-x=j aria-pressed=false><span class=fi>🛁</span><b>Jakuzzi / dézsa</b><small>mindegy</small></button>
<button class="fact tg" data-x=e aria-pressed=false><span class=fi>🌲</span><b>Erdős környék</b><small>mindegy</small></button>
<button class="fact tg" data-x=z aria-pressed=false><span class=fi>🔥</span><b>Szauna</b><small>mindegy</small></button>
<label class="fact rng"><span class=rh><span class=fi>💸</span><b id=pv></b></span><small>fejenként, legfeljebb</small><input type=range id=pr min=20000 max=60000 step=1000 value=60000></label>
<label class="fact rng"><span class=rh><span class=fi>🚗</span><b id=tv></b></span><small>autóval, legfeljebb</small><input type=range id=tr min=30 max=180 step=10 value=180></label>
</section>
<div class=fcount><span id=fc></span><button id=frs hidden>Szűrők törlése</button></div>
<section class=prefs id=prefs><h2>Kinek mi a fontos?</h2><p class=t3s>Jelöld be, mi számít neked, és írd le pár szóban. A következő keresésnél ezt is figyelembe veszem.</p>
<div class=pc id=pc><button>Nagy jakuzzi</button><button>Dézsa is jó</button><button>Erdő közepe</button><button>Szauna</button><button>Közel legyen</button><button>Olcsó legyen</button><button>Nagy közös tér</button><button>Saját ágy</button><button>Grill / bogrács</button><button>Medence</button><button>Hangoskodhassunk</button><button>Szép kilátás</button></div>
<textarea id=pt maxlength=300 rows=2 placeholder="Pl. nekem a jakuzzi a lényeg, és ne legyen 2 óránál messzebb"></textarea>
<div class=pbar><button id=ps class=pri>Mentés</button><span id=pok></span></div>
<div id=pl class=pl></div></section>
{top3_html()}
<div class=status id=status><span>Frissítve: {E(DATUM)}</span></div>
<div class=chips>{chip_html}</div>
<p class=empty id=empty hidden>Egy ház sem felel meg ezeknek a szűrőknek – lazíts valamelyiken.</p><div class=grid id=grid>{"".join(card(x, i) for i, x in enumerate(order))}</div>
</main>
<footer><div class=wrap>
<details><summary>Jó tudni</summary><ul>
<li>Az árak az egész házra szólnak, 3 éjre, 5 főre, a kötelező díjakkal. Fejenként az olcsóbbik dátum számít.</li>
<li>Az árak és szabad dátumok a {E(DATUM)}-i állapotot mutatják – foglalás előtt nézzétek meg újra.</li>
<li>Írjátok meg előre: 5 barát, pihenés, nem buli. Több helyen ez feltétel.</li>
<li>Szlovákiába autópálya-matrica kell. Hosszú hétvégén +20–40 perc.</li>
<li>Autós idő: Solymártól (Bálint, Benji; félúton Kodály körönd és Piliscsév között), forgalom nélkül (Google Térkép).</li></ul></details>
<details><summary>Megnéztük, de kiesett</summary><ul>{kies}</ul></details>
<p class=end>Kedden és pénteken automatikusan frissül.</p></div></footer>
<div class=who-dlg id=wd hidden><div class=wd-in><h3>Ki vagy?</h3><p>A neved mellé kerülnek a szíveid, így a többiek látják, kinek mi tetszik.</p>
<div class=wd-names id=wdn></div><input id=wdi placeholder="Írd be a neved" maxlength=20 autocomplete=given-name><div class=wd-b><button id=wdc>Mégse</button><button id=wdo class=pri>Mentés</button></div></div></div>
<div class=who-dlg id=rd hidden><div class=wd-in><h3>Miért nem tetszik?</h3><p id=rdt></p>
<div class=wd-names id=rdc><button>Drága</button><button>Messze van</button><button>Nincs erdő</button><button>Nincs jakuzzi</button><button>Kevés hely / ágy</button><button>Szomszédok</button><button>Nem tetszik a ház</button></div>
<input id=rdi placeholder="Vagy írd le pár szóban…" maxlength=100><div class=wd-b><button id=rdx>Mégse</button><button id=rdo class=pri>Küldés</button></div></div></div>
<div class=sheet id=sheet role=dialog aria-modal=true><button class=sh-x id=shx aria-label="Bezárás">✕</button><div class=sh-in id=shin></div></div>
<div class=lb id=lb role=dialog aria-modal=true><div class=lb-top><span id=lbt></span><button id=lbx aria-label="Bezárás">✕</button></div>
<div class=lb-track id=lbtr></div><div class=lb-nav><button id=lbp aria-label="Előző">‹</button><button id=lbn aria-label="Következő">›</button></div></div>
<script>{JS}</script></body></html>'''
os.makedirs('site', exist_ok=True)
open('site/index.html', 'w').write(html_doc)
print('ok', len(order))
