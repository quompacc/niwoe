"""Writes index.html (German) and en/index.html (English).

    python3 tools/build.py

The texts live here so that both languages keep the same structure. The
written HTML is committed; GitHub Pages serves it as it is, without a build
step. Only the standard library is used.
"""

import hashlib
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://quompacc.github.io/niwoe/"
GITHUB = "https://github.com/quompacc/niwoe-shell"
MESSWERTE = GITHUB + "/blob/main/docs/messwerte.md"

STROKE = ('fill="none" stroke="currentColor" stroke-width="1.8" '
          'stroke-linecap="round" stroke-linejoin="round"')

ICONS = {
    "pause": '<path d="M9 6v12M15 6v12"/>',
    "weiter": '<path d="M8 5.5v13l10-6.5z"/>',
    "code": '<path d="M8.5 7.5L4 12l4.5 4.5M15.5 7.5L20 12l-4.5 4.5M13.2 5.5l-2.4 13"/>',
    "karte": '<path d="M9 5l-5 2v12l5-2 6 2 5-2V5l-5 2z"/><path d="M9 5v12M15 7v12"/>',
    "sonne": '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
    "mond": '<path d="M19.5 14.5A7.5 7.5 0 0 1 9.5 4.5a7.5 7.5 0 1 0 10 10z"/>',
    "check": '<path d="M5.5 12.5l4 4 9-9.5"/>',
    "blitz": '<path d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/>',
    "schichten": '<path d="M12 4l8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4M4 16l8 4 8-4"/>',
    "schild": '<path d="M12 3.5l7 3v5c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9v-5z"/><path d="M9 12l2 2 4-4.5"/>',
    "kreis": '<circle cx="12" cy="12" r="7.5"/>',
    "halb": '<circle cx="12" cy="12" r="7.5"/><path d="M12 8v4.5l3 2"/>',
}


# The wordmark NIW + OE, drawn as in niwoe-shell/assets/brand
# (niwoe_schriftzug_*.svg, viewBox -12 -12 636 142, stroke 21, round ends).
# Its colours come from the CSS (--brand-text/-ring/-bar), so it follows the
# mode of the page.
WORDMARK = (
    '<path class="wm-t" d="M0 118V0L88 118V0"/><path class="wm-t" d="M150 118V0"/>'
    '<path class="wm-t" d="M212 0L252 118L287 30L322 118L362 0"/>'
    '<circle class="wm-r" cx="476" cy="59" r="59"/>'
    '<path class="wm-g" d="M546 0H612"/><path class="wm-t" d="M568 59H612"/>'
    '<path class="wm-t" d="M546 118H612"/>'
)


def wordmark(cls="wordmark"):
    """The wordmark as inline SVG; the link or text around it names it."""
    return (f'<svg class="{cls}" aria-hidden="true" focusable="false" viewBox="-12 -12 636 142" '
            f'fill="none" stroke-width="21" stroke-linecap="round" stroke-linejoin="round">'
            f'{WORDMARK}</svg>')


def icon(name, size=18, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} aria-hidden="true" focusable="false" width="{size}" height="{size}" '
            f'viewBox="0 0 24 24" {STROKE}>{ICONS[name]}</svg>')


# --- Texts -------------------------------------------------------------------
#
# Pictures: (file, alt text). The files are in assets/img as
# <name>-800/-1600.{avif,webp,jpg}; see BILDER.md for what each one shows.

DE = dict(
    lang="de", locale="de_DE", locale_other="en_GB",
    out="index.html", prefix="", other_href="en/", other_lang="en",
    title="NIWOE – ein ruhiger Desktop für Linux",
    description=("NIWOE ist eine eigene Desktop-Oberfläche in Rust auf dem Compositor niri, "
                 "gebaut auf Void Linux. Für Umsteiger von Windows und Mac. In Entwicklung, noch kein Download."),
    og_alt="Die Wortmarke NIWOE mit schmalem Laufbalken auf dunkelblauem Grund",
    skip="Zum Inhalt springen", main_id="inhalt",
    home_label="NIWOE, zum Seitenanfang",
    nav_label="Hauptnavigation", lang_label="Sprache und Modus",
    ids=dict(seq="ablauf", feat="funktionen", modes="modi", tech="technik", plan="fahrplan"),
    nav=["Funktionen", "Technik", "Fahrplan"],
    code="Quellcode", code_label="Quellcode auf GitHub",
    lang_here="DE", lang_other="EN", lang_other_label="English version",
    mode_to_light="Hellen Modus zeigen", mode_to_dark="Dunklen Modus zeigen",
    status="In Entwicklung · noch kein Download",
    h1="Ein ruhiger Desktop für Linux, aus einem Guss.",
    lead=("NIWOE ist eine eigene Oberfläche in Rust auf dem Compositor niri, gebaut auf Void Linux. "
          "Vom Start des Rechners über Dateien, Musik und Filme bis zur Sperre folgt alles einer Gestaltung."),
    btn_code="Quellcode auf GitHub", btn_plan="Fahrplan ansehen",
    note="Einen Download gibt es erst, wenn NIWOE einige Monate im täglichen Einsatz bestanden hat.",
    hero=("hub-dunkel",
          "NIWOE im dunklen Modus: die Suche im Hub mit Treffern aus Programmen und Store über dem Hintergrundbild"),
    hero2=("hub-kompakt-dunkel", "NIWOE im Aufbau Kompakt: Taskleiste unten, darüber der Hub mit Programmliste, angehefteten Programmen und zuletzt verwendeten Dateien"),
    layouts=("Schwebend", "Kompakt"), layouts_label="Aufbau im Bild", slide_stop="Bildwechsel anhalten", slide_go="Bildwechsel fortsetzen",
    hero_cap="Zwei Aufbauten, ein System: schwebende Leiste oben oder Taskleiste unten. Alle Bilder stammen aus der Test-VM.",
    who_id="fuer-wen", who_eyebrow="Für wen", who_h="Für alle, die von Windows oder Mac kommen",
    who_lead=("NIWOE richtet sich mit voller Absicht an Umsteiger. Es vereint zwei Welten in einer Oberfläche: "
              "den gewohnten Desktop und Fenster, die sich selbst ordnen."),
    who_points=[
        ("karte", "Vertrauter Desktop",
         "Taskleiste, Startmenü, Suche, angeheftete Programme und Einstellungen mit der Maus. So findet man sich schnell zurecht."),
        ("schichten", "Ordnung wie beim Tiling",
         "Neue Fenster legen sich nebeneinander, keines verdeckt das andere. Tastenkürzel helfen, sind aber keine Pflicht."),
        ("check", "Beides zugleich",
         "Lieber frei liegende Fenster? Ein Klick in den Einstellungen genügt. Eine Konfigurationsdatei muss niemand anfassen."),
    ],
    seq_eyebrow="Aus einem Guss", seq_h="Vom Einschalten bis zur Arbeitsfläche",
    seq_lead=("Start, Anmeldung und Arbeitsfläche teilen Grundfarbe, Schrift und Glas. "
              "Beim Übergang vom Startbild zur Anmeldung steht die Wortmarke erst an derselben Stelle und wandert dann nach oben."),
    seq=[
        ("boot", "Startbild: die Wortmarke NIWOE mit schmalem Laufbalken auf dunkelblauem Grund", "Start",
         "Dunkle Grundfarbe, die Wortmarke und ein schmaler Laufbalken. Keine Textausgaben; das Startmenü zeigt sich nur, wenn man es braucht."),
        ("login-dunkel", "Anmeldung: große Uhr, Datum und eine Glaskarte mit Passwortfeld", "Anmeldung",
         "Große Uhr, eine Glaskarte, das Passwortfeld. Aufbau und Maße wie beim Sperrbildschirm."),
        ("hub-dunkel-terminal", "Arbeitsfläche mit Leiste aus drei Inseln, Terminal und geöffnetem Hub", "Arbeitsfläche",
         "Im Aufbau „Schwebend“ drei Inseln als Leiste, darunter die Fenster. „Kompakt“ zeigt stattdessen eine schmale Taskleiste."),
    ],
    feat_eyebrow="Funktionen", feat_h="Was es schon gibt",
    feat_lead="Jede Funktion wird zuerst in der Test-VM geprüft. Seit Dezember 2026 läuft NIWOE auch täglich auf einem echten Rechner.",
    feats=[
        ("hub-hell", "Der Hub im hellen Modus neben einem Terminal: Suchtreffer aus Programmen und Store", "Hub",
         "Eine Zentrale für alles",
         "Super und Leertaste öffnen den Hub. Tippen sucht sofort in Programmen, offenen Fenstern, Einstellungen, Tastenkürzeln und im Store.",
         ["Programmnamen in der Sprache des Systems", "Offene Fenster mit ihrem Arbeitsbereich",
          "Feste Angaben zum Gerät, ohne Live-Anzeigen"]),
        ("dateien-dunkel", "Dateimanager mit Bildern als Kacheln, offen ist das Rechtsklickmenü mit „Als Hintergrundbild einstellen“", "Dateimanager",
         "Dateien, Netz und Archive",
         "Ein eigener Dateimanager ohne Titelleiste und Menüzeile. In Ruhe sind nur Orte, Pfad und Dateien zu sehen, die Knöpfe kommen mit dem Mauszeiger.",
         ["Findet Freigaben im Heimnetz von selbst", "Packt und entpackt zip, 7z und tar.gz, zip und 7z auch mit Passwort",
          "Rechtsklick zeigt, was zur Datei passt"]),
        ("musik-dunkel", "Musiksammlung: ein Album mit vier Titeln, rechts die Liste der nächsten Titel, unten die Wiedergabe", "Musik",
         "Die eigene Musiksammlung",
         "Alben, Künstler und Titel aus dem Musikordner, dazu Wiedergabelisten. Die Medientasten der Tastatur steuern die Wiedergabe.",
         ["Suche in der ganzen Sammlung", "Eigene Wiedergabelisten", "Als Nächstes auf einen Blick"]),
        ("film-dunkel", "Medienspieler über dem Dateimanager: ein Film mit schmaler Steuerleiste", "Filme und Bilder",
         "Das Bild im Mittelpunkt",
         "Medienspieler und Bildvorschau zeigen nur den Inhalt. Die Bedienung erscheint, wenn man sie braucht. Unter dem Spieler arbeitet mpv.",
         ["Öffnet per Doppelklick aus dem Dateimanager", "Merkt sich, wo der Film aufgehört hat", "Blättern durch alle Bilder im Ordner"]),
        ("kompakt-dunkel", "Aufbau Kompakt: zwei Fenster nebeneinander über die ganze Fläche, unten die Taskleiste mit Symbolen der Arbeitsflächen", "Aufbau und Arbeitsflächen",
         "Schwebend oder kompakt",
         "„Schwebend“ ist rund und luftig. „Kompakt“ gibt den Platz den Fenstern: ohne Abstände, mit Taskleiste und einem Symbol je Arbeitsfläche.",
         ["Arbeitsflächen nach Thema, etwa Internet oder Medien", "Programme starten auf ihrer Fläche",
          "Der zweite Bildschirm erweitert oder spiegelt"]),
        ("store-dunkel", "Der Store im Hub: Kategorien links, empfohlene und beliebte Programme mit Knopf zum Installieren", "Store",
         "Programme finden und installieren",
         "Der Store ist Teil des Hubs. Die Programme sind auf Deutsch beschrieben, nach Kategorien geordnet und kommen von Void oder aus dem eigenen Repo. Was dort fehlt, ergänzt Flathub.",
         ["Installieren und Entfernen mit Passwort", "Zeigt bei Flathub, worauf ein Programm zugreifen darf",
          "Vor jeder Änderung ein Snapshot (mit Btrfs)"]),
        ("dateidialog-dunkel", "Dateidialog zum Öffnen eines Bildes: Suchtreffer in der Mitte, Vorschau und Angaben rechts", "Dateidialog",
         "Öffnen, Speichern, „Öffnen mit“",
         "Ein eigener Dateidialog in derselben Gestaltung. Programme, die nach dem Dialog des Systems fragen, bekommen ihn automatisch.",
         ["Suche beim Tippen", "Vorschau für Bilder und Texte", "Standardprogramm je Dateityp"]),
        ("snapshots-dunkel", "Einstellungen, Seite Wiederherstellung: drei Snapshots mit Datum und Knopf zum Zurückkehren", "Wiederherstellung",
         "Ein Weg zurück",
         "Geht eine Änderung schief, stellt NIWOE den Stand davor wieder her: aus den Einstellungen oder, wenn nichts mehr startet, aus dem Startmenü.",
         ["Die letzten fünf Snapshots bleiben", "Eigene Dateien bleiben unberührt", "Braucht Btrfs, wie vom Installer eingerichtet"]),
        ("einstellungen-hell", "Einstellungen als breite Glaskarte, Seite Anzeige", "Einstellungen",
         "Einstellungen, die wirken",
         "Die Einstellungen sind Seiten des Hubs. Links die Bereiche in Gruppen, rechts die Seite. Esc führt zurück.",
         ["Mehrere Monitore anordnen, auch in 4K", "Standardprogramme für Dateitypen",
          "Arbeitsbereiche mit festen Programmen"]),
        ("bildschirmfoto-dunkel", "Bildschirmfoto-Werkzeug: gewählter Bereich mit Griffen und Glasleiste unten",
         "Bildschirmfoto", "Bildschirmfoto und Video",
         "Druck friert den Bildschirm ein. Bereich, Bildschirm oder Fenster wählen, Foto oder Video, mit oder ohne Zeiger.",
         ["Jede Wahl mit eigener Taste", "Video mit Ton vom Systemausgang",
          "Danach eine Meldung mit Öffnen und Ordner"]),
        ("terminal-dunkel", "Zwei Terminalfenster aus Glas über dem dunklen Hintergrundbild", "Terminal",
         "Das Terminal als Glas",
         "kitty trägt dasselbe Glas wie Hub und Karten. Das inaktive Fenster wird durchscheinender, die Schrift bleibt lesbar.",
         ["Farben aus dem Design der Shell", "Kontrast in beiden Modi nachgemessen",
          "Andere Programme bleiben deckend"]),
        ("sperre-hell", "Sperrbildschirm im hellen Modus mit Uhr, Datum und Glaskarte", "Sperre",
         "Sperre und Anmeldung",
         "Beide teilen Hintergrund, Glas, Karte und Uhr. Die Sperre wacht einmal pro Minute für die Uhr auf und schläft sonst.",
         ["Eigenes Hintergrundbild, stark weichgezeichnet", "Hinweis bei Feststelltaste",
          "Folgt dem Modus des Benutzers"]),
    ],
    modes_eyebrow="Hell und dunkel", modes_h="Eine Gestaltung, zwei Modi",
    modes_lead=("Kaltes Blau, Glas und genau ein Akzent. Beide Modi sind gleichwertig und werden gleich gründlich geprüft. "
                "GTK- und Qt-Programme bekommen dieselben Farben."),
    modes_hint="Der Schalter oben rechts zeigt diese Seite im anderen Modus.",
    mode_l="Hell", mode_d="Dunkel",
    mode_l_alt="Dieselbe Szene im hellen Modus: Terminal und Hub",
    mode_d_alt="Dieselbe Szene im dunklen Modus: Terminal und Hub",
    tech_eyebrow="Technik", tech_h="Grundsätze",
    tech_lead="Schlank heißt hier: nur zeichnen, wenn sich etwas ändert, und nichts behalten, was nicht gebraucht wird.",
    principles=[
        ("blitz", "Ereignisgesteuert", "Kein Abfragen im Takt. Im Leerlauf wird nichts neu gezeichnet."),
        ("schichten", "Getrennte Prozesse",
         "Leiste, Sperre, Anmeldung und Werkzeuge laufen getrennt. Ein Absturz der Shell schließt keine Fenster."),
        ("schild", "Ohne Sonderrechte",
         "Die Shell läuft als normaler Benutzer. Privilegiertes geht nur über polkit oder kleine, eng begrenzte Helfer."),
        ("code", "Rust, niri, Void Linux",
         "In Rust geschrieben. Fenster verwaltet niri, unverändert aus den Void-Paketen. "
         "Pakete kommen aus den Void-Repos und einem eigenen, signierten Repo; nur was dort fehlt, von Flathub."),
    ],
    void_eyebrow="Unterbau", void_h="Warum Void Linux",
    void_lead="NIWOE soll ein System sein, das man überblickt: wenige Teile, jedes mit klarer Aufgabe. Void passt zu dieser Absicht.",
    void_points=[
        ("blitz", "runit statt systemd",
         "Dienste sind kleine Skripte in einem Ordner. Der Start ist schnell und bleibt nachvollziehbar."),
        ("kreis", "Eigenständig",
         "Void ist kein Ableger einer anderen Distribution. Freiwillige pflegen es, ohne Firma dahinter."),
        ("halb", "Rollend, aber ruhig",
         "Aktuelle Software ohne große Versionssprünge. Pakete werden vor der Freigabe gebaut und geprüft."),
        ("schild", "XBPS mit Signaturen",
         "Ein schneller Paketmanager, der jedes Paket gegen einen Schlüssel prüft. Das eigene Repo von NIWOE nutzt dasselbe Verfahren."),
        ("schichten", "Schlanke Basis",
         "Die Grundinstallation ist klein. Es läuft nur, was eingerichtet wurde."),
        ("code", "niri ist dabei",
         "Der Compositor kommt unverändert aus den offiziellen Paketen. Kein Fork, keine fremden Quellen."),
    ],
    stats_h="In der Test-VM gemessen",
    stats=[
        ("< 0,02 %", "CPU der Shell im Leerlauf", "60 s, sieben Fenster offen"),
        ("35 MB", "Speicher der Shell (RSS)", "in Full HD, in 4K 68 MB"),
        ("7 von 7", "Fenster bleiben", "wenn die Shell hart beendet wird (kill -9)"),
        ("8,7 s", "Kaltstart bis Anmeldung", "Festplatte verschlüsselt, ohne das Tippen des Passworts"),
    ],
    stats_note=("Gemessen am 25.12.2026 mit Version 0.21 in der Test-VM, nicht auf echter Hardware; der Kaltstart mit "
                "der Firmware der VM. Werte und Verfahren stehen in {link}."),
    plan_eyebrow="Fahrplan", plan_h="Wo NIWOE steht",
    plan_lead="Die Reihenfolge ist festgelegt. Termine gibt es keine.",
    cols=[
        ("done", "check", "Erledigt", [
            "Shell läuft unter niri, ohne eigenen Compositor",
            "Leiste, Hub und Einstellungen im neuen Design",
            "Sperre, Anmeldung und Startbild",
            "Bildschirmfoto und Bildschirmvideo",
            "Prüfung von Sicherheit und Stabilität",
            "Abnahme mit Browser, Dateiverwaltung, GTK- und Qt-Programmen",
            "Eigene Marke in Startbild, Anmeldung, Leiste und Hintergrundbild",
            "Store: Programme installieren direkt im Hub",
            "Eigener Dateimanager mit Netzfreigaben und Archiven, dazu der Dateidialog",
            "Musik, Filme und Bildvorschau aus eigener Hand",
            "Aktualisierungen mit Snapshot davor und Rückkehr über Einstellungen oder Startmenü",
            "Eigene, signierte Paketquelle, öffentlich auf GitHub",
            "Scharfe Darstellung in 4K, zweiter Bildschirm erweitert oder spiegelt",
            "Aufbau „Kompakt“ mit Taskleiste und Arbeitsflächen nach Thema",
            "Grafischer Installer für das ganze System",
        ]),
        ("doing", "halb", "In Arbeit", [
            ("Alltag auf echter Hardware",
             "Läuft seit Dezember 2026 täglich auf einem echten Rechner, installiert mit dem eigenen Installer. Was dabei auffällt, wird laufend behoben"),
            ("Geräte im Dateimanager", "iPhone, Android und Kameras sind eingebaut, aber noch nicht mit echten Geräten geprüft"),
        ]),
        ("planned", "kreis", "Geplant", [
            "Weitere Sprachen für Oberfläche und Installer, zuerst Englisch",
            "Veröffentlichung nach einigen Monaten im Alltag",
        ]),
    ],
    foot_text=("NIWOE ist freie Software unter der GPL-3.0-or-later. Kein Download vor der Freigabe. "
               "Bildschirmfotos aus der Test-VM."),
    foot_font="Schrift: Inter (SIL Open Font License)",
)

EN = dict(
    lang="en", locale="en_GB", locale_other="de_DE",
    out="en/index.html", prefix="../", other_href="../", other_lang="de",
    title="NIWOE – a calm Linux desktop",
    description=("NIWOE is its own desktop shell, written in Rust on the niri compositor and Void Linux. "
                 "Made for people coming from Windows and Mac. In development, no download yet."),
    og_alt="The NIWOE wordmark with a slim progress bar on dark blue",
    skip="Skip to content", main_id="content",
    home_label="NIWOE, back to top",
    nav_label="Main navigation", lang_label="Language and mode",
    ids=dict(seq="sequence", feat="features", modes="modes", tech="technology", plan="roadmap"),
    nav=["Features", "Technology", "Roadmap"],
    code="Source", code_label="Source code on GitHub",
    lang_here="EN", lang_other="DE", lang_other_label="Deutsche Fassung",
    mode_to_light="Show light mode", mode_to_dark="Show dark mode",
    status="In development · no download yet",
    h1="A calm Linux desktop, designed as one piece.",
    lead=("NIWOE is its own desktop shell, written in Rust and running on the niri compositor on top of Void Linux. "
          "From power-on through files, music and films to the lock screen, everything follows one design."),
    btn_code="Source code on GitHub", btn_plan="See the roadmap",
    note="A download will follow once NIWOE has held up in daily use for a few months.",
    hero=("hub-dunkel", "NIWOE in the Floating layout: islands at the top, searching in the Hub with results from apps and the store"),
    hero2=("hub-kompakt-dunkel", "NIWOE in the Compact layout: taskbar at the bottom, above it the Hub with the list of apps, pinned apps and recent files"),
    layouts=("Floating", "Compact"), layouts_label="Layout in the picture", slide_stop="Stop changing pictures", slide_go="Resume changing pictures",
    hero_cap="Two layouts, one system: a floating bar at the top or a taskbar at the bottom. All pictures are taken in the test VM.",
    who_id="who-its-for", who_eyebrow="Who it is for", who_h="For everyone coming from Windows or Mac",
    who_lead=("NIWOE is deliberately made for people who switch. It brings two worlds together in one shell: "
              "the desktop you know and windows that arrange themselves."),
    who_points=[
        ("karte", "A familiar desktop",
         "Taskbar, start menu, search, pinned apps and settings you can click. So you find your way around quickly."),
        ("schichten", "Order, as in tiling",
         "New windows line up side by side and none covers another. Keyboard shortcuts help, but you never need them."),
        ("check", "Both at once",
         "Prefer windows that lie freely? One click in the settings is enough. Nobody has to touch a configuration file."),
    ],
    seq_eyebrow="One piece", seq_h="From power-on to your desktop",
    seq_lead=("Boot, sign-in and desktop share one base colour, one typeface and the same glass. "
              "When the boot screen hands over to sign-in, the wordmark first stays exactly where it is, then moves up."),
    seq=[
        ("boot", "Boot screen: the NIWOE wordmark with a slim progress bar on dark blue", "Boot",
         "A dark base colour, the wordmark and a slim progress bar. No scrolling text; the boot menu only shows up when you need it."),
        ("login-dunkel", "Sign-in: a large clock, the date and a glass card with a password field", "Sign-in",
         "A large clock, one glass card, the password field. Same layout and sizes as the lock screen."),
        ("hub-dunkel-terminal", "Desktop with a bar of three islands, a terminal and the open Hub", "Desktop",
         "In the “Floating” layout the bar is three islands above your windows. “Compact” shows a slim taskbar instead."),
    ],
    feat_eyebrow="Features", feat_h="What already works",
    feat_lead="Every feature is checked in the test VM first. Since December 2026 NIWOE has also been in daily use on a real computer.",
    feats=[
        ("hub-hell", "The Hub in light mode next to a terminal: results from apps and the store", "Hub",
         "One place for everything",
         "Super and Space open the Hub. Start typing to search apps, open windows, settings, keyboard shortcuts and the store.",
         ["App names in your system language", "Open windows with their workspace",
          "Fixed device details, no live meters"]),
        ("dateien-dunkel", "File manager showing pictures as tiles, with the context menu open", "File manager",
         "Files, network and archives",
         "Our own file manager, without a title bar or menu bar. At rest you see only places, path and files; the buttons appear with the pointer.",
         ["Finds shares on your home network by itself", "Packs and unpacks zip, 7z and tar.gz, zip and 7z with a password too",
          "Right-click shows what fits the file"]),
        ("musik-dunkel", "Music collection: an album with four tracks, the queue on the right, playback controls below", "Music",
         "Your own music collection",
         "Albums, artists and tracks from your music folder, plus playlists. The media keys on your keyboard control playback.",
         ["Search the whole collection", "Your own playlists", "What comes next at a glance"]),
        ("film-dunkel", "Media player above the file manager: a film with a slim control bar", "Films and pictures",
         "The picture comes first",
         "Media player and picture preview show just the content. Controls appear when you need them. mpv does the work underneath the player.",
         ["Opens with a double-click in the file manager", "Remembers where a film stopped", "Browse all pictures in the folder"]),
        ("kompakt-dunkel", "Compact layout: two windows side by side filling the screen, a taskbar with workspace symbols below", "Layout and workspaces",
         "Floating or compact",
         "“Floating” is round and airy. “Compact” gives the space to your windows: no gaps, a taskbar and one symbol per workspace.",
         ["Workspaces by topic, such as internet or media", "Apps start on their workspace",
          "A second monitor extends or mirrors"]),
        ("store-dunkel", "The store inside the Hub: categories on the left, recommended and popular apps with install buttons", "Store",
         "Find and install apps",
         "The store is part of the Hub. Apps are described in German, sorted by category and come from Void or our own repository. Flathub adds what is missing there.",
         ["Installing and removing asks for your password", "Shows what a Flathub app may access",
          "A snapshot before every change (with Btrfs)"]),
        ("dateidialog-dunkel", "File dialog for opening a picture: search results in the middle, preview and details on the right", "File dialog",
         "Open, save, “Open with”",
         "Our own file dialog in the same design. Apps that ask for the system dialog get it automatically.",
         ["Search as you type", "Preview for pictures and text", "A default app for each file type"]),
        ("snapshots-dunkel", "Settings, recovery page: three snapshots with their date and a button to return", "Recovery",
         "A way back",
         "If a change goes wrong, NIWOE restores the state before it: from the settings or, if nothing starts any more, from the boot menu.",
         ["The last five snapshots are kept", "Your own files stay untouched", "Needs Btrfs, as set up by the installer"]),
        ("einstellungen-hell", "Settings as a wide glass card, Display page", "Settings",
         "Settings that take effect",
         "Settings are pages of the Hub: sections grouped on the left, the page on the right. Esc takes you back.",
         ["Arrange several monitors, 4K included", "Default apps for file types", "Workspaces with assigned apps"]),
        ("bildschirmfoto-dunkel", "Screenshot tool: a selected area with handles and a glass toolbar", "Screenshot",
         "Screenshots and screen recording",
         "Print Screen freezes the screen. Pick an area, a screen or a window, photo or video, with or without the pointer.",
         ["One key for every choice", "Video with system audio", "A notification with Open and Show folder"]),
        ("terminal-dunkel", "Two glass terminal windows over the dark wallpaper", "Terminal",
         "A terminal made of glass",
         "kitty uses the same glass as the Hub and cards. Inactive windows turn more see-through while text stays readable.",
         ["Colours taken from the shell design", "Contrast measured in both modes", "Other apps stay opaque"]),
        ("sperre-hell", "Lock screen in light mode with clock, date and glass card", "Lock screen",
         "Lock screen and sign-in",
         "Both share wallpaper, glass, card and clock. The lock screen wakes once a minute for the clock and sleeps otherwise.",
         ["Your own wallpaper, heavily blurred", "Caps Lock warning", "Follows each user's mode"]),
    ],
    modes_eyebrow="Light and dark", modes_h="One design, two modes",
    modes_lead=("Cool blue, glass and exactly one accent colour. Both modes are equal and tested just as thoroughly. "
                "GTK and Qt apps get the same colours."),
    modes_hint="The switch in the top right shows this page in the other mode.",
    mode_l="Light", mode_d="Dark",
    mode_l_alt="The same scene in light mode: terminal and Hub",
    mode_d_alt="The same scene in dark mode: terminal and Hub",
    tech_eyebrow="Technology", tech_h="Principles",
    tech_lead="Lean means: draw only when something changes, and keep nothing that is not needed.",
    principles=[
        ("blitz", "Event-driven", "No polling on a timer. When nothing happens, nothing is redrawn."),
        ("schichten", "Separate processes",
         "Bar, lock screen, sign-in and tools run on their own. If the shell crashes, your windows stay open."),
        ("schild", "No special privileges",
         "The shell runs as a normal user. Anything privileged goes through polkit or small, narrowly scoped helpers."),
        ("code", "Rust, niri, Void Linux",
         "Written in Rust. Windows are managed by niri, unmodified from the Void packages. "
         "Packages come from the Void repositories and one signed repository of our own; only what is missing there comes from Flathub."),
    ],
    void_eyebrow="Foundation", void_h="Why Void Linux",
    void_lead="NIWOE is meant to be a system you can keep in view: few parts, each with a clear job. Void fits that intent.",
    void_points=[
        ("blitz", "runit, not systemd",
         "Services are small scripts in a directory. Boot is fast and stays easy to follow."),
        ("kreis", "Independent",
         "Void is not derived from another distribution. Volunteers maintain it, with no company behind it."),
        ("halb", "Rolling, but calm",
         "Current software without big version jumps. Packages are built and checked before release."),
        ("schild", "XBPS with signatures",
         "A fast package manager that verifies every package against a key. NIWOE's own repository uses the same mechanism."),
        ("schichten", "Small base",
         "The base installation is small. Only what was set up is running."),
        ("code", "niri is included",
         "The compositor comes unmodified from the official packages. No fork, no third-party sources."),
    ],
    stats_h="Measured in the test VM",
    stats=[
        ("< 0.02 %", "Shell CPU at idle", "60 s, seven windows open"),
        ("35 MB", "Shell memory (RSS)", "in Full HD, 68 MB in 4K"),
        ("7 of 7", "windows stay open", "when the shell is killed hard (kill -9)"),
        ("8.7 s", "Cold boot to sign-in", "encrypted disk, not counting typing the password"),
    ],
    stats_note=("Measured on 25 December 2026 with version 0.21 in the test VM, not on real hardware; the cold boot "
                "includes the VM firmware. Values and method are in {link}."),
    plan_eyebrow="Roadmap", plan_h="Where NIWOE stands",
    plan_lead="The order is set. There are no dates.",
    cols=[
        ("done", "check", "Done", [
            "Shell runs on niri, no custom compositor",
            "Bar, Hub and settings in the new design",
            "Lock screen, sign-in and boot screen",
            "Screenshots and screen recording",
            "Security and stability review",
            "Tested with a browser, file manager, GTK and Qt apps",
            "Own brand on the boot screen, sign-in, bar and wallpaper",
            "Store: install apps right from the Hub",
            "Our own file manager with network shares and archives, plus the file dialog",
            "Music, films and picture preview, all our own",
            "Updates with a snapshot first, and a way back from the settings or the boot menu",
            "Our own signed package source, public on GitHub",
            "Sharp rendering in 4K, a second monitor extends or mirrors",
            "“Compact” layout with a taskbar and workspaces by topic",
            "Graphical installer for the whole system",
        ]),
        ("doing", "halb", "In progress", [
            ("Daily use on real hardware",
             "In daily use on a real computer since December 2026, set up with our own installer. Whatever turns up gets fixed along the way"),
            ("Devices in the file manager", "iPhone, Android and cameras are built in, but not yet tested with real devices"),
        ]),
        ("planned", "kreis", "Planned", [
            "More languages for the desktop and the installer, English first",
            "Release after a few months of daily use",
        ]),
    ],
    foot_text=("NIWOE is free software under the GPL-3.0-or-later. No download before release. "
               "Screenshots taken in the test VM."),
    foot_font="Typeface: Inter (SIL Open Font License)",
)


# --- Building blocks ---------------------------------------------------------

def e(s):
    return escape(s, quote=True)


def picture(p, name, alt, sizes, cls="shot", eager=False):
    """A screenshot as AVIF, WebP and JPEG, 800 and 1600 px wide."""
    base = f"{p}assets/img/{name}"

    def srcset(ext):
        return f"{base}-800.{ext} 800w, {base}-1600.{ext} 1600w"
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture>'
            f'<source type="image/avif" srcset="{srcset("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}">'
            f'<img class="{cls}" src="{base}-1600.jpg" srcset="{srcset("jpg")}" sizes="{sizes}" '
            f'width="1600" height="900" alt="{e(alt)}" {load} decoding="async">'
            f'</picture>')


def stamp(name):
    """Short content hash, so browsers never mix a new page with old styles."""
    return hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:10]


def head(t):
    p = t["prefix"]
    de_href, en_href = SITE, SITE + "en/"
    here = de_href if t["lang"] == "de" else en_href
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["description"])}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f4f6fa" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b0f17" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="de" href="{de_href}">
<link rel="alternate" hreflang="en" href="{en_href}">
<link rel="alternate" hreflang="x-default" href="{de_href}">
<link rel="icon" href="{p}assets/icons/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/icons/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}assets/icons/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/site.css?v={stamp("css/site.css")}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NIWOE">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["description"])}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{t["locale_other"]}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t["og_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<script>
/* Mode before the first paint: the stored choice wins over the system. */
(function (d) {{
	d.classList.add("js");
	try {{
		var m = localStorage.getItem("niwoe-mode");
		if (m === "light" || m === "dark") d.setAttribute("data-mode", m);
	}} catch (e) {{}}
}})(document.documentElement);
</script>
<script src="{p}assets/js/site.js?v={stamp("js/site.js")}" defer onerror="document.documentElement.classList.remove('js')"></script>
</head>"""


def header(t):
    ids = t["ids"]
    targets = [ids["feat"], ids["tech"], ids["plan"]]
    nav = "".join(f'<li><a class="pill" href="#{h}">{e(n)}</a></li>' for n, h in zip(t["nav"], targets))
    nav += (f'<li><a class="pill" href="{GITHUB}" aria-label="{e(t["code_label"])}">'
            f'{icon("code", 16)}{e(t["code"])}</a></li>')
    switch = (f'<button class="mode-switch" type="button" hidden '
              f'data-to-light="{e(t["mode_to_light"])}" data-to-dark="{e(t["mode_to_dark"])}" '
              f'aria-label="{e(t["mode_to_dark"])}">'
              f'{icon("sonne", 18, "icon-sun")}{icon("mond", 18, "icon-moon")}</button>')
    return (f'<header class="islands">'
            f'<a class="island island--mark" href="#start" aria-label="{e(t["home_label"])}">'
            f'{wordmark()}</a>'
            f'<nav class="island" aria-label="{e(t["nav_label"])}"><ul>{nav}</ul></nav>'
            f'<div class="island" role="group" aria-label="{e(t["lang_label"])}">'
            f'<span class="pill pill--current" aria-current="page"><abbr title="{"Deutsch" if t["lang"] == "de" else "English"}" '
            f'>{t["lang_here"]}</abbr></span>'
            f'<a class="pill pill--other" href="{t["other_href"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}" '
            f'title="{e(t["lang_other_label"])}">{t["lang_other"]}'
            f'<span class="visually-hidden"> – {e(t["lang_other_label"])}</span></a>'
            f'<span class="island__sep" aria-hidden="true"></span>{switch}</div>'
            f'</header>')


def section_head(eyebrow, h, lead, hid):
    return (f'<div class="section-head reveal"><p class="eyebrow">{e(eyebrow)}</p>'
            f'<h2 id="{hid}-h">{e(h)}</h2><p class="lead">{e(lead)}</p></div>')


def hero(t):
    p = t["prefix"]
    name, alt = t["hero"]
    sizes = "(min-width: 1200px) 1084px, calc(100vw - 60px)"
    choice = "".join(f'<button type="button" class="slide-choice" aria-pressed="{"false" if i else "true"}">{e(x)}</button>'
                     for i, x in enumerate(t["layouts"]))
    return (f'<section class="hero" aria-labelledby="start"><div class="wrap">'
            f'<div class="hero__text">'
            f'<p class="status"><span class="status__dot" aria-hidden="true"></span>{e(t["status"])}</p>'
            f'<h1 id="start">{e(t["h1"])}</h1>'
            f'<p class="hero__lead">{e(t["lead"])}</p>'
            f'<div class="hero__buttons">'
            f'<a class="button button--primary" href="{GITHUB}">{icon("code", 18)}{e(t["btn_code"])}</a>'
            f'<a class="button" href="#{t["ids"]["plan"]}">{icon("karte", 18)}{e(t["btn_plan"])}</a></div>'
            f'<p class="hero__note">{e(t["note"])}</p></div>'
            f'<figure class="hero__picture"><div class="hero__float"><div class="glass-frame">'
            f'<span class="run-bar" aria-hidden="true"></span>'
            f'<div class="slides">{picture(p, name, alt, sizes, eager=True)}{picture(p, *t["hero2"], sizes)}</div>'
            f'</div></div>'
            f'<div class="slide-bar" role="group" aria-label="{e(t["layouts_label"])}" hidden>{choice}'
            f'<button type="button" class="slide-stop" data-stop="{e(t["slide_stop"])}" data-go="{e(t["slide_go"])}">'
            f'{icon("pause", 16, "icon-pause")}{icon("weiter", 16, "icon-go")}</button></div>'
            f'<figcaption class="hero__caption">{e(t["hero_cap"])}</figcaption></figure>'
            f'</div></section>')


def who(t):
    tiles = "".join(
        f'<div class="tile reveal" style="--delay: {0.06 * i:.2f}s"><span class="tile__icon">{icon(ic, 20)}</span>'
        f'<h3>{e(h)}</h3><p>{e(x)}</p></div>'
        for i, (ic, h, x) in enumerate(t["who_points"]))
    return (f'<section id="{t["who_id"]}" class="section" aria-labelledby="{t["who_id"]}-h"><div class="wrap">'
            f'{section_head(t["who_eyebrow"], t["who_h"], t["who_lead"], t["who_id"])}'
            f'<div class="tiles tiles--three">{tiles}</div></div></section>')


def sequence(t):
    p = t["prefix"]
    hid = t["ids"]["seq"]
    steps = ""
    for i, (name, alt, title, text) in enumerate(t["seq"], 1):
        steps += (f'<li class="step reveal" style="--delay: {0.1 * (i - 1):.1f}s">'
                  f'{picture(p, name, alt, "(min-width: 1200px) 360px, (min-width: 700px) 46vw, calc(100vw - 40px)")}'
                  f'<div class="step__body"><span class="step__num" aria-hidden="true">{i}</span>'
                  f'<div><h3>{e(title)}</h3><p>{e(text)}</p></div></div></li>')
    return (f'<section id="{hid}" class="section section--flush-top" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["seq_eyebrow"], t["seq_h"], t["seq_lead"], hid)}'
            f'<ol class="steps">{steps}</ol></div></section>')


def features(t):
    p = t["prefix"]
    hid = t["ids"]["feat"]
    rows = ""
    for i, (name, alt, label, h, text, points) in enumerate(t["feats"]):
        lis = "".join(f'<li>{icon("check", 18)}<span>{e(x)}</span></li>' for x in points)
        flip = " feature--flip" if i % 2 else ""
        rows += (f'<article class="feature{flip} reveal">'
                 f'<div class="feature__picture"><div class="glass-frame">'
                 f'{picture(p, name, alt, "(min-width: 1200px) 540px, (min-width: 860px) 46vw, calc(100vw - 60px)")}'
                 f'</div></div>'
                 f'<div class="feature__text"><p class="eyebrow">{e(label)}</p><h3>{e(h)}</h3>'
                 f'<p>{e(text)}</p><ul class="checks">{lis}</ul></div></article>')
    return (f'<section id="{hid}" class="section section--surface" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["feat_eyebrow"], t["feat_h"], t["feat_lead"], hid)}'
            f'<div class="features">{rows}</div></div></section>')


def modes(t):
    p = t["prefix"]
    hid = t["ids"]["modes"]
    sizes = "(min-width: 1200px) 536px, (min-width: 800px) 46vw, calc(100vw - 40px)"

    def shot(name, alt, label, ico, delay):
        return (f'<figure class="mode-shot reveal" style="--delay: {delay}s">{picture(p, name, alt, sizes)}'
                f'<figcaption>{icon(ico, 16)}{e(label)}</figcaption></figure>')
    return (f'<section id="{hid}" class="section" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["modes_eyebrow"], t["modes_h"], t["modes_lead"], hid)}'
            f'<div class="modes">'
            f'{shot("hub-hell", t["mode_l_alt"], t["mode_l"], "sonne", 0)}'
            f'{shot("hub-dunkel-terminal", t["mode_d_alt"], t["mode_d"], "mond", 0.1)}</div>'
            f'<p class="modes__hint" hidden>{icon("sonne", 18, "icon-accent")}{e(t["modes_hint"])}</p>'
            f'</div></section>')


def tech(t):
    hid = t["ids"]["tech"]
    tiles = "".join(
        f'<div class="tile reveal" style="--delay: {0.06 * i:.2f}s"><span class="tile__icon">{icon(ic, 20)}</span>'
        f'<h3>{e(h)}</h3><p>{e(x)}</p></div>'
        for i, (ic, h, x) in enumerate(t["principles"]))
    stats = "".join(
        f'<div class="stat"><dt>{e(label)}</dt><dd class="stat__value">{e(v)}</dd>'
        f'<dd class="stat__detail">{e(detail)}</dd></div>'
        for v, label, detail in t["stats"])
    note = e(t["stats_note"]).replace("{link}", f'<a href="{MESSWERTE}">docs/messwerte.md</a>')
    return (f'<section id="{hid}" class="section section--surface" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["tech_eyebrow"], t["tech_h"], t["tech_lead"], hid)}'
            f'<div class="tiles">{tiles}</div>'
            f'<div class="stats reveal"><h3>{e(t["stats_h"])}</h3><dl>{stats}</dl>'
            f'<p class="stats__note">{note}</p></div>'
            f'</div></section>')


def void(t):
    tiles = "".join(
        f'<div class="tile reveal" style="--delay: {0.06 * i:.2f}s"><span class="tile__icon">{icon(ic, 20)}</span>'
        f'<h3>{e(h)}</h3><p>{e(x)}</p></div>'
        for i, (ic, h, x) in enumerate(t["void_points"]))
    return (f'<section id="void" class="section" aria-labelledby="void-h"><div class="wrap">'
            f'{section_head(t["void_eyebrow"], t["void_h"], t["void_lead"], "void")}'
            f'<div class="tiles tiles--three">{tiles}</div></div></section>')


def roadmap(t):
    hid = t["ids"]["plan"]
    cols = ""
    for i, (kind, ico, head_, items) in enumerate(t["cols"]):
        lis = ""
        for item in items:
            text, detail = (item, None) if isinstance(item, str) else item
            more = f'<span class="column__detail">{e(detail)}</span>' if detail else ""
            lis += f'<li>{icon(ico, 18)}<span>{e(text)}{more}</span></li>'
        cols += (f'<div class="column column--{kind} reveal" style="--delay: {0.08 * i:.2f}s">'
                 f'<h3>{icon(ico, 20)}{e(head_)}<span class="column__count">{len(items)}</span></h3>'
                 f'<ul>{lis}</ul></div>')
    return (f'<section id="{hid}" class="section" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["plan_eyebrow"], t["plan_h"], t["plan_lead"], hid)}'
            f'<div class="roadmap">{cols}</div></div></section>')


def footer(t):
    p = t["prefix"]
    return (f'<footer class="footer"><div class="wrap">'
            f'<div class="footer__about">{wordmark("wordmark wordmark--small")}'
            f'<p>{e(t["foot_text"])}</p></div>'
            f'<ul class="footer__links">'
            f'<li><a href="{GITHUB}">{icon("code", 16)}github.com/quompacc/niwoe-shell</a></li>'
            f'<li><a href="{GITHUB}/blob/main/LICENSE">GPL-3.0-or-later</a></li>'
            f'<li><a href="{p}assets/fonts/OFL.txt">{e(t["foot_font"])}</a></li>'
            f'<li><a href="{t["other_href"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">'
            f'{e(t["lang_other_label"])}</a></li>'
            f'</ul></div></footer>')


def page(t):
    return (f'<!doctype html>\n<html lang="{t["lang"]}">\n{head(t)}\n<body>\n'
            f'<a class="skip-link" href="#{t["main_id"]}">{e(t["skip"])}</a>\n'
            f'{header(t)}\n'
            f'<main id="{t["main_id"]}" tabindex="-1">\n'
            f'{hero(t)}\n{who(t)}\n{sequence(t)}\n{features(t)}\n{modes(t)}\n{tech(t)}\n{void(t)}\n{roadmap(t)}\n'
            f'</main>\n{footer(t)}\n</body>\n</html>\n')


if __name__ == "__main__":
    for t in (DE, EN):
        out = ROOT / t["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(t), encoding="utf-8")
        print(out.relative_to(ROOT))
