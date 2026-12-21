# NIWOE – Homepage

Statische Startseite für [NIWOE](https://github.com/quompacc/niwoe-shell),
auf Deutsch (`index.html`) und Englisch (`en/index.html`). Reines HTML und
CSS mit einer kleinen Skriptdatei; kein Framework, kein Bauschritt beim
Ausliefern, keine fremden Server zur Laufzeit, keine Tracker, keine Cookies.

**Noch nicht veröffentlicht.** Die Seiten tragen `noindex`. Die Bilder
sind neu und ohne private Angaben, ihre alten Fassungen stecken aber noch in
der Git-Geschichte (siehe `BILDER.md` und die Checkliste unten).

## Aufbau

```
index.html            Deutsch (erzeugt aus tools/build.py)
en/index.html         Englisch (erzeugt aus tools/build.py)
404.html              eigene Fehlerseite, alles eingebettet
.nojekyll             GitHub Pages liefert die Dateien unverändert aus
assets/css/site.css   Gestaltung; Farben aus niwoe-tokens, hell und dunkel
assets/js/site.js     Modus-Schalter und Einblenden beim Scrollen
assets/fonts/         Inter 4.1 (variabel, lateinisch, 400–600) und OFL.txt
assets/img/           Bildschirmfotos in AVIF/WebP/JPEG, og.jpg
assets/icons/         Favicon (Zeichen OE als SVG, PNG) und Apple-Touch-Icon
tools/build.py        Texte beider Sprachen, schreibt die zwei Seiten
tools/images.sh       erzeugt die Bildformate aus den JPEG-Vorlagen
tools/og.html         Vorlage des Vorschaubilds og.jpg
BILDER.md             was jedes Bild zeigt und ob es neu aufgenommen werden muss
```

Texte ändern: in `tools/build.py`, danach `python3 tools/build.py` und die
beiden erzeugten Seiten mit committen. Nur Standardbibliothek von Python.

Alle Pfade sind relativ. Die Seite läuft unter einer eigenen Domain und
unter einem Unterpfad wie `https://quompacc.github.io/niwoe/`.
Ausnahme ist `404.html` (siehe Checkliste).

### Modus

Ohne Wahl folgt die Seite dem System (`prefers-color-scheme`). Der Schalter
oben rechts setzt `data-mode` auf `<html>` und merkt sich die Wahl in
`localStorage` (`niwoe-mode`); ein kleines Skript im `<head>` setzt sie vor
dem ersten Zeichnen, darum blitzt nichts auf. Ohne JavaScript ist der
Schalter ausgeblendet und die Seite im Systemmodus vollständig sichtbar.

### Bewegung

Einblenden beim Laden und Scrollen, schwebendes Bild oben, wandernder
Akzent-Balken (Zitat der Boot-Animation), pulsierender Statuspunkt. Mit
`prefers-reduced-motion: reduce` steht alles still. Ohne JavaScript wird
nichts versteckt.

Geprüft am 21.12.2026 (Chromium headless, Skripte per CSP gesperrt): ohne
JavaScript fordert die Seite alle neun Bilder an und zeigt alle Abschnitte.
Leere Bildrahmen in Bildschirmfotos ganzer Seiten aus Chromium headless
kommen mit und ohne JavaScript gleich vor und wechseln von Lauf zu Lauf:
Sie entstehen beim Aufnahmezeitpunkt (`loading="lazy"`, asynchrones
Dekodieren, Einblende-Animation des oberen Bilds), nicht in der Seite. Ist
Skript im Browser abgeschaltet, lädt er `loading="lazy"`-Bilder laut
HTML-Standard ohnehin sofort.

### Schrift

Inter 4.1 aus dem offiziellen Release
(`github.com/rsms/inter/releases/tag/v4.1`, `web/InterVariable.woff2`),
mit fontTools auf Latein (Latin-1 plus Satzzeichen, €, Pfeile) und die
Stärken 400–600 beschnitten: 45 KB. Lizenz: SIL Open Font License 1.1,
`assets/fonts/OFL.txt`.

## Lokal ansehen

```sh
python3 -m http.server 8000
# dann http://localhost:8000/ und http://localhost:8000/en/
```

Über `file://` funktionieren die Sprachlinks (`en/`, `../`) nicht, weil sie
auf Ordner zeigen; dafür den Server nehmen.

## Checkliste vor der Veröffentlichung

Erledigt am 21.12.2026 (Veröffentlichung unter
`https://quompacc.github.io/niwoe/`, Repo `quompacc/niwoe`): Geschichte neu
begonnen (die alten Bilder sind nicht mehr darin), `noindex` entfernt,
absolute Adressen (`canonical`, `og:url`, `og:image`, `hreflang`) über
`SITE` in `tools/build.py`, Links in `404.html` auf `/niwoe/`.

6. **Lizenz der Seite:** wie die Shell GPL-3.0-or-later für Code, Texte und
   Bilder (`LICENSE`); die Schrift Inter bleibt unter der SIL Open Font
   License (`assets/fonts/OFL.txt`). Erledigt.
7. Prüfen: Messwerte und Fahrplan gegen den aktuellen Stand in
   `niwoe-shell/docs/STAND.md` und `docs/messwerte.md`.

## GitHub Pages

Repo `quompacc/niwoe` (öffentlich), *Settings → Pages*: Quelle Branch
`main`, Ordner `/ (root)`. Adresse `https://quompacc.github.io/niwoe/`.
Für eine eigene Domain dort *Custom domain* eintragen (legt `CNAME` an),
*Enforce HTTPS* einschalten und `SITE` in `tools/build.py` sowie die Links
in `404.html` anpassen.
