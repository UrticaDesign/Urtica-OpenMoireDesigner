🌐 [Norsk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Feils%C3%B8king) · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fejls%C3%B8gning) · **Svenska** · [English](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Troubleshooting) · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fehlersuche)

**[▶ Öppna verktyget](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

| Problem | Prova det här |
|---|---|
| Arket visas inte | Verktyget behöver internet när det öppnas, eftersom det hämtar ritbiblioteket p5.js. Ladda om sidan och kontrollera om något blockerar cdnjs.cloudflare.com. Du kan också använda versionen utan nät, se [Installera på din enhet](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Installera-p%C3%A5-din-enhet). |
| Arket är tomt | Kontrollera att minst ett lager är på och att ramen inte är flyttad bort från arket. |
| Jag ser ingen moiré | Använd ungefär samma avstånd i två lager och en vinkel på 2 till 6 grader. Se [Så fungerar moiré](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5-fungerar-moir%C3%A9). |
| Allt blir svart | Öka avståndet eller använd en tunnare penna. |
| Mitten blir genomblöt | Öka **Inre radie (mm)** på strålarna. |
| Mönstret fyller inte arket | Gör ramen större. Den växer inte av sig själv när du väljer ett större ark. |
| Streck utanför papperet | Ramen är större än arket eller flyttad utanför kanten. Gör den mindre. |
| Vinkeln på lager 2 ändras | Slå av **Animera lager 2**. |
| Filen laddas inte ner | Använd **Ladda ned** › **Kopiera SVG**, klistra in i en tom fil och spara den som `.svg`. |
| Jag får bara en av de tre filerna | Tillåt flera nedladdningar när webbläsaren frågar, eller hämta filerna var för sig med **SVG**, **PNG** och **PDF med inställningar** i menyn **Ladda ned**. |
| PDF:en skapas inte | PDF-biblioteket hämtas från nätet. Kontrollera anslutningen eller använd **Ladda ned** › **Spara inställningar (.txt)**. |
| Inställningarna läses inte in | Använd hela texten, från första `{` till sista `}`. |
| Verktyget är långsamt | Använd större avstånd eller färre noder, och slå av **Optimera** medan du provar dig fram. |
| Teckningen har fel storlek i Inkscape | Kontrollera pappersformatet i båda programmen och att filen inte har skalats vid import. |
| Färgerna passar inte ihop | Flytta inte arket mellan lagren, och kontrollera att det är ordentligt tejpat. |
| Länken öppnar inte designen | Länken är ofullständig. Be om att få den skickad igen. |
| Designen saknas i appen | Appen kan ha sitt eget lager. Se [Installera på din enhet](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Installera-p%C3%A5-din-enhet). |

Hittar du ett fel eller saknar du något? Skapa ett ärende under [Issues på GitHub](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/issues) och bifoga inställningsfilen.

---

[← Plotta med iDraw och Inkscape](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Plotta-med-iDraw-och-Inkscape) · [Integritet och licens →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Integritet-och-licens)
