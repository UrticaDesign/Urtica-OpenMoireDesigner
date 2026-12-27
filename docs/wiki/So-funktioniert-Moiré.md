🌐 [Norsk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9) · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5dan-virker-moir%C3%A9) · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5-fungerar-moir%C3%A9) · [English](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works) · **Deutsch**

**[▶ Werkzeug öffnen](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

**Auf dieser Seite**

- [Winkel](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9#winkel)
- [Abstand](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9#abstand)
- [Versatz](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9#versatz)
- [So wird der Effekt deutlich](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9#so-wird-der-effekt-deutlich)

Liegen zwei dichte, fast gleiche Muster übereinander, sieht das Auge ein drittes Muster, das nicht gezeichnet ist. Das nennt man Moiré. Es wird umso größer, je ähnlicher sich die Ebenen sind. Deshalb haben kleine Änderungen eine große Wirkung.

### Winkel

Zwei Ebenen mit Linien im Abstand von 2,5 mm ergeben diese Streifen:

| 2° | 4° | 8° |
|---|---|---|
| <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-2.png" width="230" alt="2 Grad"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-4.png" width="230" alt="4 Grad"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-8.png" width="230" alt="8 Grad"> |
| ca. 72 mm zwischen den Streifen | ca. 36 mm | ca. 18 mm |

Ist der Abstand *d* in beiden Ebenen gleich und der Winkel zwischen ihnen *θ*, beträgt der Abstand zwischen den Streifen *d* / (2 · sin(*θ*/2)). Halbierst du den Winkel, werden die Streifen etwa doppelt so breit.

### Abstand

Sind die Linien parallel, aber der Abstand ist etwas verschieden, entstehen ebenfalls Streifen. Ihr Abstand ist *d₁* · *d₂* / (*d₁* − *d₂*). Bei 2,6 und 2,5 mm sind das 65 mm.

### Versatz

Zwei gleiche Sätze von Kreisen oder Strahlen ergeben Bögen, wenn du einen davon mit **Versatz X** oder **Versatz Y** verschiebst. Je weiter die Mittelpunkte auseinanderliegen, desto mehr Bögen entstehen und desto dichter liegen sie.

### So wird der Effekt deutlich

- Verwende in beiden Ebenen ungefähr denselben Abstand.
- Halte den Abstand bei mindestens dem Zwei- bis Dreifachen der Stiftbreite, damit das Papier zwischen den Linien sichtbar bleibt.
- Beginne mit einem Winkel zwischen 2 und 6 Grad.
- Schalte **Ebene 2 animieren** ein, um das Muster in Bewegung zu sehen. Ebene 2 dreht sich langsam, und beim Ausschalten behält die Ebene den erreichten Winkel.

---

[← Mach dein erstes Muster](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Mach-dein-erstes-Muster) · [Die Muster →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Die-Muster)
