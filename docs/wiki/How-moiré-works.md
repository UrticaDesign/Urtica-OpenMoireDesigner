🌐 [Norsk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Slik-virker-moir%C3%A9) · [Dansk](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5dan-virker-moir%C3%A9) · [Svenska](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/S%C3%A5-fungerar-moir%C3%A9) · **English** · [Deutsch](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/So-funktioniert-Moir%C3%A9)

**[▶ Open the tool](https://urticadesign.github.io/Urtica-OpenMoireDesigner/)**

**On this page**

- [Angle](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works#angle)
- [Spacing](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works#spacing)
- [Offset](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works#offset)
- [Get a clear effect](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/How-moir%C3%A9-works#get-a-clear-effect)

When two dense patterns lie on top of each other and are almost the same, the eye sees a third pattern that is not drawn. This is called moiré. It gets larger the more alike the layers are, which is why small changes have a big effect.

### Angle

Two layers of lines 2.5 mm apart give these stripes:

| 2° | 4° | 8° |
|---|---|---|
| <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-2.png" width="230" alt="2 degrees"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-4.png" width="230" alt="4 degrees"> | <img src="https://raw.githubusercontent.com/UrticaDesign/Urtica-OpenMoireDesigner/main/docs/wiki/bilder/vinkel-8.png" width="230" alt="8 degrees"> |
| about 72 mm between the stripes | about 36 mm | about 18 mm |

If the spacing *d* is the same in both layers and the angle between them is *θ*, the distance between the stripes is *d* / (2 · sin(*θ*/2)). Halve the angle and the stripes become about twice as wide.

### Spacing

If the lines are parallel but the spacing is slightly different, you also get stripes. The distance between them is *d₁* · *d₂* / (*d₁* − *d₂*). With 2.6 and 2.5 mm it is 65 mm.

### Offset

Two identical sets of circles or rays give arcs when you move one of them with **Offset X** or **Offset Y**. The further apart the centres are, the more arcs you get and the closer together they are.

### Get a clear effect

- Use roughly the same spacing in both layers.
- Keep the spacing at two to three times the pen width or more, so the paper shows between the lines.
- Start with an angle between 2 and 6 degrees.
- Turn on **Animate layer 2** to see the pattern move. Layer 2 rotates slowly, and when you turn it off, the layer keeps the angle it has reached.

---

[← Make your first pattern](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/Make-your-first-pattern) · [The patterns →](https://github.com/UrticaDesign/Urtica-OpenMoireDesigner/wiki/The-patterns)
