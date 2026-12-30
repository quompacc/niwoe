# Bilder der Seite

Alle Bildschirmfotos stammen aus der Test-VM (1920 × 1080, verkleinert auf
1600 × 900). Im Repo liegt jedes Bild unter `assets/img/` als
`<name>-800` und `<name>-1600` in AVIF, WebP und JPEG; erzeugt mit
`tools/images.sh` aus den JPEG-Vorlagen (1600 × 900).

**Stand 21.12.2026: die ersten neun Bilder sind neu und sauber.** Aufgenommen mit
einem vorübergehenden Benutzer `demo` (leerer Home-Ordner, nur die
Standardordner; Prompt `~ $` ohne Rechnernamen), mit der neuen Marke und den
neuen Hintergrundbildern. Der Hub ist in allen Bildern beim Suchen zu sehen,
weil seine Startansicht „Dieses Gerät“ den Prozessor des Wirtsrechners
zeigt (die VM reicht den Prozessor des Wirts durch). Der Benutzer `demo` ist
danach samt Home-Ordner gelöscht.

Die Git-Geschichte wurde vor der Veröffentlichung neu begonnen; frühere
Fassungen mit privaten Angaben sind nicht darin.

| Bild | Zeigt | Verwendet | Sauber? |
|---|---|---|---|
| `boot` | Startbild: neue Wortmarke mit Laufbalken auf dunklem Grund | Bildfolge Schritt 1 (beide Sprachen) | ja |
| `login-dunkel` | Anmeldung dunkel: Wortmarke oben, Uhr, Glaskarte mit Benutzer `demo` | Bildfolge Schritt 2 | ja |
| `hub-dunkel` | Hub dunkel mit der Suche „dat“ (Programme, Store) | Bild oben (beide Sprachen) | ja |
| `bildschirmfoto-dunkel` | Bildschirmfoto-Werkzeug: Bereich über dem Kompass, Glasleiste, kitty daneben | Funktion „Bildschirmfoto“ | ja |
| `sperre-hell` | Sperrbildschirm hell, Benutzer `demo` | Funktion „Sperre“ | ja |
| `dateidialog-dunkel` | Dateidialog aus dem Bildbetrachter, Suche „leit“, Vorschau eines eigenen Bildes | Funktion „Dateidialog“ | ja |
| `film-dunkel` | Medienspieler über dem Dateimanager, eigener Film | Funktion „Filme und Bilder“ | ja |
| `hub-kompakt-dunkel` | Startmenü in „Kompakt“ mit Programmliste | Bild oben im Wechsel; Bildfolge Schritt 3 | ja |
| `store-dunkel` | Store „Entdecken“ als eigenes Fenster | Funktion „Store“ | ja |
| `snapshots-dunkel` | Einstellungen → Snapshots | Funktion „Wiederherstellung“ | ja |
| `dateien-dunkel` | Dateimanager mit Bildern | Funktion „Dateimanager“ | ja |
| `musik-dunkel` | Musiksammlung mit Album | Funktion „Musik“ | ja |
| `kompakt-dunkel` | Dateimanager, Live-Vorschau über der Taskleiste | Funktion „Aufbau“ | ja |
| `fenster-hell` | zwei Fenster am Rand angelegt, eigener Kompositor | Funktion „Kompositor“ | ja |
| `kacheln-dunkel` | drei Fenster unter niri | Funktion „NIWOE mit niri“ | ja |
| `suche-dunkel` | Suche „dat“ im Startmenü | Funktion „Startmenü“ | ja |
| `vorschau-dunkel` | 3D-Modell in der Vorschau | Funktion „Vorschau“ | ja |
| `passwoerter-dunkel` | Eintrag in der Beispieldatenbank | Funktion „Passwörter“ | ja |
| `installer-dunkel` | erste Seite des Installers | Funktion „Installer“ | ja |
| `einstellungen-dunkel` | Einstellungen → Schreibtisch | Funktion „Einstellungen“ | ja |
| `vorstellung-de`, `vorstellung-en` | Vorschaubilder des Films auf YouTube | Abschnitt „Film“ | ja |
| `modus-hell` | Dateimanager und Seitenleiste, hell | Abschnitt Hell/Dunkel | ja |
| `modus-dunkel` | dieselbe Szene, dunkel | Abschnitt Hell/Dunkel | ja |

**Neu am 30.12.2026** (Version 0.30.0): die letzten 15 Bilder der Tabelle (ohne `vorstellung-…`), Standbilder der Filmaufnahmen in 4K aus einer
Wegwerf-VM, Benutzer „Mara Beispiel“, erfundene Daten. „Freigegeben“ in der Leiste kommt von der Aufnahme.
Nicht mehr verwendet: `hub-dunkel-terminal`, `hub-hell`, `einstellungen-hell`, `terminal-dunkel`.

Älter: Die drei Hub-Bilder sind vom 25.12.2026 (Version 0.21.0, Benutzer „Mara Beispiel“, 1920 × 1080).

`film-dunkel` ist ein Standbild der Filmaufnahmen vom 25.12.2026 (4K, Benutzer
„Mara Beispiel“, erfundene Dateien). `dateidialog-dunkel`
stammt vom 22.12.2026 aus den 4K-Aufnahmen für den
Vorstellungsfilm (Wegwerf-VM, Benutzer „Mara Beispiel“, erfundene Dateien).

Weitere Bilder ohne private Angaben:

- `og.jpg` (1200 × 630): Vorschaubild für Open Graph, die neue Wortmarke
  über dem Laufbalken auf dunklem Grund, gezeichnet aus `tools/og.html`.
- `assets/icons/`: `favicon.svg` ist das Zeichen „OE“ in seiner
  16-px-Zeichnung (hell oder dunkel je nach Browser), `favicon-32.png` und
  `apple-touch-icon.png` (180 × 180, ohne Rundung) sind das App-Icon aus
  `niwoe-shell/assets/brand`.

## Neu aufnehmen

1. In der VM einen Benutzer `demo` anlegen (Gruppen `audio`, `video`,
   `users`), Home-Ordner leer, `PS1='\w \$ '`, Modus und Leiste wie beim
   Hauptbenutzer, `~/.config/niri/local.kdl` für 1920 × 1080.
2. greetd lässt nur eine Sitzung je Instanz zu. Für eine zweite Sitzung,
   ohne den Hauptbenutzer abzumelden, eine zweite greetd-Instanz auf VT 7
   als runit-Dienst starten (nicht aus einer SSH-Sitzung, sonst legt
   elogind keine Sitzung an), danach wieder entfernen.
3. Dieselben Szenen in 1920 × 1080 über VNC aufnehmen, auf 1600 × 900
   verkleinern und als JPEG unter denselben Namen in einen Ordner legen.
4. `tools/images.sh <ordner>` ausführen, Seite lokal ansehen, committen.
5. Die Alt-Texte in `tools/build.py` prüfen, falls sich der Bildinhalt
   ändert, dann `python3 tools/build.py`.
6. Den Benutzer `demo` samt Home-Ordner löschen.
