#!/bin/sh
# UrticaOpenMoire: lager et lite program i «Programmer» i hjemmemappen, med ikon, og en snarvei på skrivebordet.
# Første gang: høyreklikk denne filen og velg «Åpne» (macOS spør fordi filen er lastet ned).
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/Applications/UrticaOpenMoire.app"
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
cp "$SRC/urticaopenmoire.html" "$SRC/urticaopenmoire.icns" "$APP/Contents/Resources/"
cat > "$APP/Contents/MacOS/urticaopenmoire" <<'LAUNCH'
#!/bin/sh
open "$(dirname "$0")/../Resources/urticaopenmoire.html"
LAUNCH
chmod +x "$APP/Contents/MacOS/urticaopenmoire"
cat > "$APP/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key><string>UrticaOpenMoire</string>
  <key>CFBundleDisplayName</key><string>UrticaOpenMoire</string>
  <key>CFBundleIdentifier</key><string>design.urtica.openmoire</string>
  <key>CFBundleExecutable</key><string>urticaopenmoire</string>
  <key>CFBundleIconFile</key><string>urticaopenmoire</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleVersion</key><string>1</string>
</dict>
</plist>
PLIST
touch "$APP"
ln -sfn "$APP" "$HOME/Desktop/UrticaOpenMoire"
echo "Ferdig: UrticaOpenMoire ligger i Programmer (i hjemmemappen) og på skrivebordet."
echo "Færdig: UrticaOpenMoire ligger i Programmer (i hjemmemappen) og på skrivebordet."
echo "Done: UrticaOpenMoire is in Applications (in your home folder) and on the desktop."
