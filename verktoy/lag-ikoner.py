#!/usr/bin/env python3
"""Lager alle ikonene fra Urticas bilde, ikoner/kilde.png.

Bruk: python3 verktoy/lag-ikoner.py      (trenger Pillow)
Strekene er tynne og tette, så små ikoner bruker et tettere utsnitt rundt de to sentrene og litt tykkere strek.
I 16 og 32 punkter er det ikke plass til alle ringene, så der tegnes samme motiv med færre og tykkere ringer.
"""
import io
import struct
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

IK = Path(__file__).resolve().parent.parent / 'ikoner'
SENTER = (538, 749)
# størrelse: (halv bredde på utsnittet i bildet, ekstra strektykkelse)
UTSNITT = {48: (74, 3), 64: (85, 3), 128: (130, 3), 180: (170, 1), 192: (170, 1),
           256: (230, 1), 512: (285, 1)}


RINGER = ((517, 774), (560, 725))
# størrelse: (halv bredde på utsnittet, avstand mellom ringene i bildet, strek i punkter)
ENKEL = {16: (52, 36, 1.3), 32: (62, 27, 1.6)}


def enkel(s):
    r, avstand, strek = ENKEL[s]
    n, k = s * 16, s * 16 / (2 * r)
    lag = Image.new('L', (n, n), 255)
    d = ImageDraw.Draw(lag)
    for x, y in RINGER:
        x, y = (x - SENTER[0] + r) * k, (y - SENTER[1] + r) * k
        for i in range(12):
            q = (i + 0.5) * avstand * k + strek * 8
            d.ellipse((x - q, y - q, x + q, y + q), outline=0, width=round(strek * 16))
    return lag.resize((s, s), Image.LANCZOS).convert('RGB')


def rund(b):
    """Avrundede hjørner til skrivebordet, der systemet ikke runder av selv."""
    s = b.width
    maske = Image.new('L', (s * 8, s * 8), 0)
    ImageDraw.Draw(maske).rounded_rectangle((0, 0, s * 8 - 1, s * 8 - 1), radius=s * 8 * 0.2, fill=255)
    b = b.convert('RGBA')
    b.putalpha(maske.resize((s, s), Image.LANCZOS))
    return b


def ikon(bilde, s):
    if s in ENKEL:
        return enkel(s)
    r, tykk = UTSNITT[s]
    x, y = SENTER
    u = bilde.crop((x - r, y - r, x + r, y + r))
    if tykk > 1:
        u = u.resize((r * 4, r * 4), Image.LANCZOS).filter(ImageFilter.MinFilter(tykk))
    return u.resize((s, s), Image.LANCZOS)


def png(b):
    ut = io.BytesIO()
    b.save(ut, 'PNG')
    return ut.getvalue()


def ico(bilder):
    hode, data, pos = struct.pack('<HHH', 0, 1, len(bilder)), b'', 6 + 16 * len(bilder)
    for s, b in bilder:
        d = png(rund(b))
        hode += struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(d), pos + len(data))
        data += d
    return hode + data


def icns(b):
    # PNG-baserte oppføringer: ic07 128, ic08 256, ic09 512, ic11 16@2x, ic12 32@2x
    kropp = b''
    for s, tag in {128: b'ic07', 256: b'ic08', 512: b'ic09', 32: b'ic11', 64: b'ic12'}.items():
        d = png(rund(b[s]))
        kropp += tag + struct.pack('>I', len(d) + 8) + d
    return b'icns' + struct.pack('>I', len(kropp) + 8) + kropp


def main():
    kilde = Image.open(IK / 'kilde.png').convert('RGB')
    b = {s: ikon(kilde, s) for s in (*ENKEL, *UTSNITT)}
    for s in (32, 180, 192, 512):
        b[s].save(IK / f'ikon-{s}.png')
    rund(b[256]).save(IK / 'ikon-256.png')
    (IK / 'ikon.ico').write_bytes(ico([(s, b[s]) for s in (16, 32, 48, 64, 128, 256)]))
    (IK / 'ikon.icns').write_bytes(icns(b))
    return b


if __name__ == '__main__':
    main()
