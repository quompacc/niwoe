# Bilder der Seite

Alle Bildschirmfotos stammen aus einer Wegwerf-VM, Benutzer „Mara Beispiel“,
erfundene Daten. Im Repo liegt jedes Bild unter `assets/img/` als
`<name>-800` und `<name>-1600` in AVIF, WebP und JPEG; erzeugt mit
`tools/images.sh` aus den JPEG-Vorlagen (1600 × 900).

**Stand 31.12.2026:** alle Bilder außer `boot` und `installer-dunkel`
sind neu, aufgenommen in 4K bei 250 % mit Version 0.35.0 auf
Arch und den Korrekturen für 0.35.1 (Fensterzeichen und Farbfelder auf
scharfen Bildschirmen).

| Bild | Zeigt | Verwendet |
|---|---|---|
| `boot` | Startbild (21.12.2026) | Bildfolge Schritt 1 |
| `login-dunkel` | Anmeldung, Ausschnitt aus der Mitte | Bildfolge Schritt 2 |
| `hub-dunkel` | Aufbau „Schwebend“, Suche „dat“ | Bild oben |
| `hub-kompakt-dunkel` | Aufbau „Kompakt“, Startmenü | Bild oben im Wechsel; Bildfolge Schritt 3 |
| `fenster-hell` | Dateien und ein PDF, am Rand angelegt | Funktion „Kompositor“ |
| `kacheln-dunkel` | drei Fenster unter niri | Funktion „NIWOE mit niri“ |
| `suche-dunkel` | Suche „dat“ in „Kompakt“ | Funktion „Startmenü“ |
| `farbwelten` | dieselbe Szene in fünf Farbwelten, als Streifen zusammengesetzt | Funktion „Farbwelten“ |
| `dateien-dunkel` | GNOME-Dateien mit Bildern | Funktion „Dateien“ |
| `programme-dunkel` | Texteditor, Terminal, Taschenrechner | Funktion „Programme“ |
| `mail-dunkel`, `kalender-dunkel`, `kontakte-dunkel` | Ausschnitte aus den Aufnahmen des Films (01.01.2027, 0.38.1) | Funktionen „Mail“, „Kalender“, „Kontakte“ |
| `vorstellung-de`, `vorstellung-en` | Vorschaubilder des Films auf YouTube | Abschnitt „Film“, sobald `film` in `build.py` gesetzt ist |
| `vorschau-dunkel` | 3D-Modell in der Vorschau | Funktion „Vorschau“ |
| `passwoerter-dunkel` | Eintrag in der Beispieldatenbank | Funktion „Passwörter“ |
| `musik-dunkel` | Album in Wiedergabe | Funktion „Musik“ |
| `film-dunkel` | Medienspieler, eigener Film | Funktion „Filme“ |
| `kompakt-dunkel` | Live-Vorschau über der Leiste | Funktion „Aufbau“ |
| `wetter-dunkel` | Wetterkarte, Ort Hamburg | Funktion „Wetter“ |
| `store-dunkel` | Store „Entdecken“ | Funktion „Store“ |
| `snapshots-dunkel` | Einstellungen → Snapshots | Funktion „Wiederherstellung“ |
| `installer-dunkel` | erste Seite des Installers (30.12.2026) | Funktion „Installer“ |
| `einstellungen-dunkel` | Einstellungen → Aussehen | Funktion „Einstellungen“ |
| `bildschirmfoto-dunkel` | Bildschirmfoto-Werkzeug mit Bereich | Funktion „Bildschirmfoto“ |
| `sperre-hell` | Sperrbildschirm | Funktion „Sperre“ |
| `modus-hell`, `modus-dunkel` | Dateien und Seitenleiste, dieselbe Szene | Abschnitt Hell/Dunkel |

Weitere Bilder ohne private Angaben:

- `og.jpg` (1200 × 630): Vorschaubild für Open Graph, die neue Wortmarke
  über dem Laufbalken auf dunklem Grund, gezeichnet aus `tools/og.html`.
- `assets/icons/`: `favicon.svg` ist das Zeichen „OE“ in seiner
  16-px-Zeichnung (hell oder dunkel je nach Browser), `favicon-32.png` und
  `apple-touch-icon.png` (180 × 180, ohne Rundung) sind das App-Icon aus
  `niwoe-shell/assets/brand`.

## Neu aufnehmen

1. Wegwerf-VM aus der ISO, Benutzer „Mara Beispiel“, nur erfundene Dateien.
2. Szenen in 4K bei 250 % aufnehmen, auf 1600 × 900 verkleinern und als
   JPEG unter denselben Namen in einen Ordner legen.
3. `tools/images.sh <ordner>` ausführen, Seite lokal ansehen.
4. Alt-Texte in `tools/build.py` prüfen, dann `python3 tools/build.py`.
