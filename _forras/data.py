# Srácos elvonulás 2027 – KÖZÖS ADATOK (pdf.py és site.py is ezt használja)
# Frissítéskor csak ezt a fájlt kell átírni: DATUM, H (házak), KIESETT.
import html
E = html.escape
DATUM = '2026. december 19.'
A = 'https://www.airbnb.hu/rooms/%s?check_in=%s&check_out=%s&adults=5'
DA = ('2027-04-30', '2027-05-03'); DB = ('2027-05-01', '2027-05-04')
def ab(i, d=DB): return A % (i, *d)
def bk(p, d=DB): return f'https://www.booking.com/hotel/{p}.hu.html?checkin={d[0]}&checkout={d[1]}&group_adults=5&no_rooms=1&selected_currency=HUF'
def ft(n): return f'{n:,}'.replace(',', '\u202f')
E = html.escape

# csoport: top / jo / komp / extra ; pa = ápr.30–máj.3. ár, pb = máj.1–4. ár (None = nincs friss ár)
# extra = kötelező felár Ft-ban (dézsa stb.), wl = wellness címkék
H = [
 dict(k='aframe', g='jo', n='A-Frame erdei faház', pl='Ostrá Lúka, Zólyom mellett · Szlovákia', pa=248151, pb=244108, extra=0, et='',
      site='Airbnb', url=ab('898570640946479240'), auto='2 óra 17 perc', km='160 km', tag='A legjobb erdei hangulat (dézsa)',
      agy='2 franciaágy + 3 szimpla', wl=['Dézsa', 'Szauna'], kor='Erdő közepén, bekerítve, nincs szomszéd', ert='4,98 / 5 · 48 vélemény',
      lem='Ingyenes ápr. 17-ig', jo='Tényleg egyedül vagytok az erdőben. Fatüzelésű dézsa és finn szauna az árban, grill, tűzrakó, tó 2 percre.',
      rossz='Kinti száraz vécé és napelemes kinti zuhany. Az erdei út esőben sáros lehet.', kerd='Hova lehet leparkolni, ha esik?'),
 dict(k='kosk', g='jo', n='Chata Koskónia', pl='Kokava nad Rimavicou · Szlovákia', pa=221733, pb=221733, extra=0, et='',
      site='Airbnb', url=ab('1539226731308541834'), auto='2 óra 51 perc', km='183 km', tag='Legolcsóbb a jó helyek közül',
      agy='3 franciaágy + 3 szimpla, 4 hálószoba', wl=['Dézsa', 'Masszázskád', 'Szauna'], kor='Hegyoldalban, a szomszéd házak üresek a leírás szerint',
      ert='Még nincs értékelése', lem='Ingyenes ápr. 26-ig', jo='4 külön hálószoba, rendes fürdőszoba, kandalló, fedett terasz kilátással.',
      rossz='A házigazda nem adja ki „ivós” fiatal társaságnak, és még nincs értékelése.', kerd='Írjatok előre: 5 barát, pihenés, nem buli. Rendben van így?'),
 dict(k='evi', g='jo', n='Évi Vendégház', pl='Pilismarót, Dunakanyar', pa=272650, pb=260800, extra=0, et='',
      site='Booking', url=bk('hu/evi-vendeghaz-dunakanyar'), auto='54 perc', km='48,5 km', tag='A legközelebbi jó hely',
      agy='4 szimpla + 1 franciaágy, 2 hálószoba', wl=['Jakuzzi'], kor='Elkerített kert; a szállásadó szerint nincs közvetlen szomszéd. A Duna 400 m.',
      ert='9,6 / 10 · 44 vélemény', lem='Ingyenes ápr. 17-ig (máj. 1-i érkezés)', jo='Korlátlan saját jakuzzi az árban, tűzrakó, kinti konyha. Alig egy óra autóval.',
      rossz='Dunai környék, nem erdő közepe. Buli tilos. Az Airbnb-n drágább (293 442 Ft), a Bookingon foglaljatok.', kerd='Mennyire hallatszik át este a szomszédba?'),
 dict(k='cald', g='jo', n='Calderus House', pl='Dobogókő, Pilis', pa=None, pb=292330, extra=0, et='',
      site='Booking', url=bk('hu/calderus-house-dobogoko'), auto='33 perc', km='26,1 km', tag='A legközelebbi erdei ház',
      agy='6 szimpla + 1 franciaágy, 3 hálószoba', wl=['Jakuzzi'], kor='Fás kert, zsákutca, a falu központja 5 perc séta',
      ert='9,7 / 10 · csak 3 vélemény', lem='Ingyenes ápr. 30-ig', jo='Erdő, Kéktúra a háznál, kandalló, bogrács, egész évben használható kinti jakuzzi.',
      rossz='Este 8-tól reggel 8-ig csendes időszak. A szomszédok távolsága nem ismert. Csak máj. 1–4. fér a keretbe (ápr. 30-ra 315 000 Ft).', kerd='Mennyire lehet este hangosan beszélgetni a jakuzziban?'),
 dict(k='blanka', g='jo', n='Blanka Vendégház', pl='Erdőbénye, Zemplén', pa=232500, pb=None, extra=0, et='',
      site='szallas.hu', url='https://szallas.hu/blanka-vendeghaz-erdobenye?checkin=2027-04-30&checkout=2027-05-03&adults=5', auto='2 óra 30 perc', km='245 km', tag='Legjobb hazai ár-érték',
      agy='7 szimpla + 1 franciaágy', wl=['Dézsa', 'Szauna'], kor='Csendes zsákutca, patakok mellett, de faluban', ert='9,5 / 10 · 13 vélemény',
      lem='Ingyenes ápr. 22-ig, előleg kell', jo='Baráti társaságok dicsérik, bőven van ágy, bográcsozó terasz.',
      rossz='Falu, tehát vannak szomszédok. A máj. 1–4. dátumot nem néztük.', kerd='Van-e dézsafűtési felár?'),
 dict(k='chal', g='top', n='Chalúpka na konci', pl='Horná Huta, Selmecbánya mellett · Szlovákia', pa=230230, pb=232040, extra=0, et='',
      site='Booking', url=bk('sk/chalupka-na-konci', DA), auto='2 óra 2 perc', km='', tag='A legjobban értékelt',
      agy='3 franciaágy + 2 emeletes ágy, 3 hálószoba', wl=['Jakuzzi'], kor='Önálló ház, 3 km-re a várostól', ert='10 / 10 · 31 vélemény',
      lem='Ingyenes ápr. 24-ig', jo='Hangulatos parasztház, kandalló, kerti tűzrakó, saját jakuzzi.',
      rossz='Ketten emeletes ágyon alszotok. Buli és rendezvény tilos.', kerd='Belefér este a hangos nevetés? Van jakuzzi-felár?'),
 dict(k='klokoc', g='jo', n='Ház a falu vezetőjénél', pl='Klokoč, Poľana-hegység · Szlovákia', pa=171570, pb=161361, extra=0, et='',
      site='Airbnb', url=ab('1547239057305561741'), auto='2 óra 27 perc', km='157 km', tag='A legolcsóbb, ahol minden benne van',
      agy='5 szimpla ágy, 2 szoba', wl=['Jakuzzi', 'Infraszauna'], kor='A házigazda a szomszéd házban lakik', ert='5,0 / 5 · 14 vélemény',
      lem='Ingyenes lemondás van', jo='Pont 5 külön ágy, kandalló, kis tó, nemzeti park mellett.',
      rossz='22 és 7 óra között csend, a házzal szemben játszótér.', kerd='Május elején működik már a jakuzzi?'),
 dict(k='vadhaz', g='jo', n='Mátrai Vadászház', pl='Mátraterenye', pa=None, pb=205480, extra=0, et='',
      site='Booking', url=bk('hu/matrai-vadaszhaz'), auto='1 óra 31 perc', km='124 km', tag='Olcsó, közeli, 4 hálószobás',
      agy='6 szimpla + 1 franciaágy, 4 hálószoba', wl=['Jakuzzi', 'Infraszauna'], kor='Falu főutcáján, nem erdőben', ert='9,4 / 10 · 7 vélemény',
      lem='Ingyenes ápr. 17-ig', jo='Nagy ház, mindenkinek rendes ágy, régi vadászházas hangulat.',
      rossz='A neve ellenére nem erdei ház, utcafronti. Buli tilos.', kerd='Csak a tiétek a jakuzzi?'),
 dict(k='maja', g='jo', n='Maja Vendégház', pl='Nagyvisnyó, Bükk', pa=None, pb=203610, extra=12000, et='+ 12 000 Ft egy dézsafűtés',
      site='Booking', url=bk('hu/maja-vendeghaz-nagyvisnyo'), auto='2 óra 6 perc', km='176 km', tag='Bükk, jó áron',
      agy='3 szimpla + 2 franciaágy, 2 szoba', wl=['Dézsa'], kor='Falu közepén, Szilvásvárad 7 km', ert='9,9 / 10 · 10 vélemény',
      lem='Ingyenes ápr. 17-ig', jo='Szépen felújított parasztház, túraútvonalak közel.',
      rossz='Falu, 22 és 8 óra között csend, buli tilos. A dézsa minden fűtése külön fizetős.', kerd='Lesznek más vendégek az udvaron?'),
 dict(k='mate', g='jo', n='Mátra Túraközpont villa', pl='Parádsasvár, Mátra', pa=None, pb=273645, extra=0, et='',
      site='Airbnb', url=ab('1573736413296159576'), auto='1 óra 33 perc', km='116 km', tag='A legkényelmesebb, közel',
      agy='5 hálószoba, 6 ágy', wl=['Dézsa'], kor='Saját ház és udvar, de 20 m-re egy panzió', ert='4,96 / 5 · 27 vélemény',
      lem='Ingyenes lemondás van', jo='5 hálószoba, 5 fürdő, mindenkinek saját hely.',
      rossz='Nem elszigetelt. Az ára ingadozik: dec. 15-én 250 230 Ft volt, most újra drágább.', kerd='Mennyire hallatszik át a panzióba?'),
 dict(k='obid', g='komp', n='Rumcajz borház', pl='Obid, Esztergom mellett · Szlovákia', pa=131363, pb=124571, extra=22400, et='+ kb. 22 400 Ft jakuzzi a teljes foglalásra',
      site='Airbnb', url=ab('979361883627179090', DA), auto='49 perc', km='43,4 km', tag='Legolcsóbb dézsával',
      agy='13 szimpla ágy, 3 szoba', wl=['Dézsa'], kor='Falusi borház, szomszédokkal', ert='5,0 / 5 · 21 vélemény',
      lem='Nincs ingyenes lemondás', jo='Nagyon közel, saját bor, kérhető reggeli és vacsora.',
      rossz='Nem erdő. A máj. 1–4. dátum dec. 18-án nem jelent meg a keresőben – ellenőrizni kell.', kerd='Lesznek más vendégek is?'),
 dict(k='johanka', g='komp', n='Chatka Johanka', pl='Počúvadlo-tó · Szlovákia', pa=195387, pb=195387, extra=55950, et='+ kb. 56 000 Ft dézsa, ha mindhárom nap kell (50 €/nap)',
      site='Airbnb', url=ab('1326174193710311518'), auto='1 óra 54 perc', km='', tag='Faház erdei tó mellett',
      agy='5 rendes ágy + 1 pótágy, 2 szoba', wl=['Dézsa'], kor='Erdős üdülőövezet, pár lépés a tó', ert='5,0 / 5 · 4 vélemény',
      lem='Nincs ingyenes lemondás', jo='Nagyon hangulatos: fa, tó, bogrács, kandalló.',
      rossz='A dézsa napidíjas, ezzel a keret széle. Kevés vélemény.', kerd='Milyen közel vannak a szomszéd nyaralók?'),
 dict(k='vad', g='top', n='Vadregény Vendégház', pl='Vámosmikola, Börzsöny', pa=233544, pb=233544, extra=0, et='',
      site='Airbnb', url=ab('42630459'), auto='1 óra 2 perc', km='', tag='Közel, rengeteg ággyal',
      agy='8 szimpla + 1 franciaágy', wl=['6 fős jakuzzi', 'Dézsa', 'Medence', 'Infraszauna'], kor='Falu közepén, nagy zárt udvar', ert='4,67 / 5 · 3 vélemény',
      lem='Ingyenes ápr. 1-ig', jo='Kifejezetten baráti társaságnak ajánlják.',
      rossz='Régies berendezés, kevés vélemény, nem erdő.', kerd='Van-e dézsafűtési felár?'),
 dict(k='litka', g='top', n='Harmónia Vendégház', pl='Litka, Cserehát', pa=287439, pb=None, extra=0, et='',
      site='Airbnb', url=ab('1086108347018830005', DA), auto='2 óra 25 perc', km='243 km', tag='A legjobb jakuzzi',
      agy='5 szimpla + 3 franciaágy, 4 szoba, 4 fürdő', wl=['6 fős jakuzzi', 'Szauna'], kor='Kis falu, majdnem 1 hektáros telek', ert='5,0 / 5 · 3 vélemény',
      lem='Ingyenes márc. 31-ig', jo='Modern, tágas, nagy kert, fedett 6 fős jakuzzi – a vendégek szerint 6-an is kényelmesen elfértek benne – és privát szauna.',
      rossz='Messze van, drága, inkább falusi, mint erdei.', kerd='Van felár a jakuzzira?'),
 dict(k='slow', g='komp', n='Slowlife Mátra', pl='Mátraszentistván', pa=290410, pb=None, extra=0, et='',
      site='Booking', url=bk('hu/slowlife-matra', DA), auto='1 óra 37 perc', km='123 km', tag='Mátrai, falu szélén',
      agy='4 szimpla + 1 emeletes + 1 franciaágy, 2 szoba', wl=['Pezsgőfürdő?'], kor='Fás telek a falu szélén', ert='9,4 / 10 · 6 vélemény',
      lem='Ingyenes ápr. 23-ig', jo='Közel van, erdős környék, önálló ház.',
      rossz='A jakuzzi nem biztos, 2 szobában 5 ember, a keret felső széle.', kerd='Saját és használható a jakuzzi?'),
 dict(k='gh', g='extra', n='A Golden Hill alatt', pl='Selmecbánya mellett · Szlovákia', pa=174709, pb=165919, extra=0, et='',
      site='Airbnb', url=ab('996239297310808822'), auto='2 óra 2 perc', km='', tag='Dézsa nélkül, de saját szaunával',
      agy='2 franciaágy + 2 szimpla (+ matrac, kihúzható kanapé), 3 hálószoba', wl=['Szauna'], kor='Kis hétvégiházas falu, Selmecbányától 4 km',
      ert='4,96 / 5 · 28 vélemény', lem='Ingyenes ápr. 30-ig', jo='Fatüzelésű finn szauna, kandalló, tűzrakós terasz, nagy étkezőasztal. A házigazdát mindenki dicséri.',
      rossz='Nincs dézsa. Csak 4 rendes ágy, az ötödik ember matracon vagy kanapén alszik. Kinti biztonsági kamera, a kútvizet forralni kell.', kerd='Lehet a közelben mobil dézsát bérelni?'),
 dict(k='ruzina', g='extra', n='Ház a Ružiná-tónál', pl='Ružiná · Szlovákia', pa=55284, pb=55284, extra=0, et='',
      site='Airbnb', url=ab('936712607711495668'), auto='2 óra 27 perc', km='156 km', tag='Dézsa nélkül, a legolcsóbb',
      agy='7 ágy, 2 hálószoba', wl=[], kor='Erdőben, pár lépésre a tótól', ert='4,91 / 5 · 22 vélemény',
      lem='Ingyenes ápr. 29-ig', jo='Fejenként 11 ezer. Erdő, tó, kandalló, tűzrakó.',
      rossz='Nincs dézsa, és más házak is látszanak a fák között.', kerd='Mindenkinek külön ágy jut?'),
 dict(k='hrin', g='extra', n='Nagyapa faháza a fák alatt', pl='Hriňová, Poľana alatt · Szlovákia', pa=121255, pb=115358, extra=0, et='',
      site='Airbnb', url=ab('1658069499085877301'), auto='2 óra 43 perc', km='177 km', tag='Dézsa nélkül, a leghangulatosabb',
      agy='3 szimpla + 2 emeletes ágy', wl=[], kor='Különálló faház rétek és fenyők közt', ert='5,0 / 5 · 6 vélemény',
      lem='Ingyenes ápr. 29-ig', jo='Igazi régi hegyi ház, teljes nyugalom.',
      rossz='Nincs dézsa, nincs CO-érzékelő a kandallóhoz.', kerd='Lehet a közelben mobil dézsát bérelni?'),
]
KIESETT = [
 ('Wellness Villa Diana, Boldogkőváralja', 'csak 4 rendes ágy, az ötödik kanapén aludna (5 külön ágy kell)', ab('45529142')),
 ('Tanya Üdülőház, Garáb', '335 100 Ft – a 60 ezres fejenkénti határ fölött', 'https://szallas.hu/tanya-udulohaz-garab?checkin=2027-04-30&checkout=2027-05-03&adults=5'),
 ('Gerendaporta, Nagylóc', 'kb. 405–435 ezer Ft – túl drága', 'https://gerendaporta.hu/arak-es-foglalas/'),
 ('Panoráma Vendégház, Jásd', '381 130 Ft – túl drága', bk('hu/panorama-vendeghaz-jasd', DA)),
 ('Chalet Stará Horáreň, Dobšiná', 'jó ház, de 3 óra autóval, és a wellness felára ismeretlen', ab('30167128')),
 ('Dom Na Studenci, Banský Studenec', 'jakuzzi és szauna felárral a keret fölött', ab('46685142')),
 ('Jákó Ház, Bakonyjákó', 'mindkét dátumra foglalt', 'https://szallas.hu/jako-haz-bakonyjako'),
]
GROUPS = [('top', 'A három legjobb'), ('jo', 'Jó lehetőségek'), ('komp', 'Kompromisszumokkal'), ('extra', 'Dézsa nélkül, nagyon olcsón')]


# Nagy felbontású képek a weboldalhoz (hotlink a foglalóoldalakról): kulcs -> URL-lista (első = borítókép)
import json as _json, os as _os
FOTOK = _json.load(open(_os.path.join(_os.path.dirname(__file__) or '.', 'fotok.json')))

# Google Térkép keresés házanként (Airbnb-nél a pontos cím csak foglalás után látszik → falu/környék)
MAPS = {
 'aframe': ('Ostrá Lúka, Szlovákia', False), 'kosk': ('Kokava nad Rimavicou, Szlovákia', False),
 'evi': ('47.7951417,18.8948972', True), 'cald': ('47.715948,18.895342', True),
 'blanka': ('Blanka Vendégház, Erdőbénye', True), 'chal': ('48.438658,18.910465', True),
 'klokoc': ('Klokoč, Detva, Szlovákia', False), 'vadhaz': ('48.027565,19.951526', True),
 'maja': ('Maja Vendégház, Nagyvisnyó', True), 'mate': ('Mátra Túraközpont, Parádsasvár', True),
 'obid': ('Obid, Szlovákia', False), 'johanka': ('Počúvadlo, Szlovákia', False),
 'vad': ('Vámosmikola', False), 'litka': ('Litka', False),
 'slow': ('Slowlife Mátra, Mátraszentistván', True), 'ruzina': ('Ružiná, Szlovákia', False),
 'hrin': ('Hriňová, Szlovákia', False),
 'gh': ('Banská Štiavnica, Szlovákia', False),
}

# Erdős környék (szűrőhöz a weboldalon): erdő közepén vagy erdős üdülőövezetben, nem faluközpontban. Új háznál döntsd el a hirdetés alapján.
ERDO = {'aframe', 'kosk', 'cald', 'johanka', 'ruzina', 'hrin'}

# TOP 3 a weboldal tetején (Balázs, dec. 21.: „top 3 legfelülre, és írd le, miért”). Sorrend = ajánlás. Ha a top változik, a g='top' csoportot is igazítsd.
TOP3 = [
 ('litka', 'Itt a legjobb a jakuzzi: fedett, 6 fős, és a vendégek szerint 6-an is kényelmesen elfértek benne. Mellé privát szauna, majdnem 1 hektáros kert, 4 hálószoba és 4 fürdő – nagyon kényelmesen elfértek.',
           'Solymártól 2 óra 25 perc, közel a 60 000 Ft-os kerethez (57 488 Ft/fő), csak ápr. 30. – máj. 3. szabad, falusi, nem erdei, és csak 3 értékelése van.'),
 ('vad',   'Szintén 6 fős jakuzzi, mellé dézsa, medence és infraszauna – ennyi wellness sehol máshol nincs. Ez van a legközelebb (1 óra 2 perc), olcsó (46 709 Ft/fő), és kifejezetten baráti társaságoknak ajánlják.',
           'Falu közepén van (nagy zárt udvar, de nem erdő), régies a berendezés, és csak 3 értékelése van.'),
 ('chal',  'A legjobban értékelt hely (10/10, 31 vélemény), a vendégek külön kiemelik, hogy a jakuzzi érkezéskor már fel van fűtve. Hangulatos parasztház kandallóval, tűzrakóval, 2 órára, 46 408 Ft/fő.',
           'A jakuzzi méretét nem írják – előre meg kell kérdezni, hogy 5-en elfértek-e benne. Ketten emeletes ágyon alszotok.'),
]
_o = [t[0] for t in TOP3]
H.sort(key=lambda x: _o.index(x['k']) if x['k'] in _o else len(_o))
