#!/bin/sh
# Urtica OpenMoireDesigner: legger programmet i hjemmemappen, med ikon i programmenyen og på skrivebordet.
# Kjør:  sh installer-linux.sh   (eller dobbeltklikk og velg «Kjør»)
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
# Ikke en skjult mappe: Firefox og Chromium fra Snap eller Flatpak får ikke åpne filer i skjulte mapper
DEST="$HOME/Urtica OpenMoireDesigner"
APPS="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
mkdir -p "$DEST" "$APPS"
cp "$SRC/urtica-openmoiredesigner.html" "$SRC/ikon-256.png" "$DEST/"
LAUNCHER="$APPS/urtica-openmoiredesigner.desktop"
cat > "$LAUNCHER" <<DESKTOP
[Desktop Entry]
Type=Application
Version=1.0
Name=Urtica OpenMoireDesigner
Comment=Moiré-mønstre for penplottere, uten nett
Exec=xdg-open "$DEST/urtica-openmoiredesigner.html"
Icon=$DEST/ikon-256.png
Terminal=false
Categories=Graphics;
DESKTOP
chmod +x "$LAUNCHER"
DESK="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
[ -n "$DESK" ] || DESK="$HOME/Desktop"
if [ -d "$DESK" ]; then
  cp "$LAUNCHER" "$DESK/urtica-openmoiredesigner.desktop"
  chmod +x "$DESK/urtica-openmoiredesigner.desktop"
  # GNOME: merk snarveien som klarert, så den kan startes med dobbeltklikk
  gio set "$DESK/urtica-openmoiredesigner.desktop" metadata::trusted true 2>/dev/null || true
fi
update-desktop-database "$APPS" 2>/dev/null || true
echo "Ferdig: Urtica OpenMoireDesigner ligger i «$DEST», i programmenyen og på skrivebordet."
echo "Færdig: Urtica OpenMoireDesigner ligger i «$DEST», i programmenuen og på skrivebordet."
echo "Done: Urtica OpenMoireDesigner is in \"$DEST\", in the applications menu and on the desktop."
echo "GNOME: høyreklikk ikonet og velg «Tillat oppstart» første gang. / højreklik ikonet og vælg «Tillad opstart». / right-click the icon and choose \"Allow Launching\"."
