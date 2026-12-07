# Funktionen (Stand 07.12.2026)

Alle Texte in der App sind deutsch. Die Tonnamen sind deutsch: H statt B, das erniedrigte H heißt B.

## Klavier und Eingabe

- Großer Knopf „🎹 Klavier verbinden“ (Web MIDI). Ist ein Klavier da, steht sein Name grün oben.
- Kein Klavier gefunden: eine Meldung in einfachen Worten und der Knopf „⌨️ Mit der Computertastatur spielen“.
- Jeder MIDI-Kanal zählt, Lautstärke 0 gilt als „losgelassen“, doppelte Nachrichten werden ausgefiltert.
- Kabel gezogen und wieder eingesteckt: Die App sucht alle 2,5 Sekunden selbst neu. Hat Chrome MIDI schon einmal erlaubt, verbindet sie sich beim Öffnen ohne Klick.
- Computertastatur: A S D F G H J K = weiße Tasten ab C4, W E T Z U = schwarze Tasten. Angezeigt werden die Buchstaben, die auf der eigenen Tastatur stehen (deutsch: Z statt Y).
- Tastatur am Bildschirm von C3 bis C6, das mittlere C mit ★ markiert, Tasten lassen sich antippen.
- Weicher Ton am Gerät (selbst erzeugt), von selbst aus, sobald ein Klavier verbunden ist.

## Üben

- Noten auf einem selbst gezeichneten Notensystem (SVG), Violin- oder Bassschlüssel, eine Zeile nach der anderen, mit Tonnamen unter jeder Note.
- Die nächste Taste leuchtet lila. Ein richtiger Ton blinkt grün, ein falscher sanft orange.
- Das Lied geht erst weiter, wenn der richtige Ton kommt. Es gibt keine Zeitvorgabe.
- Nur freundliche Worte („Super! ✨“, „Versuch den noch mal 🙂“), nie „falsch“.
- Knöpfe: „👂 Nächsten Ton anhören“, „🎶 Lied anhören“, „🔇 Ton aus“, „🔁 Von vorn“.
- Lieder für beide Hände (Menuett in G) und für die linke Hand (Bruder Jakob im Bassschlüssel).
- Haltebögen über den Taktstrich: Die Taste wird nur einmal gedrückt.
- Der Stand im Lied bleibt gespeichert, auch mitten im Lied.

## Spiel

- Noten fallen in Bahnen genau über den Bildschirmtasten herunter. Man drückt, wenn die Note die gelbe Linie erreicht.
- Gesperrt (🔒), bis heute das aktuelle Lied einmal im Übungsmodus durchgespielt wurde. Um Mitternacht kommt die Sperre zurück: erst üben, dann spielen.
- Tempo Langsam, Mittel oder Schnell, am Anfang Langsam.
- Treffer bis 0,3 Sekunden neben der Linie zählen. Bis 0,15 Sekunden gibt es 1 Punkt, sonst ½ Punkt, verpasst 0.
- Kombo-Zähler, Rekord, am Ende leises Konfetti ohne Ton.

## Lieder und Level

- 20 Level-Lieder, leicht zuerst (Liste in [quellen.md](quellen.md)). Level 1 ist offen, jedes weitere öffnet sich ab 80 % Treffern im Level davor (im Eltern-Bereich einstellbar).
- Sterne: 1 fürs Durchspielen, 2 ab 80 %, 3 ab 95 %.
- Levels, die schon offen waren, bleiben offen, auch wenn neue Lieder dazwischen einsortiert werden.

## Geistliche Lieder

- Eigene Abteilung „📖 Geistliche Lieder“: 99 Melodien für die Lieder 1–147 der „Kleinen Sammlung geistlicher Lieder“ (mehrere Lieder teilen sich eine Melodie). Nur die Melodie (Sopran), rechte Hand, Tonart und Takt wie im Original.
- Alle sofort offen, ohne Level. Suche nach Nummer („26“ findet die Karte von Nr. 2) oder Wort („Lamm“).
- „📜 Text zeigen“: Die Silben der gewählten Strophe stehen unter den Noten. Die aktuelle Silbe leuchtet, gespielte werden grün, lange Silben bekommen einen Strich.
- Strophe und Liednummer (bei gemeinsamer Melodie) sind wählbar. Darunter stehen alle Strophen als Text.
- Die Silben sind automatisch zugeordnet: bei 97 Liedern für alle Strophen, bei 6 für einen Teil (Nr. 10, 49, 98, 108, 120, 121). Bei 44 Liedern gelingt es nicht sicher, dort steht die Strophe als Text mit einem Hinweis.

## Auswertung

- Üben: Treffer = Noten, die beim ersten Versuch stimmen, geteilt durch alle Noten.
- Am Ende: Prozent, Sterne, die 3 am häufigsten verpassten Töne (leuchten auf einer kleinen Tastatur) und ein freundlicher Tipp, z. B. „Das D war knifflig. Lass es uns langsam spielen 🐢“.
- Knopf „🐢 Knifflige Stelle üben“: wiederholt nur den Takt mit den meisten Fehlern, im halben Tempo, mit einem Schlag Pause zwischen den Runden.
- Jedes Ergebnis wird mit Datum, Lied und Modus gespeichert.

## Übe-Serie und Sticker

- Ein Tag zählt nach 10 Minuten Spielen (einstellbar) **oder** nach 3 fertigen Liedern.
- Oben eine Reihe Sterne mit der Zahl der Tage und ein Balken für heute.
- Je 7 Tage am Stück gibt es eine Schneeflocke ❄️ (höchstens 2). Sie überbrückt einen verpassten Tag von selbst.
- Nach einer Pause kommt nur „Willkommen zurück! 🌟“, nie ein trauriger Satz.
- Sticker-Album mit besonderen Stickern: erstes Lied geschafft, erstes Lied mit 3 Sternen, 7 Tage am Stück, Level 10 frei, alle Level frei. Dazu ein Sammelsticker nach jedem Lied.

## Mehrere Spieler

- Jeder Spieler hat Bild, Namen und eigenen Fortschritt (Level, Sterne, Serie, Sticker, Zeit, Ergebnisse, Einstellungen).
- Bei mehr als einem Spieler fragt die App beim Öffnen „Wer spielt?“.
- Spieler anlegen, umbenennen und löschen geht nur im Eltern-Bereich.

## Eltern-Bereich

- Öffnen: Knopf 3 Sekunden gedrückt halten, dann den 4-stelligen Code eingeben (beim ersten Mal festlegen). Der Code gilt für alle Spieler.
- Übersicht: Übungsminuten der letzten 14 Tage als Balken, heute (geübt? gespielt?), Serie und längste Serie, die 5 am häufigsten verpassten Töne, Level, Sterne und Verlauf je Lied, Liste der Ergebnisse.
- Einstellungen: Tagesziel in Minuten, Prozent fürs nächste Level, Spiel-Tempo, Ton am Gerät (automatisch, immer an, immer aus), „jede Oktave zählt“, Tonnamen auf den Tasten, Code ändern.
- Fortschritt aller Spieler als Datei exportieren und auf einem anderen Gerät importieren. Fortschritt löschen mit Rückfrage.
- „Verbindung prüfen“: sichere Seite ja/nein, gefundene Klaviere, letzte Taste. Dazu Hilfetexte für Windows und Android.

## Bildschirm

- Knopf „⛶ Vollbild“.
- Installierbar als App auf dem Startbildschirm (`manifest.json`): startet ohne Adresszeile im Querformat.
- Großes, buntes Design mit großen Knöpfen, die ein Kind allein bedienen kann.

## Technik

- Eine HTML-Datei mit CSS und JavaScript, ohne Bibliotheken, ohne Internet (rund 370 KB, davon gut die Hälfte Liedtexte und Silben).
- Speicher: `localStorage` im Browser, je Spieler ein Eintrag (`pianoPractice.v1…`), Spielerliste in `pianoPractice.profiles`.
- Kein Service Worker: Die App lädt bei jedem Öffnen vom Server bzw. aus der Datei.
