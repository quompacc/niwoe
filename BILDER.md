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
| `hub-dunkel-terminal` | Arbeitsfläche dunkel: kitty (`ls`, `niri --version`, `uname -sr`) und Hub mit der Suche „dat“ | Bildfolge Schritt 3; Abschnitt Hell/Dunkel | ja |
| `hub-dunkel` | Hub dunkel mit der Suche „dat“ (Programme, Store) | Bild oben (beide Sprachen) | ja |
| `hub-kompakt-dunkel` | Hub in „Kompakt“ über der Taskleiste, Startansicht ohne Gerätedaten; Standbild aus `hub.mkv` (Vorstellungsfilm) | Bild oben im Wechsel mit `hub-dunkel` | ja |
| `hub-hell` | dieselbe Szene wie `hub-dunkel-terminal`, hell | Funktion „Hub“; Abschnitt Hell/Dunkel | ja |
| `einstellungen-hell` | Einstellungen hell, Seite „Anzeige“ | Funktion „Einstellungen“ | ja |
| `bildschirmfoto-dunkel` | Bildschirmfoto-Werkzeug: Bereich über dem Kompass, Glasleiste, kitty daneben | Funktion „Bildschirmfoto“ | ja |
| `terminal-dunkel` | zwei kitty-Fenster aus Glas (`ls` …, `cat /etc/os-release`) | Funktion „Terminal“ | ja |
| `sperre-hell` | Sperrbildschirm hell, Benutzer `demo` | Funktion „Sperre“ | ja |
| `store-dunkel` | Store „Entdecken“, dunkel | Funktion „Store“ | ja |
| `dateidialog-dunkel` | Dateidialog aus dem Bildbetrachter, Suche „leit“, Vorschau eines eigenen Bildes | Funktion „Dateidialog“ | ja |
| `snapshots-dunkel` | Einstellungen → Wiederherstellung mit drei Snapshots | Funktion „Wiederherstellung“ | ja |
| `dateien-dunkel` | Dateimanager mit Bildern und Rechtsklickmenü, Aufbau „Kompakt“ | Funktion „Dateimanager“ | ja |
| `musik-dunkel` | Musiksammlung mit Album und Warteliste, eigene Musik | Funktion „Musik“ | ja |
| `film-dunkel` | Medienspieler über dem Dateimanager, eigener Film | Funktion „Filme und Bilder“ | ja |
| `kompakt-dunkel` | zwei Fenster in „Kompakt“ mit Taskleiste | Funktion „Aufbau und Arbeitsflächen“ | ja |

Die drei Hub-Bilder sind vom 25.12.2026 (Version 0.21.0, Benutzer „Mara Beispiel“, 1920 × 1080).

Die letzten vier sind Standbilder der Filmaufnahmen vom 25.12.2026 (4K, Benutzer
„Mara Beispiel“, erfundene Dateien). `store-dunkel`, `dateidialog-dunkel` und
`snapshots-dunkel` stammen vom 22.12.2026 aus den 4K-Aufnahmen für den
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
