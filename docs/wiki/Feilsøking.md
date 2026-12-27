🌐 **Norsk** · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fejls%C3%B8gning) · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fels%C3%B6kning) · [English](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Troubleshooting) · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fehlersuche)

**[▶ Åpne verktøyet](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

| Problem | Prøv dette |
|---|---|
| Arket vises ikke | Verktøyet må ha nett når det åpnes, fordi det henter tegnebiblioteket p5.js. Last siden på nytt, og sjekk om en blokkering stopper cdnjs.cloudflare.com. |
| Arket er tomt | Sjekk at minst ett lag er slått på, og at rammen ikke er flyttet bort fra arket. |
| Jeg ser ingen moiré | Bruk omtrent samme avstand i to lag, og en vinkel på 2 til 6 grader. Se [Slik virker moiré](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9). |
| Alt blir svart | Øk avstanden, eller bruk en tynnere penn. |
| Sentrum blir gjennomvått | Øk **Indre radius (mm)** på strålene. |
| Mønsteret fyller ikke arket | Gjør rammen større. Den vokser ikke av seg selv når du velger et større ark. |
| Streker utenfor papiret | Rammen er større enn arket eller flyttet ut over kanten. Gjør den mindre. |
| Vinkelen på lag 2 endrer seg | Slå av **Animer lag 2**. |
| Nedlastingen skjer ikke | Bruk **Kopier SVG**, lim inn i en tom fil og lagre den som `.svg`. |
| PDF-en blir ikke laget | PDF-biblioteket hentes fra nettet. Sjekk nettet, eller bruk **Lagre innstillinger (.txt)**. |
| Innstillingene lastes ikke inn | Bruk hele teksten, fra første `{` til siste `}`. |
| Verktøyet er tregt | Bruk større avstand eller færre noder, og slå av **Optimaliser** mens du prøver deg fram. |
| Tegningen har feil størrelse i Inkscape | Sjekk papirformatet i begge programmene, og at filen ikke er skalert ved import. |
| Fargene treffer ikke hverandre | Ikke flytt arket mellom lagene, og sjekk at det er godt tapet. |

Finner du en feil, eller savner du noe? Skriv en sak under [Issues på GitHub](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/issues), og legg ved innstillingsfilen.

---

[← Plott med iDraw og Inkscape](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Plott-med-iDraw-og-Inkscape) · [Personvern og lisens →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Personvern-og-lisens)
