#!/usr/bin/env python3
"""Erzeugt die Homepage-Version von Zahlongus für https://tiefbauleitung.com/app/zahlongus/

Aufruf (aus diesem Repository):
    python3 tools/homepage_app.py /pfad/zu/tiefbauleitung/public/app/zahlongus

Der Zielordner wird vollständig neu geschrieben. Er enthält danach alles, was das Spiel braucht
(keine Verweise auf fremde Server oder auf Ordner ausserhalb von /app/zahlongus/).
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'zahlongus'
HOME = 'https://tiefbauleitung.com/app/zahlongus/'
FAMILIES = ('Atkinson Hyperlegible', 'Chakra Petch')


def build(out: Path) -> None:
    if out.exists():
        shutil.rmtree(out)
    (out / 'fonts').mkdir(parents=True)

    html = (SRC / 'index.html').read_text(encoding='utf-8')
    html = (html.replace('../fonts/fonts.css', 'fonts/fonts.css')
                .replace('../info.html', 'info.html')
                .replace('https://acortese-wq.github.io/Pokemon_LP21/zahlongus/', HOME))
    left = re.findall(r'(?:href|src)="\.\./[^"]*"', html)
    if left:
        sys.exit(f'Noch Verweise ausserhalb des App-Ordners: {left}')
    if 'APP_VERSION=' not in html:
        sys.exit('APP_VERSION fehlt')
    (out / 'index.html').write_text(html, encoding='utf-8')

    for name in ('manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'vorschau.png'):
        shutil.copy2(SRC / name, out / name)

    # Nur die Schriften, die Zahlongus verwendet
    css = (ROOT / 'fonts' / 'fonts.css').read_text(encoding='utf-8')
    blocks = re.findall(r'/\* ([^*]+?) \*/\s*(@font-face \{.*?\})', css, re.S)
    keep = ['/* Schriften lokal ausgeliefert (keine Verbindung zu fremden Servern). Lizenz: SIL Open Font License 1.1, siehe OFL.txt */']
    for label, block in blocks:
        if label.startswith(FAMILIES):
            keep.append(f'/* {label} */\n{block}')
            font = re.search(r'url\(([^)]+)\)', block).group(1)
            shutil.copy2(ROOT / 'fonts' / font, out / 'fonts' / font)
    (out / 'fonts' / 'fonts.css').write_text('\n'.join(keep) + '\n', encoding='utf-8')
    shutil.copy2(ROOT / 'fonts' / 'OFL.txt', out / 'fonts' / 'OFL.txt')

    version = re.search(r"APP_VERSION='([^']+)'", html).group(1)
    (out / 'info.html').write_text(INFO.replace('{{VERSION}}', version), encoding='utf-8')
    print(f'Zahlongus {version} → {out}')


INFO = """<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Zahlongus – Infos und Datenschutz</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="fonts/fonts.css">
<style>
:root{color-scheme:dark;--bg:#070b18;--panel:#18213d;--line:#3b4c86;--ink:#eef3ff;--ink2:#a9b6dc;--cyan:#3fe0ff}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 50% 0%,#1a2350,var(--bg) 70%) fixed;color:var(--ink);font:17px/1.55 'Atkinson Hyperlegible',system-ui,sans-serif}
main{width:min(760px,100%);margin:0 auto;padding:24px 16px 60px}
h1{font:700 clamp(1.8rem,7vw,2.4rem)/1.1 'Chakra Petch',system-ui,sans-serif;margin:10px 0 6px}
h2{font:700 1.2rem 'Chakra Petch',system-ui,sans-serif;color:var(--cyan);margin:24px 0 8px}
section{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:4px 18px 14px;margin-top:16px}
a{color:var(--cyan)} ul{padding-left:20px} li{margin:4px 0} small{color:var(--ink2)}
</style>
</head>
<body>
<main>
<p><a href="./">← Zurück zum Spiel</a></p>
<h1>Zahlongus</h1>
<p>Mathe-Lernspiel für die 1. bis 6. Klasse nach Lehrplan 21. Gratis, ohne Werbung, ohne Anmeldung.</p>

<section>
<h2>Herausgeber</h2>
<p>Alessandro Cortese, Chur. Vollständige Angaben: <a href="/impressum/">Impressum von tiefbauleitung.com</a>.</p>
<p>Alle Figuren, Grafiken und Töne sind selbst gestaltet. Das Spiel ist ein privates, nicht kommerzielles Projekt und steht mit keinem anderen Spielehersteller in Verbindung.</p>
</section>

<section>
<h2>Datenschutz im Spiel</h2>
<ul>
<li><b>Keine Anmeldung, keine Konten, keine Cookies, kein Tracking, keine Werbung.</b></li>
<li><b>Der Spielstand bleibt auf dem Gerät.</b> Name (ein Vorname oder Spitzname genügt), Klasse, Sterne und Statistik werden nur im Browser-Speicher des Geräts abgelegt (localStorage und IndexedDB) und nicht übertragen.</li>
<li><b>Keine fremden Dienste.</b> Schriften und alle Inhalte kommen direkt von tiefbauleitung.com.</li>
<li><b>Musik und Stimme:</b> Die Musik wird im Spiel selbst erzeugt. Die englischen und deutschen Verse liest eine Stimme vor, die auf dem Gerät installiert ist. Dabei wird nichts ins Internet übertragen.</li>
<li><b>Hosting:</b> Swizzonic (Schweiz). Allgemeine Angaben: <a href="/datenschutz/">Datenschutzerklärung von tiefbauleitung.com</a>.</li>
<li><b>Sichern und übertragen:</b> Im Spiel unter «Für Eltern» gibt es einen Spielstand-Code.</li>
</ul>
</section>

<section>
<h2>Lehrplan 21</h2>
<p>Die Aufgaben orientieren sich am Lehrplan 21, Mathematik, Zyklus 1 und 2, mit den Kompetenzbereichen MA.1 Zahl und Variable, MA.2 Form und Raum sowie MA.3 Grössen, Funktionen, Daten und Zufall. Das Spiel ist ein Übungsangebot für zu Hause und ersetzt kein offizielles Lehrmittel.</p>
</section>

<section>
<h2>Schriften</h2>
<p>Atkinson Hyperlegible und Chakra Petch, <a href="fonts/OFL.txt">SIL Open Font License 1.1</a>.</p>
<p><small>Version {{VERSION}}</small></p>
</section>
</main>
</body>
</html>
"""

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).resolve())
