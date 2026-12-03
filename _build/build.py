#!/usr/bin/env python3
"""Erzeugt die sieben Seiten des hallach-Click-Dummys aus gemeinsamen Bausteinen.
Aufruf: python3 _build/build.py  (aus dem Ordner click-dummy)"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = open(os.path.join(ROOT, 'assets/logo.svg')).read().replace('<svg ', '<svg aria-hidden="true" ', 1)
SIGNET = open(os.path.join(ROOT, 'assets/signet.svg')).read().replace('<svg ', '<svg aria-hidden="true" ', 1)
WORD = re.sub(r'viewBox="[^"]+"', 'viewBox="300 0 810 261.33"', LOGO)  # nur Wortmarke, für Farbflächen

ARR = '<span class="arr" aria-hidden="true">→</span>'
NAV = [('feuer.html', 'Feuer', 'var(--rot)'), ('wasser.html', 'Wasser', 'var(--wasser)'), ('stein.html', 'Stein', 'var(--stein)'),
       ('referenz.html', 'Referenzen', None), ('ueber-uns.html', 'Über uns', None), ('kontakt.html', 'Kontakt', None)]

def page(file, title, body, element=None, light_header=False, desc=''):
    navl = ''.join('<a href="%s"%s>%s%s</a>' % (h, ' aria-current="page"' if h == file else '',
                    '<i class="dot" style="background:%s"></i>' % c if c else '', t) for h, t, c in NAV)
    mnav = ''.join('<a href="%s">%s</a>' % (h, t) for h, t, c in NAV)
    el = ' data-element="%s"' % element if element else ''
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc or 'hallach – Öfen, Bäder, Naturstein und Fliesen aus einer Hand. Elementares Wohnen aus Neulengbach.'}">
<link rel="icon" href="assets/signet.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body{el}>
<header class="hdr{' on-light' if light_header else ''}">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="hallach Startseite">{LOGO}</a>
    <nav class="nav" aria-label="Hauptnavigation">{navl}</nav>
    <a class="btn btn-primary" href="kontakt.html#termin">Showroom-Termin</a>
    <button class="burger" aria-label="Menü" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<nav class="mnav" aria-label="Mobile Navigation">{mnav}<a class="btn btn-primary" href="kontakt.html#termin">Showroom-Termin vereinbaren</a><small>St. Pöltnerstraße 3, 3040 Neulengbach · +43 2772 52517</small></nav>
<main>
{body}
</main>
{FOOTER}
<div class="mcta"><a class="btn btn-primary" href="kontakt.html#termin">Showroom-Termin vereinbaren</a><a class="btn btn-ghost" href="tel:+43277252517" aria-label="Anrufen">Anrufen</a></div>
<div class="dummy-note">Click-Dummy · Entwurf Dezember 2026</div>
<script src="assets/main.js"></script>
</body>
</html>
'''

FOOTER = f'''<footer class="ftr">
  <div class="wrap">
    <div class="grid">
      <div><a class="logo" href="index.html" aria-label="hallach">{LOGO}</a><p class="claim">Feuer, Wasser, Stein, Zuhause.</p></div>
      <div><h4>Showroom</h4><p>hallach GmbH<br>St. Pöltnerstraße 3<br>3040 Neulengbach</p><p><a href="tel:+43277252517">+43 2772 52517</a><br><a href="mailto:office@hallach.at">office@hallach.at</a></p></div>
      <div><h4>Öffnungszeiten</h4><p>Mo, Di, Mi, Fr<br>8–12 und 14–18 Uhr</p><p>Do 8–12 Uhr</p></div>
      <div><h4>Elementares Wohnen</h4><ul><li><a href="feuer.html">Feuer · Öfen</a></li><li><a href="wasser.html">Wasser · Bad</a></li><li><a href="stein.html">Stein · Naturstein und Fliesen</a></li><li><a href="referenz.html">Referenzen</a></li><li><a href="ueber-uns.html">Über uns</a></li><li><a href="kontakt.html">Kontakt</a></li></ul></div>
    </div>
    <div class="base"><span>© 2026 hallach GmbH</span><span><a href="#">Impressum</a> · <a href="#">Datenschutz</a> · <a href="#">AGB</a> · <a href="#">Cookies</a></span></div>
  </div>
</footer>'''

def band(title, interesse=None):
    q = '?interesse=%s' % interesse if interesse else ''
    return f'''<section class="band"><div class="wrap"><h2 class="rv">{title}</h2>
<div class="btn-row rv"><a class="btn btn-primary" href="kontakt.html{q}#termin">Showroom-Termin vereinbaren {ARR}</a><a class="btn btn-ghost" href="kontakt.html{q}#anfrage">Anfrage stellen</a></div></div></section>'''

def split(img, alt, text, rev=False, light=False):
    cls = 'split' + (' rev' if rev else '') + (' light' if light else '')
    return f'''<section class="{cls}" style="padding:0"><div class="img"><img src="img/{img}.jpg" alt="{alt}" loading="lazy"></div>
<div class="panel"><p class="big rv">{text}</p><span class="wm">{WORD}</span></div></section>'''

STEPS = '''<div class="steps">
<div class="step rv"><h3>Beratung</h3><p>Im Showroom in Neulengbach. Sie sehen, fühlen und vergleichen Materialien, bevor Sie entscheiden.</p></div>
<div class="step rv"><h3>Planung</h3><p>Wir planen mit Ihnen, passend zu Raum, Alltag und Budget. Auf Wunsch Ofen, Bad und Stein in einem Konzept.</p></div>
<div class="step rv"><h3>Montage</h3><p>Unser eigenes Team aus Hafnern, Fliesen- und Steinlegern setzt um. Ein Ansprechpartner von Anfang bis Ende.</p></div>
<div class="step rv"><h3>Begleitung</h3><p>Auch nach der Übergabe sind wir da, für Service, Wartung und Fragen.</p></div>
</div>'''

def card(img, title, text, fact=''):
    f = f'<span class="fact">{fact}</span>' if fact else ''
    return f'<article class="card rv"><div class="ph"><img src="img/{img}.jpg" alt="{title}" loading="lazy"></div><div class="tx"><h3>{title}</h3><p>{text}</p>{f}</div></article>'

def cross(items):
    out = ''.join(f'<a class="rv" href="{h}"><img src="img/{i}.jpg" alt="" loading="lazy"><div><b>{t}</b><span>{s}</span></div></a>' for h, i, t, s in items)
    return f'<div class="cross">{out}</div>'

def chip(name):
    c = {'Feuer': 'var(--rot)', 'Wasser': 'var(--wasser)', 'Stein': 'var(--stein)'}[name]
    return f'<span class="chip"><i style="background:{c}"></i>{name}</span>'

REF_TEASER = f'''<a class="ref rv" href="referenz.html"><img src="img/ofen-gruen-bank.jpg" alt="Grüner Kachelofen mit Sitzbank" loading="lazy">
<div class="tx"><div class="chips">{chip("Feuer")}{chip("Wasser")}{chip("Stein")}</div><h3>Ein Haus im Wienerwald, drei Elemente</h3><p>Kachelofen mit Sitzbank, ein fugenloses Bad und ein Boden aus Naturstein. Geplant und gebaut von einem Team.</p><span class="link" style="margin-top:20px;align-self:flex-start">Referenz ansehen</span></div></a>'''

# ---------------------------------------------------------------- Startseite
index = f'''
<section class="hero" style="padding:0">
  <div class="slide active"><img src="img/hero-feuer.jpg" alt="Lodernde Flammen"></div>
  <div class="slide"><img src="img/hero-wasser.jpg" alt="Wasser in Bewegung"></div>
  <div class="slide"><img src="img/hero-stein.jpg" alt="Oberfläche aus Naturstein"></div>
  <div class="wrap">
    <span class="eyebrow" style="color:#fff">hallach · Elementares Wohnen</span>
    <h1>Feuer, Wasser, Stein, Zuhause.</h1>
    <p class="sub">Stilvolle Öfen, durchdachte Bäder, Naturstein und Fliesen. Aus einer Hand, aus der Region.</p>
    <div class="btn-row"><a class="btn btn-primary" href="kontakt.html#termin">Showroom-Termin vereinbaren {ARR}</a><a class="btn btn-ghost" href="#elemente">Elemente entdecken</a></div>
  </div>
  <div class="ticks" aria-label="Bilder wechseln"><button class="active">Feuer</button><button>Wasser</button><button>Stein</button></div>
</section>

<section>
  <div class="wrap intro">
    <span class="eyebrow">Ganz im Element</span>
    <h2 class="rv">Je digitaler die Welt, desto mehr zählt das Echte.</h2>
    <p class="lead rv">Ein Feuer, das knistert. Wasser, das beruhigt. Stein, der trägt. Seit 1971 bringt hallach diese Elemente in Häuser und Wohnungen im Wienerwald und rund um Neulengbach. Wir planen, liefern und bauen mit eigenem Team, damit aus einem Raum ein Zuhause wird.</p>
  </div>
</section>

<section id="elemente" class="sand">
  <div class="wrap">
    <span class="eyebrow">Unsere Elemente</span>
    <h2 class="rv">Drei Elemente. Ein Team.</h2>
    <div class="tiles">
      <a class="tile rv" href="feuer.html" style="--c:var(--rot)"><img src="img/feuer-knistern.jpg" alt="Flammen"><span class="tag">Feuer</span><div class="cap"><h3>Öfen</h3><p>Kachelöfen, Heizkamine, Kaminöfen, Stilöfen und Küchenherde.</p><span class="go">Zum Feuer</span></div></a>
      <a class="tile rv" href="wasser.html" style="--c:var(--wasser)"><img src="img/wasser-haende.jpg" alt="Wasser in Händen"><span class="tag">Wasser</span><div class="cap"><h3>Bad</h3><p>Badplanung, Ausstattung und Fliesen, auch fugenlos im Großformat.</p><span class="go">Zum Wasser</span></div></a>
      <a class="tile rv" href="stein.html" style="--c:var(--stein)"><img src="img/stein-hand.jpg" alt="Hand auf Naturstein"><span class="tag">Stein</span><div class="cap"><h3>Naturstein und Fliesen</h3><p>Für Wohnraum, Küche, Terrasse und Garten.</p><span class="go">Zum Stein</span></div></a>
    </div>
  </div>
</section>

{split('feuer-menschen', 'Menschen am Feuer', 'Feuer ist viel mehr als nur eine sichtbare Wärmequelle. Ein Ofen von hallach verwandelt den Wohnraum in ein Zuhause.')}

<section>
  <div class="wrap">
    <span class="eyebrow">Aus einer Hand</span>
    <h2 class="rv" style="max-width:16ch">Ein Ansprechpartner für Ofen, Bad und Stein.</h2>
    {STEPS}
  </div>
</section>

<section class="sand">
  <div class="wrap">
    <span class="eyebrow">Referenz</span>
    {REF_TEASER}
  </div>
</section>

<section>
  <div class="wrap">
    <div class="show rv">
      <div class="ph"><img src="img/ofen-gruen.jpg" alt="Kachelofen im Showroom" loading="lazy"></div>
      <div class="tx">
        <span class="eyebrow" style="color:#fff;opacity:.7">Showroom Neulengbach</span>
        <h2>Elemente zum Anfassen.</h2>
        <p>Öfen in Betrieb, Fliesen im Großformat, Naturstein in der Hand. Nehmen Sie sich Zeit, wir nehmen sie uns auch.</p>
        <div class="hours"><div><span>Mo, Di, Mi, Fr</span><span>8–12 · 14–18 Uhr</span></div><div><span>Do</span><span>8–12 Uhr</span></div><div><span>Adresse</span><span>St. Pöltnerstraße 3, Neulengbach</span></div></div>
        <div class="btn-row"><a class="btn btn-light" href="kontakt.html#termin">Termin vereinbaren {ARR}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="sand">
  <div class="wrap">
    <span class="eyebrow">Aktuelles</span>
    <h2 class="rv">Neues von hallach.</h2>
    <div class="news">
      <article class="rv"><time>Dezember 2026</time><h3>55 Jahre hallach</h3><p>1971 gegründet von Rosemarie und Leopold Hallach. Heute führt Meister Wolfgang Hallach das Unternehmen.</p></article>
      <article class="rv"><time>November 2026</time><h3>Neues Jahr, neue Erscheinung</h3><p>hallach zeigt sich mit neuer Marke: Elementares Wohnen. Feuer, Wasser, Stein.</p></article>
      <article class="rv"><time>Oktober 2026</time><h3>Fugenlos bis 120 × 260 cm</h3><p>Großformatige Platten für Bad und Wohnraum, jetzt im Showroom zu sehen.</p></article>
    </div>
  </div>
</section>

{band('Kommen Sie vorbei. Wir zeigen Ihnen alle drei Elemente.')}
'''

# ---------------------------------------------------------------- Element-Seiten
def element_page(key, name, hero, eyebrow_line, headline, story, products, split_img, split_text, cross_items, band_text, ref_img):
    cards = ''.join(card(*p) for p in products)
    return f'''
<section class="hero hero-el" style="padding:0">
  <div class="ph"><img src="img/{hero}.jpg" alt="{name}"></div>
  <div class="wrap"><span class="elab"><i></i>{name}</span><h1 style="max-width:13ch">{headline}</h1><p class="sub">{eyebrow_line}</p>
  <div class="btn-row"><a class="btn btn-primary" href="kontakt.html?interesse={key}#termin">Showroom-Termin vereinbaren {ARR}</a><a class="btn btn-ghost" href="#angebot">Angebot ansehen</a></div></div>
</section>
<section><div class="wrap two">
  <div><span class="eyebrow">Die Magie des Elements</span>{story}</div>
  <div class="ph rv"><img src="img/{ref_img}.jpg" alt="" loading="lazy"></div>
</div></section>
<section id="angebot" class="sand"><div class="wrap">
  <span class="eyebrow">Was wir anbieten</span><h2 class="rv">{name} bei hallach.</h2>
  <div class="cards">{cards}</div>
</div></section>
{split(split_img, '', split_text, rev=True)}
<section><div class="wrap">
  <span class="eyebrow">So arbeiten wir</span><h2 class="rv" style="max-width:18ch">Von der ersten Idee bis zum fertigen Raum.</h2>{STEPS}
</div></section>
<section class="sand"><div class="wrap">
  <span class="eyebrow">Elemente verbinden</span><h2 class="rv" style="max-width:18ch">Am schönsten wird es, wenn alles zusammenpasst.</h2>
  {cross(cross_items)}
  <div style="margin-top:48px">{REF_TEASER}</div>
</div></section>
{band(band_text, key)}
'''

feuer = element_page('feuer', 'Feuer', 'hero-feuer', 'Öfen von hallach. Geplant, gesetzt und betreut von unseren Hafnern.',
  'Es knistert, knackt und klingt.',
  '''<h2 class="rv">Ein Feuer, das lodert. Es schenkt uns Wärme und Geborgenheit.</h2>
<p class="lead rv" style="margin-top:28px">Feuer erhellt und vermittelt uns das Gefühl von Sicherheit, von etwas Ursprünglichem, das uns erdet. Es bringt Menschen zusammen.</p>
<p class="rv muted" style="margin-top:20px">Ein hochwertiger Holzofen heizt bei richtiger Handhabung CO₂-neutral. Er ist die natürlichste Art, zu heizen und sich zu entspannen, und eine Anschaffung auf Lebenszeit.</p>''',
  [('kachelofen', 'Kachelöfen', 'Speichert die Wärme und gibt sie stundenlang als angenehme Strahlungswärme ab. Individuell gesetzt, in Form und Farbe frei.', 'Strahlungswärme'),
   ('heizkamin', 'Heizkamine', 'Wärmt den Raum schnell über die Luft und zeigt das Feuer hinter großer Scheibe. Eingebaut in Wand oder Raum.', 'Schnelle Wärme'),
   ('kaminofen', 'Kaminöfen', 'Die freistehende Alternative, wenn der Platz fehlt. Lässt sich bei einem Umzug mitnehmen.', 'Freistehend'),
   ('stilofen', 'Stilöfen', 'Historische Formen und Kacheln, neu gebaut oder liebevoll restauriert.', 'Mit Geschichte'),
   ('kuechenherd', 'Küchenherde', 'Kochen, backen und heizen mit Holz. Der Herd als Mittelpunkt der Küche.', 'Kochen mit Feuer'),
   ('ofen-eck', 'Service', 'Wartung, Reinigung und Reparatur für Ihren Ofen. Damit er Jahrzehnte lang zuverlässig brennt.', 'Für die Lebenszeit')],
  'feuer-gesicht', 'Ein Ofen von hallach verwandelt den Wohnraum in ein Zuhause.',
  [('stein.html', 'stein-hand', 'Ofen trifft Stein', 'Verkleidungen und Sockel aus Naturstein'), ('wasser.html', 'bad-bogen', 'Wärme im Bad', 'Ein Bad, das zum Ofen passt')],
  'Erleben Sie Feuer im Showroom.', 'ofen-gruen')

wasser = element_page('wasser', 'Wasser', 'hero-wasser', 'Bäder von hallach. Geplant, ausgestattet und verfliest aus einer Hand.',
  'Es plätschert, rauscht und beruhigt.',
  '''<h2 class="rv">Ein Wasser, das fließt. Es erfrischt uns und schenkt Ruhe und Klarheit.</h2>
<p class="lead rv" style="margin-top:28px">Wasser vermittelt uns das Gefühl von Reinheit, von etwas Ursprünglichem, das uns belebt und unsere Sinne erneuert. Es bringt uns in Einklang mit uns selbst.</p>
<p class="rv muted" style="margin-top:20px">Wir planen Ihr Bad als Ganzes: Grundriss, Ausstattung, Licht und Oberflächen. Und wir bauen es mit eigenem Team.</p>''',
  [('bad-marmor', 'Badplanung', 'Vom Grundriss bis zum Detail. Wir planen Ihr Bad passend zu Raum und Alltag und zeigen es Ihnen vorher.', 'Alles aus einer Hand'),
   ('waschtisch', 'Ausstattung', 'Waschtische, Wannen, Duschen und Armaturen, ausgewählt im Showroom und abgestimmt auf die Oberflächen.', 'Auswahl im Showroom'),
   ('dusche-gross', 'Großformat fugenlos', 'Platten bis 120 × 260 cm. So entstehen Nassbereiche ohne Fugen und ohne Schwachstellen.', 'Bis 120 × 260 cm'),
   ('bad-frei', 'Badfliesen', 'Von Beton- und Marmoroptik bis zur Dekorfliese. Pflegeleicht und beständig.', 'Viele Formate'),
   ('bad-natur', 'Wohlfühlbad', 'Wanne, Licht und warme Oberflächen. Ein Bad, in dem man gern bleibt.', 'Zum Entspannen'),
   ('bad-holz', 'Sanierung', 'Wir erneuern Ihr bestehendes Bad, sauber geplant und mit klarem Zeitplan.', 'Neu im Bestand')],
  'wasser-gesicht', 'Ein Bad von hallach verwandelt Ihr Badezimmer in eine Wohlfühloase.',
  [('stein.html', 'bad-dunkel', 'Bad trifft Stein', 'Waschtische und Wände aus Naturstein'), ('feuer.html', 'heizkamin', 'Wärme im ganzen Haus', 'Ein Ofen, der zum Bad passt')],
  'Erleben Sie Wasser im Showroom.', 'wasser-beine')

stein = element_page('stein', 'Stein', 'hero-stein', 'Naturstein und Fliesen von hallach. Für Wohnraum, Küche, Terrasse und Garten.',
  'Er fühlt sich kühl, massiv und kraftvoll an.',
  '''<h2 class="rv">Ein Stein, der formt. Er erzählt Geschichten und schenkt Beständigkeit.</h2>
<p class="lead rv" style="margin-top:28px">Stein verleiht Räumen Struktur und vermittelt uns das Gefühl von Stabilität, von etwas Ursprünglichem, das uns schützt und trägt.</p>
<p class="rv muted" style="margin-top:20px">Stein ist viel mehr als nur ein Baustoff. Wir wählen ihn mit Ihnen aus, schneiden, verlegen und pflegen ihn.</p>''',
  [('wohnen-stein', 'Naturstein innen', 'Böden, Wände, Treppen und Fensterbänke. Jede Platte ein Unikat.', 'Für den Wohnraum'),
   ('kueche-stein', 'Küche und Waschtisch', 'Arbeitsplatten und Rückwände aus Naturstein oder keramischen Platten.', 'Robust im Alltag'),
   ('wohnen-marmor', 'Fliesen Wohnraum', 'Beton, Marmor, Holz, Metall oder Vintage. Feinsteinzeug in vielen Formaten und Farben.', 'Viele Optiken'),
   ('terrasse', 'Terrasse und außen', 'Feinsteinzeug in 2 cm Stärke. Frostbeständig, trittsicher und schön.', 'Outdoor 2 cm'),
   ('pool-terrasse', 'Pool und Garten', 'Beckenränder, Wege und Mauern aus Stein. Innen und außen aus einem Guss.', 'Innen wie außen'),
   ('fliese-muster', 'Dekor und Muster', 'Vom Wiener Gründerzeit-Muster bis zur Zementfliese. Für Böden mit Charakter.', 'Nostalgie')],
  'stein-steinmetz', 'Ein Raum mit Stein von hallach wird zu einem Ort von zeitloser Eleganz.',
  [('feuer.html', 'kachelofen', 'Stein trifft Feuer', 'Ofensockel und Verkleidungen aus Naturstein'), ('wasser.html', 'bad-marmor', 'Stein im Bad', 'Marmoroptik und Naturstein für das Bad')],
  'Erleben Sie Stein im Showroom.', 'stein-fels')

# ---------------------------------------------------------------- Referenz
referenz = f'''
<section class="hero hero-el hero-sm" style="padding:0">
  <div class="ph"><img src="img/ofen-gruen-bank.jpg" alt="Kachelofen mit Sitzbank"></div>
  <div class="wrap"><span class="eyebrow" style="color:#fff">Referenz · Beispielprojekt</span><h1 style="font-size:clamp(40px,6vw,84px);max-width:16ch">Ein Haus im Wienerwald, drei Elemente.</h1>
  <div class="chips" style="margin-top:24px">{chip("Feuer")}{chip("Wasser")}{chip("Stein")}</div></div>
</section>
<section><div class="wrap two" style="align-items:start">
  <div><span class="eyebrow">Ausgangslage</span><p class="lead rv">Ein Einfamilienhaus aus den 1970er-Jahren, frisch gekauft von einer jungen Familie. Der Wunsch: Wärme ohne Gasheizung, ein Bad zum Durchatmen und ein Boden, der Generationen hält.</p></div>
  <div class="side rv"><h3>Auf einen Blick</h3>
    <div class="row"><b>Ort</b><br><span class="muted">Wienerwald, Niederösterreich</span></div>
    <div class="row"><b>Leistungen</b><br><span class="muted">Kachelofen mit Sitzbank, Badsanierung, Naturstein-Boden</span></div>
    <div class="row" style="border:0"><b>Hinweis</b><br><span class="muted">Beispielinhalt für den Click-Dummy. Wird durch ein echtes Projekt ersetzt.</span></div>
  </div>
</div></section>
{split('ofen-gruen', 'Grüner Kachelofen', '<span style="font-size:.55em;display:block;opacity:.8;margin-bottom:14px">Feuer</span>Ein grüner Kachelofen mit Sitzbank wird zur Mitte des Wohnraums.')}
{split('bad-marmor', 'Bad mit freistehender Wanne', '<span style="font-size:.55em;display:block;opacity:.8;margin-bottom:14px">Wasser</span>Großformatige Platten, fugenlos verlegt. Die Wanne steht frei im Raum.', rev=True).replace('class="panel"', 'class="panel" style="background:var(--wasser)"')}
{split('wohnen-stein', 'Wohnraum mit Natursteinboden', '<span style="font-size:.55em;display:block;opacity:.8;margin-bottom:14px">Stein</span>Ein heller Naturstein verbindet Wohnraum, Ofen und Terrasse.').replace('class="panel"', 'class="panel" style="background:var(--stein)"')}
<section><div class="wrap">
  <span class="eyebrow">Ergebnis</span>
  <h2 class="rv" style="max-width:20ch">Ein Team, ein Zeitplan, ein Zuhause.</h2>
  <p class="lead rv" style="max-width:62ch;margin-top:24px">Planung, Ofenbau, Bad und Boden kamen aus einer Hand. Die Familie hatte einen Ansprechpartner und musste keine Gewerke abstimmen.</p>
  <blockquote class="rv" style="margin-top:48px;border-left:3px solid var(--rot);padding-left:28px;font-size:clamp(22px,2.2vw,30px);font-weight:500;line-height:1.3;max-width:34ch">„Am Abend sitzen wir alle auf der Ofenbank. Genau so haben wir uns das vorgestellt.“<span class="small" style="display:block;margin-top:14px;font-weight:400">Beispielzitat</span></blockquote>
</div></section>
<section class="sand"><div class="wrap">
  <span class="eyebrow">Weitere Referenzen</span><h2 class="rv">Mehr aus unseren Projekten.</h2>
  <div class="refgrid">
    <a class="ref rv" href="#"><img src="img/heizkamin.jpg" alt="" loading="lazy"><div class="tx"><div class="chips">{chip("Feuer")}</div><h3>Heizkamin im Altbau</h3></div></a>
    <a class="ref rv" href="#"><img src="img/bad-dunkel.jpg" alt="" loading="lazy"><div class="tx"><div class="chips">{chip("Wasser")}{chip("Stein")}</div><h3>Bad in schwarzem Marmor</h3></div></a>
    <a class="ref rv" href="#"><img src="img/terrasse.jpg" alt="" loading="lazy"><div class="tx"><div class="chips">{chip("Stein")}</div><h3>Terrasse mit Weitblick</h3></div></a>
  </div>
</div></section>
{band('Sie planen ein ähnliches Projekt?')}
'''

# ---------------------------------------------------------------- Über uns
ueber = f'''
<section class="hero hero-el hero-sm" style="padding:0">
  <div class="ph"><img src="img/stein-steinmetz.jpg" alt="Handwerker bei der Arbeit an Stein"></div>
  <div class="wrap"><span class="eyebrow" style="color:#fff">Über uns</span><h1 style="font-size:clamp(40px,6vw,84px);max-width:15ch">Handwerk aus Neulengbach. Seit 1971.</h1></div>
</section>
<section><div class="wrap two">
  <div><span class="eyebrow">Wer wir sind</span><h2 class="rv">Ein Familienbetrieb mit Hafnern, Fliesen- und Steinlegern.</h2>
  <p class="lead rv" style="margin-top:28px">hallach ist Hafner, Fliesen- und Plattenleger und Fachhandel in einem. Wir beraten im eigenen Showroom und bauen mit eigenem Team. So bekommen Sie Ofen, Bad und Stein aus einer Hand.</p>
  <p class="rv muted" style="margin-top:20px">Geschäftsführer ist Meister Wolfgang Hallach.</p></div>
  <div class="ph rv"><img src="img/stilofen.jpg" alt="Historischer Kachelofen" loading="lazy"></div>
</div></section>
<section class="sand"><div class="wrap">
  <span class="eyebrow">Geschichte</span><h2 class="rv">Über 50 Jahre Wärme und Handwerk.</h2>
  <div class="tl">
    <div class="rv"><b>1971</b><p>Rosemarie und Leopold Hallach gründen das Unternehmen und bauen einen Schauraum mit Materiallager. Der Kachelofen von Meister Hallach wird zum Symbol für Behaglichkeit.</p></div>
    <div class="rv"><b>1982</b><p>hallach wächst auf 45 Mitarbeiter. Neue Ausstellungsräume und ein neues Lager entstehen.</p></div>
    <div class="rv"><b>1989</b><p>Aus dem Einzelunternehmen wird die hallach GmbH. Meister Wolfgang Hallach übernimmt die Geschäftsführung.</p></div>
    <div class="rv"><b>1997</b><p>Rund ein Dutzend Handwerksbetriebe gründen gemeinsam Wienerwaldhandwerk. Leistungen mehrerer Gewerke aus einer Hand.</p></div>
    <div class="rv"><b>2010</b><p>hallach patentiert ein selbst entwickeltes Sockelprofil.</p></div>
    <div class="rv"><b>2026</b><p>Neue Marke, gleiche Werte: hallach steht für Elementares Wohnen.</p></div>
  </div>
</div></section>
{split('wald', 'Wald von oben', 'Ein Holzofen ist eine Anschaffung auf Lebenszeit. Bei richtiger Handhabung heizt er CO₂-neutral.').replace('class="panel"', 'class="panel" style="background:var(--gruen)"')}
<section><div class="wrap">
  <span class="eyebrow">Netzwerk</span><h2 class="rv" style="max-width:20ch">Starke Partner für Ihr ganzes Projekt.</h2>
  <div class="cards">
    <article class="card rv" style="border:1.5px solid var(--line)"><div class="tx"><h3>Wienerwaldhandwerk</h3><p>Ein Zusammenschluss ausgewählter Handwerksbetriebe der Region. Mehrere Gewerke, abgestimmt aus einer Hand.</p></div></article>
    <article class="card rv" style="border:1.5px solid var(--line)"><div class="tx"><h3>HENRIK HAUS</h3><p>Partner im Netzwerk. Beschreibung folgt.</p></div></article>
    <article class="card rv" style="border:1.5px solid var(--line)"><div class="tx"><h3>Natursteine Wienerwald</h3><p>Partner für Naturstein aus der Region.</p></div></article>
  </div>
</div></section>
<section class="dark"><div class="wrap two">
  <div><span class="eyebrow" style="color:#fff;opacity:.7">Jobs</span><h2 class="rv">Arbeiten mit Feuer, Wasser und Stein.</h2><p class="lead rv" style="margin-top:24px;color:#ddd">Wir suchen Hafner, Fliesenleger und Lehrlinge, die gern mit den Händen und mit Menschen arbeiten.</p>
  <div class="btn-row rv"><a class="btn btn-light" href="kontakt.html#anfrage">Jetzt melden {ARR}</a></div></div>
  <div class="ph rv"><img src="img/feuer-lagerfeuer.jpg" alt="" loading="lazy"></div>
</div></section>
{band('Lernen Sie uns kennen. Im Showroom in Neulengbach.')}
'''

# ---------------------------------------------------------------- Kontakt
pick = ''.join(f'<label><input type="checkbox" name="interesse" value="{v}"> {t}</label>' for v, t in [('feuer', 'Feuer · Öfen'), ('wasser', 'Wasser · Bad'), ('stein', 'Stein · Naturstein und Fliesen')])
kontakt = f'''
<section style="padding-top:150px"><div class="wrap">
  <span class="eyebrow">Kontakt und Showroom</span>
  <h1 style="font-size:clamp(40px,6vw,84px);max-width:14ch">Kommen Sie vorbei.</h1>
  <p class="lead" style="max-width:52ch;margin-top:22px">Im Showroom sehen Sie Öfen in Betrieb, Fliesen im Großformat und Naturstein zum Anfassen. Das Erstgespräch ist kostenlos.</p>
</div></section>
<section style="padding-top:0"><div class="wrap formwrap">
  <div>
    <div class="tabs" role="tablist"><button data-tab="termin" class="active">Showroom-Termin</button><button data-tab="anfrage">Anfrage stellen</button></div>
    <div data-pane="termin" id="termin">
      <form data-dummy>
        <div class="full"><label>Woran haben Sie Interesse?</label><div class="pick">{pick}</div></div>
        <div><label for="t-d">Wunschtag</label><input id="t-d" type="date"></div>
        <div><label for="t-z">Uhrzeit</label><select id="t-z"><option>Vormittag, 8–12 Uhr</option><option>Nachmittag, 14–18 Uhr</option></select></div>
        <div><label for="t-n">Name</label><input id="t-n" autocomplete="name" placeholder="Vor- und Nachname"></div>
        <div><label for="t-t">Telefon</label><input id="t-t" type="tel" autocomplete="tel" placeholder="+43"></div>
        <div class="full"><label for="t-e">E-Mail</label><input id="t-e" type="email" autocomplete="email"></div>
        <div class="full"><label for="t-m">Was planen Sie? (optional)</label><textarea id="t-m" placeholder="Zum Beispiel: Kachelofen im Neubau, Bad sanieren, Terrasse neu"></textarea></div>
        <div class="full"><button class="btn btn-primary" type="submit">Termin anfragen {ARR}</button><p class="small" style="margin-top:12px">Wir bestätigen Ihren Termin innerhalb eines Werktags.</p></div>
      </form>
      <div class="thanks"><h3>Danke, wir melden uns.</h3><p>Wir bestätigen Ihren Showroom-Termin innerhalb eines Werktags telefonisch oder per E-Mail.</p><p class="small" style="margin-top:12px">Im Click-Dummy wird nichts versendet.</p></div>
    </div>
    <div data-pane="anfrage" id="anfrage" hidden>
      <form data-dummy>
        <div class="full"><label>Worum geht es?</label><div class="pick">{pick}</div></div>
        <div><label for="a-n">Name</label><input id="a-n" autocomplete="name"></div>
        <div><label for="a-e">E-Mail</label><input id="a-e" type="email" autocomplete="email"></div>
        <div class="full"><label for="a-m">Ihre Nachricht</label><textarea id="a-m"></textarea></div>
        <div class="full"><label><input type="checkbox" style="width:auto;margin-right:8px">Bitte senden Sie mir die Broschüre per Post.</label></div>
        <div class="full"><button class="btn btn-primary" type="submit">Anfrage senden {ARR}</button></div>
      </form>
      <div class="thanks"><h3>Danke für Ihre Anfrage.</h3><p>Wir antworten Ihnen innerhalb eines Werktags.</p><p class="small" style="margin-top:12px">Im Click-Dummy wird nichts versendet.</p></div>
    </div>
  </div>
  <aside class="side">
    <h3>Showroom Neulengbach</h3>
    <p>hallach GmbH<br>St. Pöltnerstraße 3<br>3040 Neulengbach</p>
    <div class="hours light" style="margin-top:20px"><div><span>Mo, Di, Mi, Fr</span><span>8–12 · 14–18 Uhr</span></div><div><span>Do</span><span>8–12 Uhr</span></div></div>
    <div class="map" aria-label="Kartenplatzhalter"><svg viewBox="0 0 400 250" role="img" aria-label="Karte Neulengbach (Platzhalter)"><rect width="400" height="250" fill="#E4DCD3"/><path d="M0 170 C90 150 140 190 220 160 S340 120 400 140" stroke="#fff" stroke-width="10" fill="none"/><path d="M150 0 L190 250" stroke="#fff" stroke-width="6"/><path d="M0 60 L400 90" stroke="#efe9e3" stroke-width="4"/><circle cx="182" cy="160" r="12" fill="#E94633"/><circle cx="182" cy="160" r="4" fill="#fff"/><text x="200" y="150" font-family="Inter Tight, sans-serif" font-size="13" font-weight="600" fill="#222221">hallach</text></svg></div>
    <div class="row" style="margin-top:12px"><b>Telefon</b><br><a href="tel:+43277252517">+43 2772 52517</a></div>
    <div class="row"><b>Allgemein</b><br><a href="mailto:office@hallach.at">office@hallach.at</a></div>
    <div class="row"><b>Verkauf</b><br><a href="mailto:sales@hallach.at">sales@hallach.at</a></div>
    <div class="row" style="border:0"><b>Buchhaltung</b><br><a href="mailto:finance@hallach.at">finance@hallach.at</a></div>
  </aside>
</div></section>
'''

PAGES = [
  ('index.html', 'hallach · Elementares Wohnen', index, None, False),
  ('feuer.html', 'Feuer · Öfen von hallach', feuer, 'feuer', False),
  ('wasser.html', 'Wasser · Bäder von hallach', wasser, 'wasser', False),
  ('stein.html', 'Stein · Naturstein und Fliesen von hallach', stein, 'stein', False),
  ('referenz.html', 'Referenz · Ein Haus im Wienerwald · hallach', referenz, None, False),
  ('ueber-uns.html', 'Über uns · hallach', ueber, None, False),
  ('kontakt.html', 'Kontakt und Showroom · hallach', kontakt, None, True),
]
for f, t, b, e, light in PAGES:
    open(os.path.join(ROOT, f), 'w').write(page(f, t, b, e, light))
    print('geschrieben', f)
