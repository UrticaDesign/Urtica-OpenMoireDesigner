#!/bin/sh
# Urtica OpenMoireDesigner: lager et lite program i «Programmer» i hjemmemappen, med ikon, og en snarvei på skrivebordet.
# Første gang: høyreklikk denne filen og velg «Åpne» (macOS spør fordi filen er lastet ned).
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/Applications/Urtica OpenMoireDesigner.app"
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
cp "$SRC/urtica-openmoiredesigner.html" "$SRC/urtica-openmoiredesigner.icns" "$APP/Contents/Resources/"
cat > "$APP/Contents/MacOS/urtica-openmoiredesigner" <<'LAUNCH'
#!/bin/sh
open "$(dirname "$0")/../Resources/urtica-openmoiredesigner.html"
LAUNCH
chmod +x "$APP/Contents/MacOS/urtica-openmoiredesigner"
cat > "$APP/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key><string>Urtica OpenMoireDesigner</string>
  <key>CFBundleDisplayName</key><string>Urtica OpenMoireDesigner</string>
  <key>CFBundleIdentifier</key><string>design.urtica.openmoiredesigner</string>
  <key>CFBundleExecutable</key><string>urtica-openmoiredesigner</string>
  <key>CFBundleIconFile</key><string>urtica-openmoiredesigner</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleVersion</key><string>1</string>
</dict>
</plist>
PLIST
touch "$APP"
ln -sfn "$APP" "$HOME/Desktop/Urtica OpenMoireDesigner"
echo "Ferdig: Urtica OpenMoireDesigner ligger i Programmer (i hjemmemappen) og på skrivebordet."
echo "Færdig: Urtica OpenMoireDesigner ligger i Programmer (i hjemmemappen) og på skrivebordet."
echo "Done: Urtica OpenMoireDesigner is in Applications (in your home folder) and on the desktop."
