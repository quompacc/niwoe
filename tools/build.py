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
KOMPOSITOR = "https://github.com/quompacc/niwoe-compositor"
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
    title="NIWOE – ein Linux aus einem Guss",
    description=("NIWOE ist ein Linux aus einem Guss: eigener Desktop, eigener Kompositor und eigene Programme in Rust, "
                 "auf Arch Linux. Für Umsteiger von Windows und Mac. In Entwicklung, noch kein Download."),
    og_alt="Die Wortmarke NIWOE mit schmalem Laufbalken auf dunkelblauem Grund",
    skip="Zum Inhalt springen", main_id="inhalt",
    home_label="NIWOE, zum Seitenanfang",
    nav_label="Hauptnavigation", lang_label="Sprache und Modus",
    ids=dict(seq="ablauf", feat="funktionen", modes="modi", tech="technik", base="unterbau", plan="fahrplan"),
    nav=["Funktionen", "Technik", "Fahrplan"],
    code="Quellcode", code_label="Quellcode auf GitHub",
    lang_here="DE", lang_other="EN", lang_other_label="English version",
    mode_to_light="Hellen Modus zeigen", mode_to_dark="Dunklen Modus zeigen",
    status="In Entwicklung · noch kein Download",
    h1="Noch ein Linux? Ja. Aus einem Guss.",
    lead=("Desktop, Kompositor und die wichtigsten Programme gehören bei NIWOE zusammen: gleiches Aussehen, gleiche Bedienung, "
          "einfach statt überladen. Neu in Rust geschrieben, auf der aktuellen Basis von Arch Linux."),
    btn_code="Quellcode auf GitHub", btn_plan="Fahrplan ansehen",
    note="Einen Download gibt es erst, wenn NIWOE einige Monate im täglichen Einsatz bestanden hat.",
    hero=("hub-dunkel",
          "NIWOE im dunklen Modus: Leiste oben, die Suche mit Treffern aus Programmen und Store über dem Hintergrundbild"),
    hero2=("hub-kompakt-dunkel", "NIWOE im Aufbau Kompakt: schwebende Leiste unten mit Wetter, Programmen und Uhr, darüber das Startmenü mit Suche, Programmliste und angehefteten Programmen"),
    # The address on YouTube; empty leaves button and section out.
    film="https://www.youtube.com/watch?v=Agn5TvQ4h8w", film_img="vorstellung-de", btn_film="Film ansehen",
    film_eyebrow="Film", film_h="NIWOE in drei Minuten",
    film_lead="Vom Einschalten bis zum Feierabend: Farbwelten, Kompositor, Mail, Kalender und die übrigen Programme. Aufgenommen im Januar 2027.",
    film_alt="Film auf YouTube ansehen: Was, wenn alles passt?", film_note="Öffnet YouTube, 3 Minuten, mit Musik, ohne Sprache.",
    layouts=("Schwebend", "Kompakt"), layouts_label="Aufbau im Bild", slide_stop="Bildwechsel anhalten", slide_go="Bildwechsel fortsetzen",
    hero_cap="Zwei Aufbauten, ein System: drei Inseln oben oder eine Leiste unten. Alle Bilder stammen aus der Test-VM.",
    who_id="fuer-wen", who_eyebrow="Für wen", who_h="Für alle, die von Windows oder Mac kommen",
    who_lead=("NIWOE richtet sich mit voller Absicht an Umsteiger. Es vereint zwei Welten in einer Oberfläche: "
              "den gewohnten Desktop und, wer es mag, Fenster, die sich selbst ordnen."),
    who_points=[
        ("karte", "Vertrauter Desktop",
         "Taskleiste, Startmenü, Suche, angeheftete Programme und Einstellungen mit der Maus. So findet man sich schnell zurecht."),
        ("schichten", "Fenster, wie man sie kennt",
         "Frei verschieben, am Rand anlegen, minimieren. Was mit der Tastatur geht, geht auch mit der Maus."),
        ("check", "Oder Tiling",
         "Fenster ordnen sich auf Wunsch nebeneinander: ein Klick in den Einstellungen. Wer ganz mit Tasten arbeitet, meldet sich mit niri an."),
    ],
    seq_eyebrow="Aus einem Guss", seq_h="Vom Einschalten bis zur Arbeitsfläche",
    seq_lead=("Start, Anmeldung und Arbeitsfläche teilen Grundfarbe, Schrift und Glas. "
              "Beim Übergang vom Startbild zur Anmeldung steht die Wortmarke erst an derselben Stelle und wandert dann nach oben."),
    seq=[
        ("boot", "Startbild: die Wortmarke NIWOE mit schmalem Laufbalken auf dunkelblauem Grund", "Start",
         "Dunkle Grundfarbe, die Wortmarke und ein schmaler Laufbalken. Keine Textausgaben; das Startmenü zeigt sich nur, wenn man es braucht."),
        ("login-dunkel", "Anmeldung: große Uhr, Datum und eine Glaskarte mit Passwortfeld", "Anmeldung",
         "Große Uhr, eine Glaskarte, das Passwortfeld. Aufbau und Maße wie beim Sperrbildschirm."),
        ("hub-kompakt-dunkel", "Arbeitsfläche im Aufbau Kompakt mit geöffnetem Startmenü", "Arbeitsfläche",
         "„Kompakt“ hat eine Leiste unten mit den Programmen in der Mitte, „Schwebend“ drei Inseln oben. Umschalten geht jederzeit in den Einstellungen."),
    ],
    feat_eyebrow="Funktionen", feat_h="Was es schon gibt",
    feat_lead="Jede Funktion wird zuerst in der Test-VM geprüft. Seit Dezember 2026 läuft NIWOE auch täglich auf einem echten Rechner.",
    feats=[
        ("fenster-hell", "Heller Modus: Dateien und ein PDF liegen nebeneinander und füllen den Bildschirm", "Kompositor",
         "Der eigene Kompositor",
         "Er zeichnet die Fenster und ordnet sie. Fenster lassen sich frei mit der Maus bewegen und legen sich am Rand an. Zieht man eines größer, gibt der Nachbar nach.",
         ["In Rust, für diesen Desktop geschrieben", "Kein Fenster wandert wegen eines anderen", "Jeder Bildschirm mit eigener Skalierung"]),
        ("kacheln-dunkel", "Drei Fenster unter niri: links Dateien über einem Terminal, rechts die Musiksammlung", "NIWOE mit niri",
         "Lieber Tiling?",
         "Beim Anmelden lässt sich „NIWOE mit niri“ wählen. Dann ordnen sich die Fenster selbst, nebeneinander oder gestapelt, mit derselben Leiste und denselben Programmen.",
         ["Wahl für jeden Benutzer gemerkt", "Alles mit der Tastatur", "Springt ein, falls der eigene Kompositor nicht startet"]),
        ("suche-dunkel", "Startmenü mit der Eingabe „dat“: Treffer aus Programmen, Store und Einstellungen", "Startmenü",
         "Lostippen genügt",
         "Das Startmenü sucht sofort in Programmen, offenen Fenstern, Einstellungen, Tastenkürzeln und im Store. Es öffnet mit einem Klick oder mit Super und Leertaste.",
         ["Programmnamen in der Sprache des Systems", "Angeheftete Programme", "Was fehlt, lässt sich gleich installieren"]),
        ("farbwelten", "Dieselbe Arbeitsfläche in fünf schrägen Streifen: blau, braun, violett, grün und rot", "Farbwelten",
         "Fünf Farbwelten, hell und dunkel",
         "NIWOE, Mokka, Tokyo Night, Wald und Abendrot. Ein Klick färbt Leiste, Fenster, Programme und Hintergrundbild passend zueinander.",
         ["Jede in Hell und Dunkel", "Gilt auch für GTK- und Qt-Programme", "Eigenes Hintergrundbild bleibt möglich"]),
        ("dateien-dunkel", "Dateien von GNOME in den Farben von NIWOE: Bilder als Kacheln, links die Orte", "Dateien",
         "Dateien, Netz und Archive",
         "Für Dateien nutzt NIWOE das Programm von GNOME, in unseren Farben und mit unseren Fensterknöpfen. Auch die Dialoge zum Öffnen und Speichern kommen von dort.",
         ["Freigaben im Netz, Handys und Kameras", "Packt und entpackt Archive", "„Öffnen mit“ schlägt auch Programme aus dem Store vor"]),
        ("programme-dunkel", "Texteditor, Terminal und Taschenrechner nebeneinander, alle in denselben dunkelblauen Farben", "Programme",
         "Bewährtes, passend gemacht",
         "Terminal, Texteditor, Taschenrechner und Ressourcen gibt es schon in gut. NIWOE nimmt sie, statt sie nachzubauen, und gibt ihnen die eigenen Farben und Fensterknöpfe.",
         ["Terminal und Texteditor folgen der Farbwelt sofort", "Pflege und Updates kommen von den Projekten selbst", "Wenige Programme, jedes mit klarer Aufgabe"]),
        ("mail-dunkel", "Mail: links die Ordner, in der Mitte der Posteingang, rechts eine gestaltete Nachricht mit Bild", "Mail",
         "Das eigene Mailprogramm",
         "Ordner, Liste und Nachricht nebeneinander. Gestaltete Mails sehen aus wie gedacht, Bilder aus dem Netz kommen erst auf Knopfdruck.",
         ["Mehrere Konten über IMAP", "Antworten, Weiterleiten, Anhänge", "Kalender und Kontakte im selben Fenster"]),
        ("kalender-dunkel", "Kalender in der Wochenansicht mit farbigen Terminen, links ein kleiner Monat und drei Kalender", "Kalender",
         "Termine gleich neben der Mail",
         "Tag, Woche, Monat oder Jahr. Termine lassen sich eintragen, ändern und wiederholen, jeder Kalender hat seine Farbe.",
         ["Verbindet sich über CalDAV, zum Beispiel mit iCloud; Google geht noch nicht", "Mehrere Kalender übereinander", "Rechnet fremde Zeitzonen um"]),
        ("kontakte-dunkel", "Kontakte: Liste mit Bildern, rechts ein Kontakt mit Adressen, Telefon, Geburtstag und Notiz", "Kontakte",
         "Wer ist wer",
         "Bild, Adressen, Telefon, Geburtstag und Notiz auf einen Blick. Vorerst nur zum Ansehen, geändert wird noch beim Anbieter.",
         ["Verbindet sich über CardDAV, zum Beispiel mit iCloud", "Suche in allen Kontakten", "Ein Klick schreibt eine Mail"]),
        ("vorschau-dunkel", "Vorschau eines 3D-Modells, einer Vase, über dem Fenster „Dateien“", "Vorschau",
         "Eine Vorschau für alles",
         "Doppelklick, und die Datei ist da: Bilder, Texte, Markdown, PDF, Word- und Excel-Dateien und 3D-Modelle. Texte lassen sich gleich bearbeiten.",
         ["PDF lesen, durchsuchen, drucken", "3D-Modelle mit der Maus drehen", "Word und Excel nur zum Ansehen"]),
        ("passwoerter-dunkel", "Passwortmanager: ein Eintrag mit Benutzername, verdecktem Passwort, Einmalcode und weiteren Passwörtern", "Passwörter",
         "Der eigene Passwortmanager",
         "Er öffnet KeePass-Datenbanken und zeigt einen Eintrag auf einen Blick, auch den Einmalcode. Neue Passwörter entstehen auf Knopfdruck.",
         ["Sperrt sich mit dem Bildschirm", "In Bildschirmaufnahmen bleibt das Fenster schwarz", "Führt Änderungen mehrerer Geräte zusammen"]),
        ("musik-dunkel", "Musiksammlung: ein Album mit vier Titeln, unten die Wiedergabe", "Musik",
         "Die eigene Musiksammlung",
         "Alben, Künstler und Titel aus dem Musikordner, dazu Wiedergabelisten. Die Medientasten der Tastatur steuern die Wiedergabe.",
         ["Suche in der ganzen Sammlung", "Eigene Wiedergabelisten", "Als Nächstes auf einen Blick"]),
        ("film-dunkel", "Medienspieler über dem Fenster „Dateien“: ein Film mit schmaler Steuerleiste", "Filme",
         "Das Bild im Mittelpunkt",
         "Der Medienspieler zeigt nur den Film. Die Bedienung erscheint, wenn man sie braucht. Darunter arbeitet mpv, wie auch bei der Musik.",
         ["Öffnet per Doppelklick aus „Dateien“", "Merkt sich, wo der Film aufgehört hat", "Hält den Bildschirm wach, solange der Film läuft"]),
        ("kompakt-dunkel", "Aufbau Kompakt: Dateien, darunter die Leiste mit dem Live-Bild des Fensters über seinem Symbol", "Aufbau",
         "Schwebend oder kompakt",
         "„Schwebend“ hat drei Inseln oben. „Kompakt“ hat eine Leiste unten: Wetter links, Programme in der Mitte, Uhr und Status rechts.",
         ["Programme anheften", "Live-Vorschau der Fenster in der Leiste", "Zweiter Bildschirm erweitert die Fläche"]),
        ("wetter-dunkel", "Wetterkarte über der Leiste: Hamburg, 5 Grad, wolkig, darunter fünf Tage", "Wetter",
         "Das Wetter in der Leiste",
         "Links in der Leiste steht die Temperatur, ein Klick zeigt die nächsten fünf Tage. Die Daten kommen von Open-Meteo, ohne Konto.",
         ["Ab Werk aus", "Den Ort gibt man selbst ein, es wird nichts geortet", "Eigene Seite „Zeit und Wetter“ in den Einstellungen"]),
        ("store-dunkel", "Der Store: Kategorien links, empfohlene und beliebte Programme mit Knopf zum Installieren", "Store",
         "Programme finden und installieren",
         "Die Programme sind auf Deutsch beschrieben, nach Kategorien geordnet und kommen von Arch oder aus dem eigenen Repo. Was dort fehlt, ergänzt Flathub.",
         ["Installieren und Entfernen mit Passwort", "Zeigt bei Flathub, worauf ein Programm zugreifen darf",
          "Vor jeder Änderung ein Snapshot (mit Btrfs)"]),
        ("snapshots-dunkel", "Einstellungen, Seite Snapshots: ein Snapshot mit Datum und Knopf zum Zurückkehren", "Wiederherstellung",
         "Ein Weg zurück",
         "Geht eine Änderung schief, stellt NIWOE den Stand davor wieder her: aus den Einstellungen oder, wenn nichts mehr startet, aus dem Startmenü.",
         ["Die letzten fünf Snapshots bleiben", "Eigene Dateien bleiben unberührt", "Dazu eine Datensicherung für den persönlichen Ordner"]),
        ("installer-dunkel", "Der Installer im dunklen Modus, links die Schritte", "Installer",
         "In wenigen Schritten bereit",
         "Der grafische Installer richtet das ganze System ein, auf Wunsch mit verschlüsselter Festplatte. Er sieht aus wie der Rest und baut auf Calamares auf.",
         ["Startet von einem USB-Stick", "Sprache, Tastatur und Modus zuerst", "Snapshots gleich mit eingerichtet"]),
        ("einstellungen-dunkel", "Einstellungen, Seite Aussehen: Hell oder Dunkel, fünf Farbwelten und Hintergrundbilder", "Einstellungen",
         "Einstellungen, die wirken",
         "Ein eigenes Fenster: links die Bereiche in Gruppen, rechts die Seite. Eine Konfigurationsdatei muss niemand anfassen.",
         ["Mehrere Monitore anordnen, auch in 4K", "Standardprogramme für Dateitypen",
          "Alles über die Suche zu finden"]),
        ("bildschirmfoto-dunkel", "Bildschirmfoto-Werkzeug: gewählter Bereich mit Griffen und Glasleiste unten",
         "Bildschirmfoto", "Bildschirmfoto und Video",
         "Druck friert den Bildschirm ein. Bereich, Bildschirm oder Fenster wählen, Foto oder Video, mit oder ohne Zeiger.",
         ["Jede Wahl mit eigener Taste", "Video mit Ton vom Systemausgang",
          "Danach eine Meldung mit Öffnen und Ordner"]),
        ("sperre-hell", "Sperrbildschirm im hellen Modus mit Uhr, Datum und Glaskarte", "Sperre",
         "Sperre und Anmeldung",
         "Beide teilen Hintergrund, Glas, Karte und Uhr. Die Sperre wacht einmal pro Minute für die Uhr auf und schläft sonst.",
         ["Eigenes Hintergrundbild, stark weichgezeichnet", "Hinweis bei Feststelltaste",
          "Folgt dem Modus des Benutzers"]),
    ],
    modes_eyebrow="Hell und dunkel", modes_h="Eine Gestaltung, zwei Modi",
    modes_lead=("Fenster sind deckend und gut lesbar, Leiste und Menüs aus Glas. Beide Modi sind gleichwertig, in jeder der fünf Farbwelten. "
                "GTK- und Qt-Programme bekommen dieselben Farben."),
    modes_hint="Der Schalter oben rechts zeigt diese Seite im anderen Modus.",
    mode_l="Hell", mode_d="Dunkel",
    mode_l_alt="Dieselbe Szene im hellen Modus: Dateien und Seitenleiste",
    mode_d_alt="Dieselbe Szene im dunklen Modus: Dateien und Seitenleiste",
    tech_eyebrow="Technik", tech_h="Grundsätze",
    tech_lead="Schlank heißt hier: nur zeichnen, wenn sich etwas ändert, und nichts behalten, was nicht gebraucht wird.",
    principles=[
        ("blitz", "Ereignisgesteuert", "Kein Abfragen im Takt. Im Leerlauf wird nichts neu gezeichnet."),
        ("schichten", "Getrennte Prozesse",
         "Leiste, Sperre, Anmeldung und Werkzeuge laufen getrennt. Ein Absturz der Shell schließt keine Fenster."),
        ("schild", "Ohne Sonderrechte",
         "Die Shell läuft als normaler Benutzer. Privilegiertes geht nur über polkit oder kleine, eng begrenzte Helfer."),
        ("code", "Rust, neu geschrieben",
         "Desktop, Kompositor und die eigenen Programme sind in Rust geschrieben. "
         "Was andere schon gut gelöst haben, etwa Dateien und Terminal, wird übernommen und angepasst."),
    ],
    base_eyebrow="Unterbau", base_h="Warum Arch Linux",
    base_lead=("NIWOE begann auf Void Linux und ist Ende Dezember 2026 umgezogen. Der Grund: "
               "Aktualisierungen und Sicherheitskorrekturen sollen schnell ankommen."),
    base_points=[
        ("blitz", "Schnell aktuell",
         "Neue Fassungen und Sicherheitskorrekturen kommen laufend, direkt von Arch und ohne Umweg über uns."),
        ("schild", "Signierte Pakete",
         "pacman prüft jedes Paket gegen einen Schlüssel. Das kleine eigene Repo von NIWOE ist genauso signiert."),
        ("schichten", "Wenige Quellen",
         "Die offiziellen Repos, unser eigenes und nichts sonst. Kein AUR. Flathub nur für das, was fehlt, und nur nach Zustimmung."),
        ("check", "Täglich geprüft",
         "Jeden Tag gleicht ein Lauf auf GitHub alle Pakete mit bekannten Sicherheitslücken ab und meldet, was offen ist."),
        ("halb", "Mit Rückweg",
         "Vor jeder Aktualisierung entsteht ein Snapshot. Passt etwas nicht, geht es zurück auf den Stand davor."),
        ("code", "niri bleibt wählbar",
         "Es kommt unverändert aus den offiziellen Paketen. Weiterentwickelt wird bei uns der eigene Kompositor."),
    ],
    stats_h="In der Test-VM gemessen",
    stats=[
        ("< 0,02 %", "CPU der Shell im Leerlauf", "60 s, sieben Fenster offen"),
        ("732 MB", "Speicher des ganzen Systems", "nach der Anmeldung in 4K, ohne offene Programme"),
        ("7 von 7", "Fenster bleiben", "wenn die Shell hart beendet wird (kill -9)"),
        ("4,8 s", "Start bis zur Anmeldung", "ab dem Kernel, ohne Firmware und Startmenü, Festplatte unverschlüsselt"),
    ],
    stats_note=("Gemessen am 31.12.2026 mit Version 0.35.1 und dem eigenen Kompositor, in der Test-VM und nicht auf echter Hardware. "
                "Verfahren und ältere Werte stehen in {link}."),
    plan_eyebrow="Fahrplan", plan_h="Wo NIWOE steht",
    plan_lead="Die Reihenfolge ist festgelegt. Termine gibt es keine.",
    cols=[
        ("done", "check", "Erledigt", [
            "Eigener Kompositor, dazu niri zur Wahl beim Anmelden",
            "Leiste, Startmenü und Einstellungen in einer Gestaltung",
            "Sperre, Anmeldung und Startbild",
            "Bildschirmfoto und Bildschirmvideo",
            "Prüfung von Sicherheit und Stabilität",
            "Abnahme mit Browser, GTK- und Qt-Programmen",
            "Eigene Marke in Startbild, Anmeldung, Leiste und Hintergrundbild",
            "Store: Programme finden und installieren",
            "Umzug von Void Linux auf Arch Linux",
            "Dateien, Terminal, Texteditor und Taschenrechner in unseren Farben",
            "Fünf Farbwelten, jede hell und dunkel",
            "Wetter in der Leiste",
            "Vorschau für Bilder, PDF, Word, Excel und 3D-Modelle",
            "Passwortmanager für KeePass-Datenbanken",
            "Musik und Filme",
            "Datensicherung für den persönlichen Ordner",
            "Oberfläche auf Deutsch und Englisch",
            "Aktualisierungen mit Snapshot davor und Rückkehr über Einstellungen oder Startmenü",
            "Eigene, signierte Paketquelle, öffentlich auf GitHub",
            "Scharfe Darstellung in 4K, zweiter Bildschirm",
            "Zwei Aufbauten: „Schwebend“ oben und „Kompakt“ unten",
            "Grafischer Installer für das ganze System",
        ]),
        ("doing", "halb", "In Arbeit", [
            ("Alltag auf echter Hardware",
             "Läuft seit Dezember 2026 täglich auf einem echten Rechner, installiert mit dem eigenen Installer. Was dabei auffällt, wird laufend behoben"),
            ("Kompositor im Alltag",
             "Läuft seit dem 29.12.2026 auf echter Hardware. Es fehlen noch: Bildschirm spiegeln, Übersicht, Gesten und variable Bildrate"),
            ("Mail, Kalender und Kontakte", "Schon dabei. Es fehlen noch: Einladungen, Erinnerungen und das Ändern von Kontakten"),
        ]),
        ("planned", "kreis", "Geplant", [
            "Weitere Sprachen neben Deutsch und Englisch",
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
    title="NIWOE – a Linux built as one",
    description=("NIWOE is a Linux built as one: its own desktop, its own compositor and its own programs, written in Rust, "
                 "on Arch Linux. Made for people coming from Windows and Mac. In development, no download yet."),
    og_alt="The NIWOE wordmark with a slim progress bar on dark blue",
    skip="Skip to content", main_id="content",
    home_label="NIWOE, back to top",
    nav_label="Main navigation", lang_label="Language and mode",
    ids=dict(seq="sequence", feat="features", modes="modes", tech="technology", base="foundation", plan="roadmap"),
    nav=["Features", "Technology", "Roadmap"],
    code="Source", code_label="Source code on GitHub",
    lang_here="EN", lang_other="DE", lang_other_label="Deutsche Fassung",
    mode_to_light="Show light mode", mode_to_dark="Show dark mode",
    status="In development · no download yet",
    h1="Yet another Linux? Yes. Built as one.",
    lead=("In NIWOE the desktop, the compositor and the programs that matter belong together: one look, one way to use it, "
          "simple instead of cluttered. Newly written in Rust, on the up-to-date base of Arch Linux."),
    btn_code="Source code on GitHub", btn_plan="See the roadmap",
    note="A download will follow once NIWOE has held up in daily use for a few months.",
    hero=("hub-dunkel", "NIWOE in the Floating layout: islands at the top, search with results from apps and the store"),
    hero2=("hub-kompakt-dunkel", "NIWOE in the Compact layout: a floating bar at the bottom with weather, apps and clock, above it the start menu with search, the list of apps and pinned apps"),
    film="https://www.youtube.com/watch?v=cHGDMHim2QE", film_img="vorstellung-en", btn_film="Watch the film",
    film_eyebrow="Film", film_h="NIWOE in three minutes",
    film_lead="From power-on to the end of the day: colour worlds, compositor, mail, calendar and the other programs. Recorded in January 2027.",
    film_alt="Watch the film on YouTube: What if it all fit together?", film_note="Opens YouTube, 3 minutes, music only, no speech. The interface in the film is German.",
    layouts=("Floating", "Compact"), layouts_label="Layout in the picture", slide_stop="Stop changing pictures", slide_go="Resume changing pictures",
    hero_cap="Two layouts, one system: three islands at the top or one bar at the bottom. All pictures are taken in the test VM.",
    who_id="who-its-for", who_eyebrow="Who it is for", who_h="For everyone coming from Windows or Mac",
    who_lead=("NIWOE is deliberately made for people who switch. It brings two worlds together in one shell: "
              "the desktop you know and, if you like, windows that arrange themselves."),
    who_points=[
        ("karte", "A familiar desktop",
         "Taskbar, start menu, search, pinned apps and settings you can click. So you find your way around quickly."),
        ("schichten", "Windows as you know them",
         "Move them freely, snap them to the edge, minimise them. Whatever the keyboard can do, the mouse can do too."),
        ("check", "Or tiling",
         "Windows line up side by side if you want: one click in the settings. If you work entirely from the keyboard, sign in with niri."),
    ],
    seq_eyebrow="One piece", seq_h="From power-on to your desktop",
    seq_lead=("Boot, sign-in and desktop share one base colour, one typeface and the same glass. "
              "When the boot screen hands over to sign-in, the wordmark first stays exactly where it is, then moves up."),
    seq=[
        ("boot", "Boot screen: the NIWOE wordmark with a slim progress bar on dark blue", "Boot",
         "A dark base colour, the wordmark and a slim progress bar. No scrolling text; the boot menu only shows up when you need it."),
        ("login-dunkel", "Sign-in: a large clock, the date and a glass card with a password field", "Sign-in",
         "A large clock, one glass card, the password field. Same layout and sizes as the lock screen."),
        ("hub-kompakt-dunkel", "Desktop in the Compact layout with the start menu open", "Desktop",
         "“Compact” has one bar at the bottom with your apps in the middle, “Floating” three islands at the top. You can switch in the settings at any time."),
    ],
    feat_eyebrow="Features", feat_h="What already works",
    feat_lead="Every feature is checked in the test VM first. Since December 2026 NIWOE has also been in daily use on a real computer.",
    feats=[
        ("fenster-hell", "Light mode: Files and a PDF side by side, filling the screen", "Compositor",
         "Our own compositor",
         "It draws the windows and arranges them. Move windows freely with the mouse and snap them to the edge. Make one larger, and its neighbour gives way.",
         ["In Rust, written for this desktop", "No window moves because of another", "Each screen with its own scaling"]),
        ("kacheln-dunkel", "Three windows under niri: Files above a terminal on the left, the music collection on the right", "NIWOE with niri",
         "Prefer tiling?",
         "When you sign in, you can choose “NIWOE with niri”. Windows then arrange themselves, side by side or stacked, with the same bar and the same programs.",
         ["Remembered for each user", "All from the keyboard", "Steps in if our own compositor does not start"]),
        ("suche-dunkel", "Start menu with “dat” typed in: results from apps, store and settings", "Start menu",
         "Just start typing",
         "The start menu searches apps, open windows, settings, keyboard shortcuts and the store right away. Open it with a click or with Super and Space.",
         ["App names in your system language", "Pinned apps", "Install what is missing on the spot"]),
        ("farbwelten", "The same desktop in five slanted stripes: blue, brown, violet, green and red", "Colour worlds",
         "Five colour worlds, light and dark",
         "NIWOE, Mocha, Tokyo Night, Forest and Dusk. One click colours the bar, windows, programs and wallpaper to match.",
         ["Each in light and dark", "GTK and Qt apps follow too", "Your own wallpaper is still an option"]),
        ("dateien-dunkel", "GNOME Files in the colours of NIWOE: pictures as tiles, places on the left", "Files",
         "Files, network and archives",
         "For files NIWOE uses GNOME's program, in our colours and with our window buttons. The dialogs for opening and saving come from there too.",
         ["Network shares, phones and cameras", "Packs and unpacks archives", "“Open with” suggests apps from the store as well"]),
        ("programme-dunkel", "Text editor, terminal and calculator side by side, all in the same dark blue", "Programs",
         "Proven, made to fit",
         "Good terminals, text editors, calculators and system monitors exist already. NIWOE uses them instead of rebuilding them, and gives them its own colours and window buttons.",
         ["Terminal and text editor follow the colour world at once", "Care and updates come from the projects themselves", "Few programs, each with a clear job"]),
        ("mail-dunkel", "Mail: folders on the left, the inbox in the middle, a designed message with a picture on the right", "Mail",
         "Our own mail program",
         "Folders, list and message side by side. Designed mails look as intended, pictures from the web only load at the push of a button.",
         ["Several accounts over IMAP", "Reply, forward, attachments", "Calendar and contacts in the same window"]),
        ("kalender-dunkel", "Calendar in week view with coloured events, a small month and three calendars on the left", "Calendar",
         "Events right next to your mail",
         "Day, week, month or year. Add, change and repeat events; each calendar has its own colour.",
         ["Connects over CalDAV, for example to iCloud; Google does not work yet", "Several calendars on top of each other", "Converts other time zones"]),
        ("kontakte-dunkel", "Contacts: a list with pictures, on the right a contact with addresses, phone, birthday and note", "Contacts",
         "Who is who",
         "Picture, addresses, phone, birthday and note at a glance. View only for now, changes are still made at your provider.",
         ["Connects over CardDAV, for example to iCloud", "Search all contacts", "One click writes a mail"]),
        ("vorschau-dunkel", "Preview of a 3D model, a vase, above the Files window", "Preview",
         "One preview for everything",
         "Double-click and the file is there: pictures, text, Markdown, PDF, Word and Excel files and 3D models. Text can be edited right away.",
         ["Read, search and print PDFs", "Turn 3D models with the mouse", "Word and Excel for viewing only"]),
        ("passwoerter-dunkel", "Password manager: an entry with user name, hidden password, one-time code and further passwords", "Passwords",
         "Our own password manager",
         "It opens KeePass databases and shows an entry at a glance, one-time code included. New passwords come at the push of a button.",
         ["Locks together with the screen", "Its window stays black in screen recordings", "Merges changes from several devices"]),
        ("musik-dunkel", "Music collection: an album with four tracks, playback controls below", "Music",
         "Your own music collection",
         "Albums, artists and tracks from your music folder, plus playlists. The media keys on your keyboard control playback.",
         ["Search the whole collection", "Your own playlists", "What comes next at a glance"]),
        ("film-dunkel", "Media player above the Files window: a film with a slim control bar", "Films",
         "The picture comes first",
         "The media player shows just the film. Controls appear when you need them. mpv does the work underneath, as it does for music.",
         ["Opens with a double-click in Files", "Remembers where a film stopped", "Keeps the screen awake while the film plays"]),
        ("kompakt-dunkel", "Compact layout: Files, below it the bar with a live picture of the window above its icon", "Layout",
         "Floating or compact",
         "“Floating” has three islands at the top. “Compact” has one bar at the bottom: weather on the left, apps in the middle, clock and status on the right.",
         ["Pin your apps", "Live preview of windows in the bar", "A second screen extends the desktop"]),
        ("wetter-dunkel", "Weather card above the bar: Hamburg, 5 degrees, cloudy, five days below", "Weather",
         "The weather in the bar",
         "The temperature sits on the left of the bar, a click shows the next five days. The data comes from Open-Meteo, no account needed.",
         ["Off by default", "You enter the place yourself, nothing is located", "A page of its own in the settings"]),
        ("store-dunkel", "The store: categories on the left, recommended and popular apps with install buttons", "Store",
         "Find and install apps",
         "Apps are sorted by category and come from Arch or our own repository. Flathub adds what is missing there.",
         ["Installing and removing asks for your password", "Shows what a Flathub app may access",
          "A snapshot before every change (with Btrfs)"]),
        ("snapshots-dunkel", "Settings, Snapshots page: a snapshot with its date and a button to return", "Recovery",
         "A way back",
         "If a change goes wrong, NIWOE restores the state before it: from the settings or, if nothing starts any more, from the boot menu.",
         ["The last five snapshots are kept", "Your own files stay untouched", "Plus a backup for your personal folder"]),
        ("installer-dunkel", "The installer in dark mode, its steps on the left", "Installer",
         "Ready in a few steps",
         "The graphical installer sets up the whole system, with an encrypted disk if you like. It looks like the rest and builds on Calamares.",
         ["Starts from a USB stick", "Language, keyboard and mode first", "Snapshots are set up along the way"]),
        ("einstellungen-dunkel", "Settings, Appearance page: light or dark, five colour worlds and wallpapers", "Settings",
         "Settings that take effect",
         "A window of its own: sections grouped on the left, the page on the right. Nobody has to touch a configuration file.",
         ["Arrange several monitors, 4K included", "Default apps for file types", "Everything can be found by searching"]),
        ("bildschirmfoto-dunkel", "Screenshot tool: a selected area with handles and a glass toolbar", "Screenshot",
         "Screenshots and screen recording",
         "Print Screen freezes the screen. Pick an area, a screen or a window, photo or video, with or without the pointer.",
         ["One key for every choice", "Video with system audio", "A notification with Open and Show folder"]),
        ("sperre-hell", "Lock screen in light mode with clock, date and glass card", "Lock screen",
         "Lock screen and sign-in",
         "Both share wallpaper, glass, card and clock. The lock screen wakes once a minute for the clock and sleeps otherwise.",
         ["Your own wallpaper, heavily blurred", "Caps Lock warning", "Follows each user's mode"]),
    ],
    modes_eyebrow="Light and dark", modes_h="One design, two modes",
    modes_lead=("Windows are solid and easy to read, the bar and menus are glass. Both modes are equal, in each of the five colour worlds. "
                "GTK and Qt apps get the same colours."),
    modes_hint="The switch in the top right shows this page in the other mode.",
    mode_l="Light", mode_d="Dark",
    mode_l_alt="The same scene in light mode: Files and side panel",
    mode_d_alt="The same scene in dark mode: Files and side panel",
    tech_eyebrow="Technology", tech_h="Principles",
    tech_lead="Lean means: draw only when something changes, and keep nothing that is not needed.",
    principles=[
        ("blitz", "Event-driven", "No polling on a timer. When nothing happens, nothing is redrawn."),
        ("schichten", "Separate processes",
         "Bar, lock screen, sign-in and tools run on their own. If the shell crashes, your windows stay open."),
        ("schild", "No special privileges",
         "The shell runs as a normal user. Anything privileged goes through polkit or small, narrowly scoped helpers."),
        ("code", "Rust, newly written",
         "The desktop, the compositor and our own programs are written in Rust. "
         "What others have already solved well, such as files and the terminal, is taken over and adapted."),
    ],
    base_eyebrow="Foundation", base_h="Why Arch Linux",
    base_lead=("NIWOE started on Void Linux and moved at the end of December 2026. The reason: "
               "updates and security fixes should arrive quickly."),
    base_points=[
        ("blitz", "Up to date, fast",
         "New versions and security fixes keep coming, straight from Arch and without a detour through us."),
        ("schild", "Signed packages",
         "pacman checks every package against a key. The small repository of NIWOE is signed the same way."),
        ("schichten", "Few sources",
         "The official repositories, our own and nothing else. No AUR. Flathub only for what is missing, and only if you agree."),
        ("check", "Checked daily",
         "Every day a run on GitHub compares all packages with known security holes and reports what is open."),
        ("halb", "With a way back",
         "A snapshot is taken before every update. If something does not fit, you return to the state before it."),
        ("code", "niri stays available",
         "It comes unmodified from the official packages. What we develop further is our own compositor."),
    ],
    stats_h="Measured in the test VM",
    stats=[
        ("< 0.02 %", "Shell CPU at idle", "60 s, seven windows open"),
        ("732 MB", "Memory of the whole system", "after signing in, in 4K, no programs open"),
        ("7 of 7", "windows stay open", "when the shell is killed hard (kill -9)"),
        ("4.8 s", "Start to sign-in", "from the kernel on, without firmware and boot menu, disk not encrypted"),
    ],
    stats_note=("Measured on 31 December 2026 with version 0.35.1 and our own compositor, in the test VM and not on real hardware. "
                "Method and older values are in {link}."),
    plan_eyebrow="Roadmap", plan_h="Where NIWOE stands",
    plan_lead="The order is set. There are no dates.",
    cols=[
        ("done", "check", "Done", [
            "Our own compositor, with niri as a choice at sign-in",
            "Bar, start menu and settings in one design",
            "Lock screen, sign-in and boot screen",
            "Screenshots and screen recording",
            "Security and stability review",
            "Tested with a browser, GTK and Qt apps",
            "Own brand on the boot screen, sign-in, bar and wallpaper",
            "Store: find and install apps",
            "Move from Void Linux to Arch Linux",
            "Files, terminal, text editor and calculator in our colours",
            "Five colour worlds, each light and dark",
            "Weather in the bar",
            "Preview for pictures, PDF, Word, Excel and 3D models",
            "Password manager for KeePass databases",
            "Music and films",
            "Backup for your personal folder",
            "Interface in English and German",
            "Updates with a snapshot first, and a way back from the settings or the boot menu",
            "Our own signed package source, public on GitHub",
            "Sharp rendering in 4K, a second screen",
            "Two layouts: “Floating” at the top and “Compact” at the bottom",
            "Graphical installer for the whole system",
        ]),
        ("doing", "halb", "In progress", [
            ("Daily use on real hardware",
             "In daily use on a real computer since December 2026, set up with our own installer. Whatever turns up gets fixed along the way"),
            ("The compositor in daily use",
             "Running on real hardware since 29 December 2026. Still missing: mirroring a screen, an overview, gestures and variable refresh rate"),
            ("Mail, calendar and contacts", "Already included. Still missing: invitations, reminders and changing contacts"),
        ]),
        ("planned", "kreis", "Planned", [
            "More languages besides English and German",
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
    watch = (f'<a class="button button--primary" href="{t["film"]}">{icon("weiter", 18)}{e(t["btn_film"])}</a>'
             if t["film"] else "")
    return (f'<section class="hero" aria-labelledby="start"><div class="wrap">'
            f'<div class="hero__text">'
            f'<p class="status"><span class="status__dot" aria-hidden="true"></span>{e(t["status"])}</p>'
            f'<h1 id="start">{e(t["h1"]).replace("? ", "?<br>")}</h1>'
            f'<p class="hero__lead">{e(t["lead"])}</p>'
            f'<div class="hero__buttons">'
            f'{watch}<a class="button{"" if watch else " button--primary"}" href="{GITHUB}">{icon("code", 18)}{e(t["btn_code"])}</a>'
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


def film(t):
    """A picture that links to the film: nothing is loaded from YouTube here."""
    if not t["film"]:
        return ""
    return (f'<section id="film" class="section section--surface" aria-labelledby="film-h"><div class="wrap">'
            f'{section_head(t["film_eyebrow"], t["film_h"], t["film_lead"], "film")}'
            f'<a class="film glass-frame reveal" href="{t["film"]}">'
            f'{picture(t["prefix"], t["film_img"], t["film_alt"], "(min-width: 960px) 880px, calc(100vw - 60px)")}'
            f'<span class="film__play" aria-hidden="true">{icon("weiter", 34)}</span></a>'
            f'<p class="film__note">{e(t["film_note"])}</p></div></section>')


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
            f'{shot("modus-hell", t["mode_l_alt"], t["mode_l"], "sonne", 0)}'
            f'{shot("modus-dunkel", t["mode_d_alt"], t["mode_d"], "mond", 0.1)}</div>'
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


def base(t):
    hid = t["ids"]["base"]
    tiles = "".join(
        f'<div class="tile reveal" style="--delay: {0.06 * i:.2f}s"><span class="tile__icon">{icon(ic, 20)}</span>'
        f'<h3>{e(h)}</h3><p>{e(x)}</p></div>'
        for i, (ic, h, x) in enumerate(t["base_points"]))
    return (f'<section id="{hid}" class="section" aria-labelledby="{hid}-h"><div class="wrap">'
            f'{section_head(t["base_eyebrow"], t["base_h"], t["base_lead"], hid)}'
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
            f'<li><a href="{KOMPOSITOR}">{icon("code", 16)}github.com/quompacc/niwoe-compositor</a></li>'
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
            f'{hero(t)}\n{film(t)}\n{who(t)}\n{sequence(t)}\n{features(t)}\n{modes(t)}\n{tech(t)}\n{base(t)}\n{roadmap(t)}\n'
            f'</main>\n{footer(t)}\n</body>\n</html>\n')


if __name__ == "__main__":
    for t in (DE, EN):
        out = ROOT / t["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(t), encoding="utf-8")
        print(out.relative_to(ROOT))
