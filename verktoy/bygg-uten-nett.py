#!/usr/bin/env python3
"""Lager uten-nett/Urtica-OpenMoireDesigner-uten-nett.html: hele programmet i én fil som virker uten nett.

Bruk: python3 verktoy/bygg-uten-nett.py      (kjør på nytt hver gang index.html er endret)
"""
import base64
import re
import sys
from pathlib import Path

V = Path(__file__).resolve().parent
ROT = V.parent
NAVN = 'Urtica-OpenMoireDesigner-uten-nett.html'


def les(sti):
    return sti.read_text(encoding='utf-8')


def bytt(tekst, monster, nytt):
    """Bytter ut nøyaktig ett treff, og stopper hvis index.html er endret."""
    tekst, antall = re.subn(monster, lambda _: nytt, tekst)
    if antall != 1:
        sys.exit(f'Fant {antall} treff i index.html, ventet 1: {monster}')
    return tekst


def skript(sti):
    kode = les(sti)
    if re.search(r'</script|<!--', kode, re.I):
        sys.exit(f'{sti.name} kan ikke legges rett inn i siden')
    return '<script>' + kode + '</script>'


def bygg():
    skrift = base64.b64encode((V / 'skrift/hanken-grotesk.woff2').read_bytes()).decode()
    font = ('<style>@font-face{font-family:"Hanken Grotesk";font-weight:100 900;font-display:swap;'
            f'src:url(data:font/woff2;base64,{skrift}) format("woff2")}}</style>\n')
    lisenser = '\n\n'.join(f'===== {n} =====\n' + les(V / f) for n, f in (
        ('p5.js', 'p5/LICENSE.txt'), ('jsPDF', 'jspdf/LICENSE.txt'), ('Hanken Grotesk', 'skrift/OFL.txt')))
    if '</script' in lisenser.lower():
        sys.exit('Lisensteksten kan ikke legges inn')

    html = les(ROT / 'index.html')
    html = bytt(html, r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\n', '')
    html = bytt(html, r'<link href="https://fonts\.googleapis\.com[^>]*>\n', font)
    html = bytt(html, r'<html lang="nb">', '<html lang="nb" data-uten-nett>')
    html = bytt(html, r'<script src="https://cdnjs[^"]*/p5\.min\.js"></script>',
                '<script type="text/plain" id="lisenser">\n' + lisenser + '\n</script>\n'
                + skript(V / 'p5/p5.min.js') + '\n' + skript(V / 'jspdf/jspdf.umd.min.js'))
    return html


if __name__ == '__main__':
    ut = ROT / 'uten-nett' / NAVN
    ut.parent.mkdir(exist_ok=True)
    ut.write_text(bygg(), encoding='utf-8', newline='\n')
    print(f'{ut.name}: {ut.stat().st_size // 1024} kB')
