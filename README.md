# Klavier üben 🎹

**Ausprobieren:** https://goodnews1975.github.io/klavier-ueben/

Eine Übungs-App fürs Klavier, gedacht für Kinder, die gerade anfangen. Die ganze App ist **eine einzige HTML-Datei** (`index.html`). Sie braucht keine Installation, keine fremden Bibliotheken und kein Internet. Sie läuft in Google Chrome am PC oder auf einem Android-Tablet.

Ein echtes Digitalpiano wird über USB-MIDI angeschlossen (getestet mit einem Kawai). Ohne Klavier kann man die Tasten am Bildschirm antippen oder die Computertastatur benutzen.

Vorbild war [Little Maestro Piano Tutor](https://ryanleachmaniac.gumroad.com/l/fojktx) von Ryan Leachman. Code daraus ist nicht übernommen. Entstanden ist die App im Dezember 2026 Schritt für Schritt im Gespräch mit einer KI (Claude). Jeder Schritt war ein kurzer Auftrag in Alltagssprache. Die Aufträge stehen in [docs/prompts.md](docs/prompts.md). Damit lässt sich nachvollziehen, wie die App gewachsen ist, und man kann sie auf dieselbe Art erweitern.

## Was die App kann (kurz)

- **Üben:** Noten auf einem gezeichneten Notensystem, die nächste Taste leuchtet, das Lied wartet, bis der richtige Ton kommt. Keine Zeitvorgabe, nur freundliche Worte.
- **Spiel:** Noten fallen wie bei „Guitar Hero“ auf die Tasten zu. Es öffnet sich erst, wenn heute geübt wurde.
- **20 Level-Lieder**, vom leichten „Hot Cross Buns“ bis „Für Elise“. Ein Level öffnet sich ab 80 % Treffern im Level davor.
- **99 Melodien der „Kleinen Sammlung geistlicher Lieder“** (Lieder 1–147), mit Liedtext und Silben unter den Noten.
- **Treffer, Sterne, Übe-Serie, Sticker** und ein Tipp für die knifflige Stelle.
- **Mehrere Spieler** mit eigenem Fortschritt.
- **Eltern-Bereich** hinter einem Code: Übungszeit, Statistik, Einstellungen, Sichern und Laden des Fortschritts.
- **Vollbild** und Installation als App auf dem Startbildschirm.

Die ausführliche Liste steht in [docs/features.md](docs/features.md).

## Schnellstart

**Am PC (Windows, Mac, Linux):**
1. `index.html` herunterladen und mit Google Chrome öffnen (Doppelklick).
2. Das Klavier per USB anschließen und auf „🎹 Klavier verbinden“ drücken.
3. Chrome fragt einmal nach dem Zugriff auf MIDI-Geräte: **Zulassen**.

**Auf dem Android-Tablet:** Chrome erlaubt das Klavier nur, wenn die Seite von einer sicheren Adresse (`https://…`) kommt. Eine geöffnete Datei reicht dort nicht. Zwei Wege:
- die App über **GitHub Pages** veröffentlichen (siehe unten), oder
- die App im eigenen Netz mit **Docker** bereitstellen, mit einem Reverse Proxy für https (siehe [docs/betrieb.md](docs/betrieb.md)).

Wie Klavier, Kabel, Hub und Tablet zusammenhängen, steht in [docs/hardware.md](docs/hardware.md).

## Dateien

| Datei / Ordner | Inhalt |
|---|---|
| `index.html` | die ganze App: Oberfläche, Lieder, Liedtexte, Logik |
| `manifest.json`, `icon-192.png`, `icon-512.png` | damit Chrome die App auf dem Startbildschirm installieren kann (Vollbild, Querformat) |
| `docker-compose.yml` | einfacher Webserver (nginx) für den Betrieb im eigenen Netz |
| `docs/` | Dokumentation: Hardware, Quellen, Funktionen, Prompts, Betrieb |
| `tools/` | Python-Skripte, mit denen die geistlichen Lieder aus MIDI-Dateien und die Silben erzeugt wurden |

## Neue Lieder eintragen

Die Lieder stehen oben im Skript von `index.html` in der Liste `SONGS`. Eine Note schreibt man als `NAME:SCHLÄGE`, zum Beispiel `E4:1` (E über dem mittleren C, eine Viertel). `|` ist ein Taktstrich, `R` eine Pause, `~` ein Haltebogen. Die Erklärung steht direkt über der Liste im Code. Die Reihenfolge der Liste ist die Reihenfolge der Level.

```js
{ id:'hcb', title:'Hot Cross Buns', emoji:'🥯', time:'4/4', hand:'rechte Hand',
  notes:'E4:1 D4:1 C4:2 | E4:1 D4:1 C4:2 | ...' },
```

## Datenschutz

Die App schickt nichts ins Internet. Namen, Sterne und Fortschritt liegen nur im Browser des Geräts (`localStorage`). Der Fortschritt hängt an der Adresse, unter der die App geöffnet wird. Wer die Adresse wechselt, nimmt ihn mit „Fortschritt exportieren“ und „importieren“ im Eltern-Bereich mit.

Der Eltern-Code hält nur neugierige Kinder ab. Er ist kein Schutz für echte Geheimnisse.

## Veröffentlichen mit GitHub Pages

1. Repository auf GitHub anlegen und diese Dateien hochladen.
2. Unter **Settings → Pages** als Quelle den Branch `main` und den Ordner `/ (root)` wählen.
3. Nach ein bis zwei Minuten ist die App unter `https://<benutzername>.github.io/<repository>/` erreichbar, mit https. Damit klappt auch das Tablet.

## Stand und Grenzen

- Getestet im Browser am PC (Chrome) mit Computertastatur und Maus. Auf dem Android-Tablet erkennt Chrome das Kawai über die https-Adresse (Dezember 2026).
- Die Silben unter den geistlichen Liedern sind automatisch berechnet. Bei Liedern mit vielen Verzierungen kann eine Silbe einen Ton daneben liegen. Wo die Zuordnung nicht sicher gelingt, zeigt die App die Strophe als Text.
- Andere Klaviermarken sollten gehen, wenn sie als USB-MIDI-Gerät erscheinen. Getestet ist nur das Kawai.

## Quellen und Rechte

Woher Melodien und Texte stammen und was sich gegenüber den ursprünglichen Aufträgen geändert hat, steht in [docs/quellen.md](docs/quellen.md).
