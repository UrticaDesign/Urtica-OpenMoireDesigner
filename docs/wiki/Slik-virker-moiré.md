🌐 **Norsk** · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5dan-virker-moir%C3%A9) · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5-fungerar-moir%C3%A9) · [English](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works) · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9)

**[▶ Åpne verktøyet](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

**På denne siden**

- [Vinkel](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9#vinkel)
- [Avstand](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9#avstand)
- [Forskyvning](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9#forskyvning)
- [Få en tydelig effekt](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9#f%C3%A5-en-tydelig-effekt)

Når to tette mønstre ligger over hverandre og er nesten like, ser øyet et tredje mønster som ikke er tegnet. Det kalles moiré. Det blir større jo likere lagene er, og derfor gir små endringer store utslag.

### Vinkel

To lag med linjer i 2,5 mm avstand gir disse stripene:

| 2° | 4° | 8° |
|---|---|---|
| <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-2.png" width="230" alt="2 grader"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-4.png" width="230" alt="4 grader"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-8.png" width="230" alt="8 grader"> |
| ca. 72 mm mellom stripene | ca. 36 mm | ca. 18 mm |

Er avstanden *d* lik i begge lag og vinkelen mellom dem *θ*, blir avstanden mellom stripene *d* / (2 · sin(*θ*/2)). Halverer du vinkelen, blir stripene omtrent dobbelt så brede.

### Avstand

Er linjene parallelle, men avstanden litt ulik, får du også striper. Avstanden mellom dem er *d₁* · *d₂* / (*d₁* − *d₂*). Med 2,6 og 2,5 mm blir det 65 mm.

### Forskyvning

To like sett med sirkler eller stråler gir buer når du flytter det ene med **Forskyv X** eller **Forskyv Y**. Jo lenger fra hverandre sentrene er, jo flere og tettere blir buene.

### Få en tydelig effekt

- Bruk omtrent samme avstand i begge lagene.
- Hold avstanden på minst to til tre ganger pennbredden, så papiret synes mellom strekene.
- Start med en vinkel mellom 2 og 6 grader.
- Slå på **Animer lag 2** for å se mønsteret bevege seg. Lag 2 roterer sakte, og når du slår av, beholder laget den vinkelen det har fått.

---

[← Lag ditt første mønster](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Lag-ditt-f%C3%B8rste-m%C3%B8nster) · [Mønstrene →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/M%C3%B8nstrene)
