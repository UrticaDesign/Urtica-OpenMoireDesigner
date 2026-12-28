#!/usr/bin/env python3
"""Lager hele programmet i én fil som virker uten nett, og en zip med samme fil, ikonet og installasjonsfiler:

  uten-nett/Urtica-OpenMoireDesigner-uten-nett.html
  uten-nett/Urtica-OpenMoireDesigner-uten-nett.zip

Bruk: python3 verktoy/bygg-uten-nett.py      (kjør på nytt hver gang index.html er endret)
"""
import base64
import re
import sys
import zipfile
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
    # Ikonet til Hjem-skjermen ligger i selve filen, så den klarer seg alene
    ikon = base64.b64encode((ROT / 'ikoner/ikon-180.png').read_bytes()).decode()
    html = bytt(html, r'(?=<link rel="icon")', f'<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,{ikon}">\n')
    html = bytt(html, r'<html lang="nb">', '<html lang="nb" data-uten-nett>')
    html = bytt(html, r'<script src="https://cdnjs[^"]*/p5\.min\.js"></script>',
                '<script type="text/plain" id="lisenser">\n' + lisenser + '\n</script>\n'
                + skript(V / 'p5/p5.min.js') + '\n' + skript(V / 'jspdf/jspdf.umd.min.js'))
    return html


def pakk(html, ut):
    """Zip med ikon og en installasjonsfil for hver maskin, så ikonet kan ligge på skrivebordet."""
    navn = 'urtica-openmoiredesigner'
    filer = {f'{navn}.html': html.encode(), f'{navn}.ico': (ROT / 'ikoner/ikon.ico').read_bytes(),
             f'{navn}.icns': (ROT / 'ikoner/ikon.icns').read_bytes(),
             'ikon-256.png': (ROT / 'ikoner/ikon-256.png').read_bytes()}
    filer.update({f.name: f.read_bytes() for f in sorted((V / 'installer').iterdir())})
    with zipfile.ZipFile(ut, 'w') as z:
        for n, data in filer.items():
            # fast tidsstempel, så zip-filen bare endres når innholdet gjør det
            info = zipfile.ZipInfo('Urtica OpenMoireDesigner/' + n, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if n.endswith(('.sh', '.command')) else 0o100644) << 16
            z.writestr(info, data, zipfile.ZIP_DEFLATED, 9)


if __name__ == '__main__':
    ut = ROT / 'uten-nett' / NAVN
    ut.parent.mkdir(exist_ok=True)
    html = bygg()
    ut.write_text(html, encoding='utf-8', newline='\n')
    pakk(html, ut.with_suffix('.zip'))
    print(f'{ut.name}: {ut.stat().st_size // 1024} kB')
