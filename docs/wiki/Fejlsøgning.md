🌐 [Norsk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Feils%C3%B8king) · **Dansk** · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fels%C3%B6kning) · [English](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Troubleshooting) · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fehlersuche)

**[▶ Åbn værktøjet](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

| Problem | Prøv dette |
|---|---|
| Arket vises ikke | Værktøjet skal have internet, når det åbnes, fordi det henter tegnebiblioteket p5.js. Genindlæs siden, og tjek, om en blokering stopper cdnjs.cloudflare.com. Du kan også bruge versionen uden net, se [Installér på din enhed](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Install%C3%A9r-p%C3%A5-din-enhed). |
| Arket er tomt | Tjek, at mindst ét lag er slået til, og at rammen ikke er flyttet væk fra arket. |
| Jeg ser ingen moiré | Brug omtrent samme afstand i to lag og en vinkel på 2 til 6 grader. Se [Sådan virker moiré](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5dan-virker-moir%C3%A9). |
| Alt bliver sort | Øg afstanden, eller brug en tyndere pen. |
| Centrum bliver gennemblødt | Øg **Indre radius (mm)** på strålerne. |
| Mønstret fylder ikke arket | Gør rammen større. Den vokser ikke af sig selv, når du vælger et større ark. |
| Streger uden for papiret | Rammen er større end arket eller flyttet ud over kanten. Gør den mindre. |
| Vinklen på lag 2 ændrer sig | Slå **Animér lag 2** fra. |
| Filen bliver ikke downloadet | Brug **Download** › **Kopiér SVG**, indsæt i en tom fil, og gem den som `.svg`. |
| Jeg får kun én af de tre filer | Tillad flere downloads, når browseren spørger, eller hent filerne hver for sig med **SVG**, **PNG** og **PDF med indstillinger** i menuen **Download**. |
| PDF'en bliver ikke lavet | PDF-biblioteket hentes fra nettet. Tjek forbindelsen, eller brug **Download** › **Gem indstillinger (.txt)**. |
| Indstillingerne indlæses ikke | Brug hele teksten, fra første `{` til sidste `}`. |
| Værktøjet er langsomt | Brug større afstand eller færre noder, og slå **Optimér** fra, mens du prøver dig frem. |
| Tegningen har forkert størrelse i Inkscape | Tjek papirformatet i begge programmer, og at filen ikke er skaleret ved import. |
| Farverne rammer ikke hinanden | Flyt ikke arket mellem lagene, og tjek, at det er tapet godt fast. |
| Linket åbner ikke designet | Linket er ufuldstændigt. Bed om at få det tilsendt igen. |
| Designet mangler i appen | Appen kan have sit eget lager. Se [Installér på din enhed](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Install%C3%A9r-p%C3%A5-din-enhed). |

Finder du en fejl, eller savner du noget? Opret en sag under [Issues på GitHub](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/issues), og vedlæg indstillingsfilen.

---

[← Plot med iDraw og Inkscape](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Plot-med-iDraw-og-Inkscape) · [Privatliv og licens →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Privatliv-og-licens)
