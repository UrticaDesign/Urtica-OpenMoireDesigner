🌐 [Norsk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Feils%C3%B8king) · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fejls%C3%B8gning) · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fels%C3%B6kning) · **English** · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Fehlersuche)

**[▶ Open the tool](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

| Problem | Try this |
|---|---|
| The sheet does not appear | The tool needs internet when it opens, because it fetches the drawing library p5.js. Reload the page, and check whether something is blocking cdnjs.cloudflare.com. You can also use the offline version, see [Install on your device](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Install-on-your-device). |
| The sheet is empty | Check that at least one layer is on, and that the frame has not been moved off the sheet. |
| I cannot see any moiré | Use roughly the same spacing in two layers, and an angle of 2 to 6 degrees. See [How moiré works](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works). |
| Everything turns black | Increase the spacing, or use a thinner pen. |
| The centre gets soaked | Increase **Inner radius (mm)** for the rays. |
| The pattern does not fill the sheet | Make the frame larger. It does not grow by itself when you choose a larger sheet. |
| Lines outside the paper | The frame is larger than the sheet or has been moved over the edge. Make it smaller. |
| The angle of layer 2 keeps changing | Turn off **Animate layer 2**. |
| The file does not download | Use **Download** › **Copy SVG**, paste into an empty file and save it as `.svg`. |
| I only get one of the three files | Allow multiple downloads when the browser asks, or get the files one by one with **SVG**, **PNG** and **PDF with settings** in the **Download** menu. |
| The PDF is not created | The PDF library is fetched from the internet. Check your connection, or use **Download** › **Save settings (.txt)**. |
| The settings do not load | Use the whole text, from the first `{` to the last `}`. |
| The tool is slow | Use larger spacing or fewer nodes, and turn off **Optimise** while you experiment. |
| The drawing has the wrong size in Inkscape | Check the paper format in both programs, and that the file was not scaled on import. |
| The colours do not line up | Do not move the sheet between layers, and check that it is taped down well. |
| The link does not open the design | The link is incomplete. Ask for it to be sent again. |
| The design is missing in the app | The app may have its own storage. See [Install on your device](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Install-on-your-device). |

Found a bug, or missing something? Open an issue under [Issues on GitHub](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/issues) and attach the settings file.

---

[← Plot with iDraw and Inkscape](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Plot-with-iDraw-and-Inkscape) · [Privacy and licence →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Privacy-and-licence)
