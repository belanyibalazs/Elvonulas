# Srácos elvonulás 2027 – PDF-generáló (2. dizájn, 2026-12-18)
# Futtatás: python3 pdf.py  ->  o.html ; majd headless Chrome --print-to-pdf
# Az adatokat a lenti H (házak) listában kell frissíteni. Képek: img/<kulcs>0..2.jpg (0 = nagy kép).
import html, base64, os, datetime, sys
WEB = 'web' in sys.argv   # python3 pdf.py web -> web/index.html (artifact), képek külön fájlként
from data import *
def best(x):   # olcsóbbik elérhető dátum + kötelező felár
    v = [p for p in (x['pa'], x['pb']) if p]; return min(v) + x['extra']
def pf(x): return round(best(x) / 5)
def img(k, n):
    p = f'img/{k}{n}.jpg'
    if WEB: return p if os.path.exists(p) else ''
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() if os.path.exists(p) else ''
LIMIT = 60000
def bar(x):
    w = min(100, pf(x) / LIMIT * 100); c = '#3f7d5a' if pf(x) <= 45000 else ('#c08a2b' if pf(x) <= 55000 else '#b5533c')
    return f'<div class=bar><i style="width:{w:.0f}%;background:{c}"></i></div>'
def chips(wl): return ''.join(f'<span class=chip>{E(w)}</span>' for w in wl) or '<span class="chip no">nincs dézsa</span>'

def price_lines(x):
    s = []
    if x['pb']: s.append(('máj. 1–4. (szo–k)', x['pb']))
    if x['pa']: s.append(('ápr. 30. – máj. 3. (p–h)', x['pa']))
    if x['pa'] and x['pa'] == x['pb']: s = [('mindkét dátumra', x['pa'])]
    return ''.join(f'<div class=pl2><span>{d}</span><b>{ft(p)} Ft</b></div>' for d, p in s)

def card(x, idx):
    k = x['k']; ims = [img(k, i) for i in range(3)]; ims = [i for i in ims if i]
    thumbs = ''.join(f'<div style="background-image:url({i})"></div>' for i in ims[1:3])
    gal = f'<div class=gal><div class=hero style="background-image:url({ims[0]})"></div>' + (f'<div class=th>{thumbs}</div>' if thumbs else '') + '</div>'
    ex = f'<div class=exn>{E(x["et"])} – benne van a fejenkénti árban</div>' if x['extra'] else ''
    rows = [('Ágyak', x['agy']), ('Környezet', x['kor']), ('Értékelés', x['ert']), ('Lemondás', x['lem'])]
    tbl = ''.join(f'<div class=fr><span>{a}</span><b>{E(b)}</b></div>' for a, b in rows)
    km = f' · {x["km"]}' if x['km'] else ''
    return f'''<section class=card id="{k}">
<div class=hdr><div class=num>{idx}</div><div><div class=tag>{E(x["tag"])}</div><h2>{E(x["n"])}</h2><div class=loc>{E(x["pl"])}</div></div></div>
{gal}
<div class=kpi>
 <div class="k main"><span>fejenként</span><b>{ft(pf(x))} Ft</b></div>
 <div class=k><span>autóval</span><b>{E(x["auto"])}</b><em>Solymártól{km}</em></div>
 <div class=k><span>wellness</span><div>{chips(x["wl"])}</div></div>
</div>
<div class=two>
 <div class=prices><div class=ph>Egész ház, 3 éj, 5 fő</div>{price_lines(x)}{ex}</div>
 <div class=facts>{tbl}</div>
</div>
<div class=pc><div class=pro><b>Ami jó</b>{E(x["jo"])}</div><div class=con><b>Amire figyelj</b>{E(x["rossz"])}</div></div>
<div class=ask><b>Kérdezd meg a házigazdát:</b> {E(x["kerd"])}</div>
<a class=btn href="{E(x["url"])}">Megnyitás: {E(x["site"])} &nbsp;›</a>
</section>'''

def trow(x, i):
    return f'''<tr><td class=ix>{i}</td><td><a href="#{x["k"]}">{E(x["n"])}</a><div class=s>{E(x["pl"])}</div></td>
<td class=r><b>{ft(pf(x))}</b>{bar(x)}</td><td class=r>{E(x["auto"]).replace(" óra ", " ó ").replace(" perc", " p")}</td><td class=w>{", ".join(E(w) for w in x["wl"]) or "–"}</td></tr>'''

order = [x for g, _ in GROUPS for x in H if x['g'] == g]
idx = {x['k']: i + 1 for i, x in enumerate(order)}
tbl = ''
for g, t in GROUPS:
    tbl += f'<tr class=gh><td colspan=5>{t}</td></tr>' + ''.join(trow(x, idx[x['k']]) for x in H if x['g'] == g)

top = [x for x in H if x['g'] == 'top']
def topcard(x):
    return f'''<a class=tc href="#{x["k"]}"><div class=ti style="background-image:url({img(x["k"],0)})"></div><div class=tt>
<div class=tag>{E(x["tag"])}</div><div class=tn>{E(x["n"])}</div><div class=tl>{E(x["pl"])}</div>
<div class=tk><b>{ft(pf(x))} Ft/fő</b><span>{E(x["auto"])} autóval</span></div></div></a>'''

css = '''@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:9.6pt/1.42 Inter,sans-serif;color:#1e2a23;background:#fff}
a{color:inherit;text-decoration:none}
.page,section{width:148mm;height:210mm;padding:10mm 10mm 9mm;position:relative;break-after:page;overflow:hidden}
.foot{position:absolute;bottom:5mm;left:10mm;right:10mm;font-size:7pt;color:#8a958e;display:flex;justify-content:space-between}
h1,h2,.tn,.sh{font-family:Lora,serif;letter-spacing:-.01em}
.cover{background:#1f3d2e;color:#f4efe4;padding:0}
.cimg{height:92mm;background-size:cover;background-position:center 60%;position:relative}
.cimg:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,61,46,0) 45%,#1f3d2e 100%)}
.ctx{padding:0 11mm;margin-top:-16mm;position:relative}
.ctx h1{font-size:30pt;line-height:1.02;margin:0;font-weight:700}
.ctx .sub{font-size:10.5pt;margin-top:3mm;color:#cfe0d3}
.facts3{display:flex;gap:2.5mm;margin-top:6mm}
.facts3 div{flex:1;border:.3mm solid rgba(244,239,228,.25);border-radius:2.5mm;padding:2.5mm 3mm}
.facts3 span{display:block;font-size:7.3pt;text-transform:uppercase;letter-spacing:.08em;color:#a9c2b0}
.facts3 b{font-size:11pt}
.verdict{margin-top:6mm;background:#f4efe4;color:#1e2a23;border-radius:3mm;padding:4mm 4.5mm}
.verdict .vh{font-size:7.5pt;text-transform:uppercase;letter-spacing:.1em;color:#3f7d5a;font-weight:700}
.verdict .vt{font-family:Lora,serif;font-size:14pt;font-weight:700;margin:1mm 0}
.cover .foot{color:#8fae99}
.sh{font-size:17pt;margin:0 0 1mm;font-weight:700}.lead{color:#5b6a61;margin:0 0 4mm}
.tc{display:flex;gap:3.5mm;background:#f6f3ec;border-radius:3mm;overflow:hidden;margin-bottom:3.5mm;height:38mm}
.ti{width:46mm;background-size:cover;background-position:center;flex:none}
.tt{padding:3mm 3mm 3mm 0;display:flex;flex-direction:column}
.tag{font-size:7.4pt;font-weight:700;color:#3f7d5a;text-transform:uppercase;letter-spacing:.06em}
.tn{font-size:13.5pt;font-weight:700;margin-top:.8mm;line-height:1.15}.tl{color:#5b6a61;font-size:8.6pt}
.tk{margin-top:auto;display:flex;flex-direction:column}.tk b{font-size:13pt;color:#1f3d2e}.tk span{font-size:8.6pt;color:#5b6a61}
table{width:100%;border-collapse:collapse}
td{padding:1.5mm 1mm;border-bottom:.25mm solid #e6e2d8;vertical-align:middle;font-size:8.6pt}
.gh td{border:0;padding:3.5mm 0 1mm;font-family:Lora,serif;font-weight:700;font-size:10.5pt;color:#1f3d2e}
.ix{width:5mm;color:#9aa59e;font-size:7.6pt}.s{font-size:7.2pt;color:#7b877f}.r{text-align:right;white-space:nowrap}.w{font-size:7.4pt;color:#5b6a61;width:24mm}
.r b{font-size:9.2pt}.bar{height:1.2mm;background:#ece8de;border-radius:1mm;margin-top:.6mm;width:20mm;margin-left:auto}.bar i{display:block;height:100%;border-radius:1mm}
.th1 td{font-size:7pt;color:#7b877f;text-transform:uppercase;letter-spacing:.06em;border-bottom:.35mm solid #1f3d2e}
.legend{font-size:7.4pt;color:#6b776f;margin-top:3mm}.legend i{display:inline-block;width:3mm;height:1.6mm;border-radius:1mm;margin:0 1mm 0 3mm;vertical-align:middle}
.hdr{display:flex;gap:3.5mm;align-items:flex-start}
.num{flex:none;width:9mm;height:9mm;border-radius:50%;background:#1f3d2e;color:#f4efe4;font:700 11pt Lora,serif;display:flex;align-items:center;justify-content:center;margin-top:1mm}
h2{font-size:18pt;line-height:1.08;margin:.5mm 0 .5mm;font-weight:700}.loc{color:#5b6a61;font-size:8.8pt}
.gal{display:flex;gap:1.5mm;height:62mm;margin:3.5mm 0 3mm}
.hero{flex:1;background-size:cover;background-position:center;border-radius:3mm}
.th{width:36mm;display:flex;flex-direction:column;gap:1.5mm}.th div{flex:1;background-size:cover;background-position:center;border-radius:2.5mm}
.kpi{display:flex;gap:2mm}.k{flex:1;background:#f6f3ec;border-radius:2.5mm;padding:2mm 2.8mm}
.k>span{display:block;font-size:6.8pt;text-transform:uppercase;letter-spacing:.08em;color:#7b877f}.k b{font-size:11pt}.k em{display:block;font-style:normal;font-size:7pt;color:#7b877f}
.k.main{background:#1f3d2e;color:#f4efe4}.k.main span{color:#a9c2b0}.k.main b{font-size:15pt;font-family:Lora,serif}
.chip{display:inline-block;background:#dfeadf;color:#24563b;border-radius:5mm;padding:.3mm 1.8mm;font-size:7.3pt;font-weight:600;margin:.6mm .8mm 0 0}.chip.no{background:#f3dfd6;color:#8f3c26}
.two{display:flex;gap:3mm;margin-top:3mm}
.prices{width:46mm;flex:none;border:.3mm solid #e6e2d8;border-radius:2.5mm;padding:2mm 2.8mm}
.ph{font-size:6.8pt;text-transform:uppercase;letter-spacing:.08em;color:#7b877f;margin-bottom:1mm}
.pl2{display:flex;flex-direction:column;margin-bottom:1mm}.pl2 span{font-size:7.3pt;color:#5b6a61}.pl2 b{font-size:10.5pt}
.exn{font-size:7.2pt;color:#8a5a12;background:#fbf0d9;border-radius:1.5mm;padding:1mm 1.5mm;margin-top:1mm}
.facts{flex:1}.fr{display:flex;gap:2mm;padding:1mm 0;border-bottom:.25mm solid #eee9df;font-size:8.4pt}.fr span{width:17mm;flex:none;color:#7b877f}.fr b{font-weight:500}
.pc{display:flex;gap:2.5mm;margin-top:3mm}.pc div{flex:1;border-radius:2.5mm;padding:2.2mm 3mm;font-size:8.4pt}
.pc b{display:block;font-size:7pt;text-transform:uppercase;letter-spacing:.08em;margin-bottom:.6mm}
.pro{background:#e6f0e6}.pro b{color:#2f6b45}.con{background:#f8e7df}.con b{color:#a0442b}
.ask{margin-top:2.5mm;font-size:8.4pt;color:#33466e}.ask b{color:#2b4c8c}
.btn{position:absolute;left:10mm;right:10mm;bottom:12mm;background:#1f3d2e;color:#f4efe4;text-align:center;font-weight:600;font-size:10pt;padding:3mm;border-radius:3mm}
ul{padding-left:4.5mm;margin:1mm 0 4mm}li{margin:1.2mm 0;font-size:8.8pt}li a{color:#1f5f8f;text-decoration:underline}
.note{background:#f6f3ec;border-radius:3mm;padding:3.5mm 4mm;font-size:8.8pt}'''

def foot(n): return f'<div class=foot><span>Srácos elvonulás 2027 · árak: {DATUM}</span><span>{n}</span></div>'

cover_img = img('aframe', 0)
pages = []
pages.append(f'''<div class="page cover"><div class=cimg style="background-image:url({cover_img})"></div><div class=ctx>
<h1>Srácos<br>elvonulás 2027</h1><div class=sub>Erdei vagy hangulatos ház, saját dézsával vagy jakuzzival</div>
<div class=facts3><div><span>Kik</span><b>5 fő</b></div><div><span>Mikor</span><b>ápr. 30. – máj. 4.</b></div><div><span>Keret</span><b>≤ 60 000 Ft/fő</b></div></div>
<div class=verdict><div class=vh>Saját ajánlásom</div><div class=vt>Harmónia Vendégház, Litka – {ft(pf(H[0]))} Ft/fő</div>
Itt a legjobb a jakuzzi: fedett, 6 fős, a vendégek szerint 6-an is elfértek benne, mellé privát szauna és nagy kert. Ha közelebb mennétek, a <b>Vadregény</b> (Vámosmikola) 1 órára van, szintén 6 fős jakuzzival; a legjobban értékelt pedig a <b>Chalúpka na konci</b>.</div>
</div>{foot('1')}</div>''')
pages.append(f'''<div class=page><div class=sh>A három legjobb</div><p class=lead>Koppints egy házra a részletekért.</p>
{''.join(topcard(x) for x in top)}
<div class=note>Az árak az egész házra, 3 éjre, 5 főre szólnak, a kötelező díjakkal. Fejenként mindig az olcsóbbik dátum ára számít, a kötelező dézsa-felárral együtt. Az autós idő Solymártól értendő (ott lakik Bálint és Benji, Kodály körönd és Piliscsév között), forgalom nélkül (Google Térkép).</div>
{foot('2')}</div>''')
def tpage(gs, title, lead):
    t = ''
    for g, tt in GROUPS:
        if g in gs: t += f'<tr class=gh><td colspan=5>{tt}</td></tr>' + ''.join(trow(x, idx[x['k']]) for x in H if x['g'] == g)
    return f'''<div class=page><div class=sh>{title}</div><p class=lead>{lead}</p>
<table><tr class=th1><td></td><td>Szállás</td><td class=r>Ft/fő</td><td class=r>Autóval</td><td>Wellness</td></tr>{t}</table>
<div class=legend>Fejenként:<i style="background:#3f7d5a"></i>45 ezer alatt<i style="background:#c08a2b"></i>45–55 ezer<i style="background:#b5533c"></i>55–60 ezer</div>
{foot(str(len(pages)+1))}</div>'''
pages.append(tpage(('top','jo'), 'Minden ház egy helyen', f'{len(H)} hely. A csík a 60 000 Ft/fős kerethez mér. Koppints a névre.'))
pages.append(tpage(('komp','extra'), 'Minden ház egy helyen (folyt.)', 'Ezeknél van egy-egy komoly kompromisszum.'))
cards = ''.join(card(x, idx[x['k']]).replace('</section>', foot(str(len(pages) + 1 + i)) + '</section>') for i, x in enumerate(order))
last = f'''<div class=page><div class=sh>Jó tudni</div>
<ul><li>Az árak és a szabad dátumok a {DATUM}-i állapotot mutatják; foglalás előtt nézzétek meg újra.</li>
<li>Hosszú hétvége előtti péntek délután számoljatok rá kb. 20–40 percet az autós időkre (becslés).</li>
<li>Szlovákiába autópálya-matrica kell.</li>
<li>Írjátok meg előre, hogy 5 fős baráti társaság vagytok, pihenni jöttök, nem buliztok – több helyen ez a feltétel.</li>
<li>A keresés kedden és pénteken este automatikusan fut, és ezt a PDF-et frissíti.</li></ul>
<div class=sh style="font-size:13pt">Megnéztük, de kiesett</div>
<ul>{''.join(f'<li><a href="{E(u)}">{E(n)}</a> – {E(w)}</li>' for n, w, u in KIESETT)}</ul>
{foot(str(len(pages) + 1 + len(order)))}</div>'''
if WEB:
    webcss = css + """
:root{color-scheme:light}html{background:#ddd8cc}
body{background:#ddd8cc;padding:14px 0 30px}
.page,section{margin:0 auto 14px;box-shadow:0 2px 14px rgba(0,0,0,.18);border-radius:6px;background:#fff}
.cover{background:#1f3d2e}
.wbar{width:148mm;margin:0 auto 12px;display:flex;justify-content:space-between;align-items:center;font-size:9pt;color:#4a564e}
.wbar a{background:#1f3d2e;color:#f4efe4;padding:2.4mm 4mm;border-radius:2.5mm;font-weight:600}"""
    meta = ('<meta name=viewport content="width=600"><link rel=icon href="icon.png"><link rel=apple-touch-icon href="icon.png">'
            '<link rel=manifest href="manifest.json"><meta name=theme-color content="#1f3d2e"><meta name=apple-mobile-web-app-capable content=yes><meta name=apple-mobile-web-app-title content="Elvonulás">'
            '<meta name="claude:search" content="Szálláslista egy baráti társaság 3 éjszakás tavaszi kiruccanásához: erdei és hangulatos házak saját dézsával vagy jakuzzival. '
            'Lapozható, nyomtatvány-szerű oldalak: borító, a három legjobb, összesítő táblázat ár-csíkkal, majd házanként egy oldal nagy képpel, árral, autós idővel és foglalási linkkel.">')
    bar = f'<div class=wbar><span>Frissítve: {DATUM}</span><a href="elvonulas-2027.pdf">PDF megnyitása</a></div>'
    doc = f'<!DOCTYPE html><html lang=hu><head><meta charset=utf-8><title>Srácos elvonulás 2027</title>{meta}<style>{webcss}</style></head><body>{bar}{"".join(pages)}{cards}{last}</body></html>'
    os.makedirs('web', exist_ok=True); open('web/index.html', 'w').write(doc)
else:
    doc = f'<html lang=hu><meta charset=utf-8><title>Srácos elvonulás 2027</title><style>{css}</style><body>{"".join(pages)}{cards}{last}</body></html>'
    open('o.html', 'w').write(doc)
print('ok', len(order), 'ház')
