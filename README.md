# UrticaOpenMoire

Et verktøy i nettleseren som lager optiske moiré-mønstre og eksporterer dem som plotteklare SVG-filer
for penplottere, i millimeter. Hele programmet er én HTML-fil.

*Laget av Urtica design.*

[English summary below](#english-summary)

![Skjermbilde av UrticaOpenMoire med stråler og sirkler i en rund ramme](eksempler/skjermbilde.png)

## Kom i gang

1. [Åpne generatoren](https://urticadesign.github.io/UrticaOpenMoire/) i nettleseren.
2. Velg et forhåndsvalg eller trykk «Tilfeldig», juster lagene, og åpne menyen «Last ned» øverst.
   Der velger du SVG til plotteren, PNG, PDF med innstillinger, eller alle tre.

### Uten nett

[Last ned HTML-filen](https://github.com/UrticaDesign/UrticaOpenMoire/releases/latest/download/UrticaOpenMoire-uten-nett.html)
og åpne den i nettleseren på en datamaskin. p5.js, jsPDF og skrifttypen er bygget inn, så alt virker uten nett.
På iPhone og iPad: åpne [nettsiden](https://urticadesign.github.io/UrticaOpenMoire/) i Safari, legg den til på
Hjem-skjermen og åpne den én gang derfra med nett. HTML-filen kan også legges på Hjem-skjermen med Del-knappen.

Vil du ha ikonet på skrivebordet i Windows, macOS eller Linux, uansett nettleser: last ned
[zip-filen](https://github.com/UrticaDesign/UrticaOpenMoire/releases/latest/download/UrticaOpenMoire-uten-nett.zip),
pakk den ut og kjør installasjonsfilen for maskinen din. Se `LES-MEG.txt`. Chrome, Edge og Safari på Mac kan også installere
nettsiden som app. Firefox kan det bare på Windows.

## Funksjoner

- **Tre lag** som legges over hverandre, hvert med eget mønster, avstand, vinkel, forskyvning og pennfarge.
- **Tjue mønstre:** linjer, rutenett, bølger, sirkler, spiral, stråler, noder, trekantnett, bikubenett, sikksakk,
  kulelinjer, mangekanter, blomsterringer, virvel, Fresnel-ringer, hyperbler, solsikke, øyemønster,
  Lissajous-kurver og Penrose-fliser. Spiralen kan ha flere armer. Nodene har ni former og kan
  stå i rutenett eller forskjøvet.
- **25 ferdige design** å begynne med, under «Forhåndsvalg».
- **Ramme i åtte former:** rektangel, sirkel, ellipse, trekant, rombe, sekskant, mangekant og stjerne, med valgfri
  størrelse, rotasjon og plassering. Mønsteret klippes til rammen, og rammen kan tegnes med samme strek.
- **Ark:** A5, A4, A3 og kvadrat på 140, 200 eller 300 mm.
- **Tallfelt ved alle slidere**, så verdier kan skrives inn nøyaktig, også utenfor sliderens område.
- **Innstillinger** kan lagres som tekstfil og lastes inn igjen for å gjenskape et design, eller lagres som PDF
  med designet i vektor.
- **PNG** av hele arket på hvit bakgrunn i 300 dpi, litt lavere for A3.
- **Angre og gjør om** for alle endringer i designet, også med Ctrl/Cmd+Z og Ctrl/Cmd+Shift+Z.
- **Del design:** en lenke som åpner samme design hos mottakeren. Hele designet ligger i selve lenken, og ingenting
  lagres på nett.
- **Fem språk:** norsk, dansk, svensk, engelsk og tysk, med språkvelger øverst. Innstillingsfiler kan lastes inn uansett språk.

## SVG-filen

- Målene er i millimeter: 1 SVG-enhet = 1 mm.
- Filen har bare stier uten fyll.
- Hver pennfarge får sitt eget Inkscape-lag, så ett lag er én penn.
- «Optimaliser» sorterer stiene for å gi kortere pennvei.

Se [eksempel på SVG](eksempler/straler-og-sirkler.svg), [innstillingsfilen](eksempler/straler-og-sirkler.txt)
som gjenskaper det, og [innstillinger som PDF](eksempler/innstillinger.pdf).

## Bygge inn på Google Sites

Velg **Sett inn › Bygg inn › Bygg inn kode**, og lim inn hele innholdet i `index.html`. Hvis nedlasting blokkeres
der, kan du bruke «Kopier SVG» og kopiere innstillingene som tekst.

## Personvern

Designet og innstillingene blir i nettleseren din og sendes ikke noe sted. Siden henter p5.js og jsPDF fra
cdnjs og skrifttypen fra Google Fonts, så disse tjenestene mottar vanlige nettforespørsler.
HTML-filen for bruk uten nett henter ingenting.

## For utviklere

`index.html` er hele programmet. Kjør `python3 verktoy/bygg-uten-nett.py` etter hver endring i den, så `uten-nett/` følger med.
Når den nye filen er på `main`, lages en ny utgivelse automatisk. `verktoy/lag-ikoner.py` lager ikonene fra `ikoner/kilde.png` og legger den svarte U-en oppå. `sw.js` viser samme fil når nettsiden åpnes uten nett.

## Lisens

- **Kildekode:** © 2026 Urtica design, GNU General Public License v3.0, se [LICENSE](LICENSE). Den som deler en endret
  versjon, må også dele kildekoden under samme lisens.
- **Tegningene du lager:** helt frie til privat og kommersiell bruk.

Kode og skrift fra andre har egne lisenser. `index.html` henter dem over nett, og de er bygget inn i filen for bruk uten nett:

| Hva | Lisens |
|---|---|
| [p5.js](https://p5js.org/) 1.11.1 | LGPL-2.1 |
| [jsPDF](https://github.com/parallax/jsPDF) 2.5.1 | MIT |
| [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk) | SIL Open Font License 1.1 |

## English summary

**UrticaOpenMoire** is a browser tool that layers twenty patterns, from lines, waves and spirals to honeycombs, Fresnel rings and Penrose tiles, into
optical moiré patterns, and exports them as plot-ready SVG for pen plotters in real millimetres, with one Inkscape
layer per pen colour. [Open the generator](https://urticadesign.github.io/UrticaOpenMoire/) online, or
[download the offline HTML file](https://github.com/UrticaDesign/UrticaOpenMoire/releases/latest/download/UrticaOpenMoire-uten-nett.html) and open it in a browser on a computer.
Designs can be shared as a link, and settings can be saved as text and loaded again to recreate a design. The interface is available in Norwegian,
Danish, Swedish, English and German; pick a language at the top of the page.

License: [GNU GPL v3.0](LICENSE) © 2026 Urtica design. The drawings you make are yours.
