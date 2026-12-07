# Quellen und Unterschiede

## 1. Grundlage der App

Die App beruht nicht auf fremdem Code. Sie wurde von der KI Claude (Anthropic) nach den Aufträgen in [prompts.md](prompts.md) geschrieben, ohne Bibliotheken.

**Vorbild:** [Little Maestro Piano Tutor](https://ryanleachmaniac.gumroad.com/l/fojktx) von Ryan Leachman ([@RG_Leachman](https://x.com/RG_Leachman)), eine Klavier-App im Browser, die er für seine Tochter gebaut hat und auf Gumroad zum frei wählbaren Preis anbietet. Die Idee und die ersten sieben Aufträge (App, Spiel, Level, Treffer, Serie, Eltern-Bereich) folgen dieser Vorlage.

Aus Little Maestro ist **kein Code** übernommen. „Klavier üben“ wurde vollständig neu nach den Aufträgen in [prompts.md](prompts.md) geschrieben.

Genutzte Browser-Schnittstellen (Standards, keine Bibliotheken):
- [Web MIDI API](https://webaudio.github.io/web-midi-api/) für das Klavier
- [Web Audio API](https://webaudio.github.io/web-audio-api/) für den Ton am Gerät
- SVG für die Noten, Canvas für das Spiel
- [Keyboard Map API](https://wicg.github.io/keyboard-map/) für die echten Buchstaben der Tastatur
- Fullscreen API und Web App Manifest für Vollbild und Startbildschirm

## 2. Die 20 Level-Lieder

Alles Volks- und Kinderlieder oder klassische Stücke, deren Melodien gemeinfrei sind. Die Noten sind von Hand eingetragen. Wo im Code „checked against“ steht, wurde die Melodie Note für Note mit dem Notenbeispiel im genannten Wikipedia-Artikel verglichen.

| Level | Lied | Hand | Geprüft gegen / Änderung |
|---|---|---|---|
| 1 | Hot Cross Buns | rechts | Vorgabe im Auftrag (E D C, E D C, C C C C, D D D D, E D C) |
| 2 | Alle meine Entchen | rechts | de.wikipedia, Notenwerte verdoppelt |
| 3 | Mary Had a Little Lamb | rechts | Standard-Melodie in C |
| 4 | Au clair de la lune | rechts | fr.wikipedia, eine Oktave tiefer |
| 5 | Hänschen klein | rechts | de.wikipedia, von F- nach C-Dur, Notenwerte verdoppelt |
| 6 | Ode an die Freude | rechts | Hauptthema |
| 7 | Summ, summ, summ | rechts | de.wikipedia, von G- nach C-Dur, Notenwerte verdoppelt |
| 8 | Jingle Bells (Refrain) | rechts | Refrain |
| 9 | Twinkle Twinkle Little Star | rechts | Standard-Melodie in C |
| 10 | Kuckuck, Kuckuck, ruft’s aus dem Wald | rechts | de.wikipedia, Oberstimme, von G- nach C-Dur |
| 11 | London Bridge | rechts | Standard-Melodie in C |
| 12 | Grün, grün, grün sind alle meine Kleider | rechts | de.wikipedia, von G- nach C-Dur, Notenwerte verdoppelt |
| 13 | Fuchs, du hast die Gans gestohlen | rechts | de.wikipedia, von D- nach C-Dur |
| 14 | Alle Vögel sind schon da | rechts | de.wikipedia, von D- nach C-Dur |
| 15 | Bruder Jakob (Frère Jacques) | links | eine Oktave tiefer, G-Dur, Bassschlüssel |
| 16 | Sur le pont d’Avignon (Refrain) | rechts | fr.wikipedia, von F- nach C-Dur, Notenwerte verdoppelt |
| 17 | When the Saints Go Marching In | rechts | Standard-Melodie in C |
| 18 | Eine kleine Nachtmusik (Anfang) | rechts | en.wikipedia, erstes Thema, eine Oktave tiefer |
| 19 | Menuett in G, BWV Anh. 114 | beide | erste 8 Takte, rechte Hand wie im Original, einfache linke Hand (ein Ton je Takt) |
| 20 | Für Elise (Anfang) | rechts | nur das Anfangsthema |

## 3. Geistliche Lieder

**Quelle:** [bruederbewegung.de – Kleine Sammlung geistlicher Lieder](https://www.bruederbewegung.de/themen/lieder/uebersicht.html)
- **Melodien:** MIDI-Dateien der Seite (`https://www.bruederbewegung.de/midi/…`, auch als Sammel-Datei `147geistlichelieder.zip`), vierstimmig, 99 Dateien für die Lieder 1–147.
- **Titel:** „Geistliche Lieder – Register nach Titeln“ derselben Seite.
- **Texte:** die Textseiten `https://www.bruederbewegung.de/themen/lieder/001_010.html` bis `141_147.html`.

**Rechte:** Die Lieder stammen meist aus der Zeit um 1850–1870. Die Dichter sind vor über 70 Jahren gestorben oder unbekannt, die Texte gelten deshalb als gemeinfrei. Übernommen ist nur die Melodie (Sopran), nicht der vierstimmige Satz der MIDI-Dateien. Die MIDI-Dateien selbst liegen nicht im Repository.

Alle Rechte an den Dateien und der Sammlung liegen bei bruederbewegung.de. Wer als Rechteinhaber etwas dagegen hat, dass die Melodien hier stehen, meldet sich bitte über ein Issue. Die Lieder werden dann entfernt (siehe [prompts.md](prompts.md), Abschnitt „Geistliche Lieder herausnehmen“).

**Wie sie in die App kamen** (Skripte in `tools/`):
1. `midiread.py` liest die MIDI-Dateien.
2. `ksgl_convert.py` nimmt die Sopran-Spur, rechnet die Töne in das Notenformat der App um und prüft, ob jeder Takt und die Gesamtlänge genau stimmen. Ergebnis: alle 99 Melodien ohne Abweichung.
3. `ksgl_lyrics.py` liest die Strophen aus den Textseiten.
4. `syl.py` trennt die Wörter in Silben, `align.py` und `accept.py` ordnen die Silben den Tönen zu und verwerfen unsichere Zuordnungen.

## 4. Unterschiede zur Vorlage und zu den Quellen

### Gegenüber Little Maestro
Nach der Produktbeschreibung auf Gumroad (Stand 07.12.2026):

| Little Maestro | Klavier üben |
|---|---|
| 135 Lieder in 13 „Welten“, davon 85 Anfängerlieder aus der Kjos-Klavierschule | 20 Level-Lieder (gemeinfreie Kinder- und Volkslieder, Klassik) und 99 Melodien geistlicher Lieder, keine Lieder aus Lehrbüchern |
| englisch | deutsch, deutsche Tonnamen |
| „Piano Hero“ mit 4 Tempostufen | „Spiel“ mit 3 Tempostufen, erst nach dem Üben freigeschaltet |
| läuft in Chrome, Safari, Firefox, Edge | Klavier nur in Chrome/Edge (Web MIDI), Bildschirmtasten überall |
| Download als ZIP, Anleitung zum Anpassen | eine einzige HTML-Datei, offen auf GitHub, Lieder direkt im Code |
| – | mehrere Spieler, Eltern-Bereich mit Statistik, Export und Import |
| – | Übe-Serie mit Schneeflocken, Sticker-Album |
| – | Liedtexte und Silben unter den Noten, Betrieb fürs Android-Tablet über https |

### Gegenüber den ursprünglichen Aufträgen
| Vorlage | In der App |
|---|---|
| Texte englisch („Nice!“, „Try that one again“) | alle Texte deutsch, deutsche Tonnamen (H statt B) |
| 10 Level | 20 Level, 10 deutsche und französische Kinderlieder dazwischen einsortiert |
| ein Kind | mehrere Spieler mit eigenem Fortschritt, gemeinsamer Eltern-Code |
| Notensystem im Violinschlüssel | auch Bassschlüssel, beide Hände, Haltebögen, Vorzeichen an den Noten |
| Tastatur „A S D F … W E T Y U“ | zeigt die Buchstaben der eigenen Tastatur (deutsch: Z statt Y) |
| Datei am PC öffnen | zusätzlich Betrieb über https (Tablet), Vollbild, Installation als App |
| – | Abteilung Geistliche Lieder mit Text und Silben |
| „Freeze“ | heißt in der App „Schneeflocke“ ❄️ |
| Sticker „Level 10 freigeschaltet“ | dazu ein Sticker „Alle 20 Level freigeschaltet“ |

### Gegenüber den Originalnoten
- **Level-Lieder:** meist nach C-Dur versetzt und rund um das mittlere C gelegt, teils mit verdoppelten Notenwerten (leichter zu lesen). Nur Auszüge bei Jingle Bells, Sur le pont, Nachtmusik, Menuett und Für Elise.
- **Geistliche Lieder:** nur die Melodie (Sopran), ohne Alt, Tenor und Bass. Tonart, Takt und Auftakt wie im Original. Das Tempo ist auf höchstens 80 Schläge pro Minute begrenzt. Vorzeichen stehen an den Noten, nicht am Zeilenanfang.
- **Silben:** automatisch berechnet, nicht aus dem Gesangbuch abgeschrieben. Die Trennung weicht manchmal vom Buch ab (z. B. „Ka-sten“), bei Verzierungen kann eine Silbe einen Ton daneben liegen.
