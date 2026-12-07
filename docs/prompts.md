# Prompts: wie die App entstanden ist und wie man sie erweitert

Die App ist in einzelnen Schritten entstanden. Jeder Schritt war ein Auftrag an eine KI (Claude), die jedes Mal die ganze Datei neu geliefert hat. Unten stehen die Aufträge in der Reihenfolge, in der sie gegeben wurden. Die englischen Aufträge sind leicht bereinigt (Tippfehler, Zeilenumbrüche aus dem Kopieren), sonst unverändert.

**Tipp für eigene Erweiterungen:** `index.html` an die KI geben, einen Auftrag aus Teil B nehmen und immer mit diesem Satz enden:

> Keep everything else working exactly as before. Give me the full updated file.

oder deutsch:

> Alles andere soll genau so bleiben wie bisher. Gib mir die vollständige neue Datei. Der gespeicherte Fortschritt muss erhalten bleiben.

Vor jedem Update im Eltern-Bereich „Fortschritt exportieren“ drücken.

---

## Teil A: Die Aufträge, mit denen die App gebaut wurde

A1 bis A7 folgen der Vorlage zu [Little Maestro Piano Tutor](https://ryanleachmaniac.gumroad.com/l/fojktx) von Ryan Leachman. A8 bis A13 sind eigene Ergänzungen.

### A1. Grundgerüst (04.12.2026)

```text
Build me a piano practice app as ONE self-contained HTML file (all HTML, CSS and JavaScript in
that one file, no installs, no outside libraries, works offline). I will save it and open it in
Google Chrome.

Who it's for: my 10-year-old daughter, a beginner who knows a few songs. She reads a little
sheet music.

My setup: a Kawai connected to my Windows PC with a USB MIDI cable. Also test the possibility
to connect an Android tablet over a USB hub.

What it must do:
1. Connect with the Web MIDI API. Show a big "Connect piano" button. When connected, show the
   piano's name in green. If no piano is found, say so in plain words and offer "Play with the
   computer keyboard" (A S D F G H J K = white keys from middle C, W E T Y U = black keys).
2. Listen to every key: note on and note off, any MIDI channel, treat velocity 0 as note off.
   Reconnect automatically if the cable is unplugged and plugged back in.
3. Show a large on-screen keyboard from C3 to C6 with middle C marked. Light the key she should
   play next in one colour; flash the key she pressed green if right, soft orange if not.
4. Show the song as simple sheet music on a treble staff (draw it with SVG yourself), one line
   at a time, current note highlighted, letter name under each note.
5. Practice mode waits for her: the song only moves on when she plays the right note. No timer.
6. Start with one song: Hot Cross Buns in C (E D C, E D C, C C C C, D D D D, E D C).
7. Optional soft laptop sound for each note, off by default when a piano is connected.
8. Big, friendly, colourful design with large buttons she can use alone. Kind words only
   ("Nice!", "Try that one again"), never "Wrong".
9. Save her progress in the browser (localStorage).

Give me the complete file in one go.
```

### A2. Sprache

```text
Alle Meldungen sollen auf deutsch sein
```

### A3. Spiel-Modus

```text
Add a second mode called "Game". Notes fall from the top of the screen in lanes lined up with
the on-screen keyboard, like Guitar Hero. She scores when she presses the right key as the note
reaches the line.
- The Game button stays locked (show a padlock) until she has finished today's practice: one
  full play-through of her current song in Practice mode.
- Speed setting: Slow / Medium / Fast, default Slow.
- Be generous for a beginner: a note counts as hit within 0.3 seconds of the line.
- Show a combo counter and a short, quiet celebration at the end (confetti, no loud sounds).
- The lock resets at midnight, so practice comes first every day.
Keep everything else working exactly as before. Give me the full updated file.
```

### A4. Lieder und Level

```text
Add a Songs screen with 10 levels, easiest first. Melody only, right hand, beginner-friendly
key, unless I say otherwise:
1. Hot Cross Buns
2. Mary Had a Little Lamb
3. Ode to Joy (main theme)
4. Jingle Bells (chorus)
5. Twinkle Twinkle Little Star
6. London Bridge
7. Frere Jacques (left hand, one octave lower)
8. When the Saints Go Marching In
9. Minuet in G, BWV Anh. 114 (first 8 bars, simple left hand)
10. Fur Elise (opening theme only)
- Level 1 is open. Every other level shows a padlock until she scores 80% accuracy or more on
  the level before it.
- Stars per song: 1 for finishing, 2 for 80% or more, 3 for 95% or more.
- Store each song as a simple list of notes and beat lengths at the top of the code, so I can
  add songs later.
- Check every melody note by note before you write it.
Give me the full updated file.
```

### A5. Treffer-Auswertung

```text
Add accuracy scoring.
- Practice mode: accuracy = notes played right on the first try, divided by all notes in the
  song, as a percentage.
- Game mode: on time = 1 point, a little early or late = half a point, missed = 0.
- At the end of every play-through show: accuracy %, stars, the 3 notes she missed most
  (glowing on the keyboard) and one kind tip, e.g. "That D was tricky. Let's play it slowly."
- Add a "Practise the tricky bit" button that loops only the bar she missed most, at half speed.
- Save every result with the date, song and mode. Use this accuracy for the 80% unlock rule.
Keep everything else the same. Full updated file please.
```

### A6. Übe-Serie und Belohnungen

```text
Add a practice streak and rewards.
- A day counts when she practises at least [10] minutes OR finishes 3 songs.
- Show the streak at the top as a row of stars with the number of days.
- She earns 1 "freeze" for every 7-day streak (max 2). A freeze covers one missed day
  automatically.
- Stickers for milestones: first song finished, first 3-star song, 7-day streak, Level 10
  unlocked. Show them on a Sticker Board screen.
- Never show a sad or guilt message after a missed day. Just "Welcome back!"
Keep everything else the same. Full updated file please.
```

### A7. Eltern-Bereich

```text
Add a Parent screen behind a simple lock: hold the button for 3 seconds, then type a 4-digit
code I set the first time. It only needs to stop a curious kid.
Show:
- Minutes practised per day for the last 14 days (simple SVG bar chart).
- Her current level, stars per song and accuracy trend per song.
- Her 5 most-missed notes overall.
- Current streak and longest streak.
- Today: did she finish practice, and did she play the game.
Settings I can change: daily goal in minutes, the accuracy needed to unlock a level
(default 80%), game speed, laptop sound on or off, and "Reset progress" with a confirm step.
Add "Export progress" (downloads a small file) and "Import progress" so I can move her progress
to another computer.
Keep everything else the same. Full updated file please.
```

### A8. Mehrere Spieler und mehr Lieder (06.12.2026)

```text
Bitte mach diese App mehrbenutzerfähig. Außerdem werden mehr Lieder benötigt.
```

Ergebnis: Spieler-Profile und 10 neue Kinderlieder, zusammen 20 Level.

### A9. Geistliche Lieder

```text
Ich möchte gerne die Lieder aus der „Kleinen Sammlung geistlicher Lieder“ lernen.
```

Dazu wurden die MIDI-Dateien von bruederbewegung.de mitgegeben. Eine allgemeinere Fassung steht in Teil B („Liederbuch aus MIDI-Dateien“).

### A10. Betrieb fürs Tablet

```text
Kannst du das nicht als Docker-Container bereitstellen?
```

Ergebnis: nginx-Container (siehe [betrieb.md](betrieb.md)) hinter einem Reverse Proxy mit https, damit Chrome auf dem Tablet das Klavier freigibt.

### A11. Vollbild

```text
Wie bekomme ich den Vollbildmodus hin?
```

Ergebnis: Knopf „⛶ Vollbild“ und `manifest.json`, damit die App vom Startbildschirm ohne Adresszeile startet.

### A12. Liedtexte

```text
Kannst du bei den geistlichen Liedern optional noch den Text einblenden?
```

### A13. Silben unter den Noten

```text
Mache die Silben unter die Noten.
```

---

## Teil B: Prompts für neue Funktionen

Die Vorschläge sind noch nicht eingebaut. Jeder ist so geschrieben, dass er für sich allein funktioniert. Am Ende jeweils den Satz von oben anhängen.

### Lieder

**Neues Level-Lied**
```text
Füge ein neues Level-Lied hinzu: „<Titel>“, rechte Hand, in C-Dur, rund um das mittlere C.
Sortiere es nach Schwierigkeit zwischen die bestehenden Level ein. Prüfe die Melodie Note für
Note gegen eine verlässliche Quelle (z. B. das Notenbeispiel auf Wikipedia) und schreib die
Quelle als Kommentar über das Lied. Level, die schon offen sind, müssen offen bleiben.
```

**Liederbuch aus MIDI-Dateien**
```text
Hier sind MIDI-Dateien eines Liederbuchs (eine Datei je Melodie, im Dateinamen die
Liednummern). Baue daraus eine eigene Abteilung „<Name>“ neben den Level-Liedern: nur die
Melodie (oberste Stimme), rechte Hand, Tonart und Takt wie im Original. Prüfe für jede Melodie,
dass Takte und Gesamtlänge genau mit der Datei übereinstimmen. Alle Lieder sind offen, ohne
Level, mit Suche nach Nummer und Titel.
```

**Geistliche Lieder herausnehmen** (z. B. vor einer Veröffentlichung)
```text
Entferne die Abteilung „Geistliche Lieder“ mit allen Melodien, Texten und Silben (HYMNS,
LYRICS, SYL) und alles, was nur dafür da ist. Die Level-Lieder und der gespeicherte
Fortschritt bleiben unverändert.
```

**Silben von Hand korrigieren**
```text
Bei Lied Nr. <Nummer>, Strophe <n>, liegen die Silben ab „<Wort>“ einen Ton daneben. Richtig
ist: <Silben, mit | getrennt, so wie sie unter den Tönen stehen sollen>. Korrigiere nur diese
Strophe.
```

**Eigene Lieder ohne Programmieren**
```text
Baue im Eltern-Bereich einen Lied-Editor: Titel, Takt und Noten im Format der App eingeben
(z. B. „E4:1 D4:1 C4:2 |“), mit Vorschau auf dem Notensystem und einem Knopf zum Anhören.
Eigene Lieder landen in einer Abteilung „Meine Lieder“ und werden mit exportiert und importiert.
```

**MIDI-Datei laden**
```text
Lass im Eltern-Bereich eine MIDI-Datei hochladen. Die App wählt die Spur mit der Melodie (oder
fragt, welche), wandelt sie in das Notenformat um und legt das Lied unter „Meine Lieder“ ab.
```

### Üben

**Beide Hände getrennt üben**
```text
Bei Liedern mit linker Hand: Knöpfe „nur rechts“, „nur links“, „beide“. Bei „nur rechts“
spielt die App die linke Hand leise mit und wartet nur auf die rechte (und umgekehrt).
```

**Fingersatz**
```text
Zeige über den Noten kleine Fingerzahlen (1 = Daumen bis 5 = kleiner Finger). Ergänze im
Notenformat eine optionale Angabe, z. B. E4:1/3, und trage für die ersten 5 Level einen
anfängerfreundlichen Fingersatz ein. Im Eltern-Bereich ein- und ausschaltbar.
```

**Metronom**
```text
Füge ein leises Metronom hinzu (Klick auf jeden Schlag, betonter erster Schlag), mit Tempo-
Regler und Ein-/Aus-Knopf. Im Übungsmodus nur auf Wunsch, im Spiel passend zum Tempo.
```

**Tempo im Übungsmodus**
```text
Füge einen zweiten Übungsmodus „Im Takt“ hinzu: Das Lied läuft im gewählten Tempo weiter,
auch wenn ein Ton fehlt. Am Ende zählt, wie viele Töne pünktlich und richtig waren.
```

**Notenlesen-Training**
```text
Füge ein Mini-Spiel „Noten lesen“ hinzu: Eine einzelne Note erscheint auf dem Notensystem, das
Kind drückt die passende Taste. 20 Runden, erst nur C bis G, später mehr Töne und der
Bassschlüssel. Mit Sternen und Bestwert je Spieler.
```

**Gehörtraining**
```text
Füge ein Mini-Spiel „Hören“ hinzu: Die App spielt einen Ton (später zwei oder drei), das Kind
spielt ihn nach. Freundliche Rückmeldung, keine Zeitvorgabe.
```

**Anschlag und Lautstärke**
```text
Werte die Anschlagstärke (Velocity) vom Klavier aus. Zeige bei jedem Ton einen kleinen Balken
und gib am Ende einen Tipp, ob gleichmäßig gespielt wurde. Bei Computertastatur ausblenden.
```

### Darstellung

**Tonarten am Zeilenanfang**
```text
Zeichne Vorzeichen als Tonart am Zeilenanfang (z. B. ein Kreuz für G-Dur) statt an jeder Note,
und nur noch Versetzungszeichen, wo sie im Takt neu nötig sind.
```

**Großes Notensystem fürs Tablet**
```text
Mach im Querformat auf dem Tablet das Notensystem größer und die Bildschirmtastatur flacher,
damit die Noten gut lesbar sind. Am PC bleibt alles wie bisher.
```

**Dunkles Design**
```text
Füge ein dunkles Design für den Abend hinzu, im Eltern-Bereich wählbar (hell, dunkel,
automatisch nach Systemeinstellung).
```

**Andere Sprache**
```text
Mach die App zweisprachig (Deutsch und Englisch), umschaltbar im Eltern-Bereich. Alle Texte an
einer Stelle im Code sammeln, damit weitere Sprachen leicht dazukommen. Tonnamen je Sprache
(deutsch H, englisch B).
```

### Motivation

**Mehr Sticker**
```text
Füge neue besondere Sticker hinzu: 30 Tage Serie, 10 Lieder mit 3 Sternen, 5 geistliche Lieder
durchgespielt, 100 Minuten insgesamt. Bereits erreichte Ziele sollen beim Start sofort
nachgetragen werden.
```

**Wochenziel und Urkunde**
```text
Zeige am Ende jeder Woche eine kleine Urkunde mit Übungsminuten, gespielten Liedern und neuen
Stickern, zum Ausdrucken oder als Bild speichern.
```

### Technik und Betrieb

**Offline auf dem Tablet**
```text
Füge einen Service Worker hinzu, damit die App auf dem Tablet auch ohne Netz startet, wenn sie
einmal geladen wurde. Neue Versionen sollen beim nächsten Start mit Internet automatisch geladen
werden. Der Fortschritt bleibt erhalten.
```

**Fortschritt auf dem Server sichern**
```text
Baue eine optionale Sicherung auf einen eigenen Server: ein kleiner Docker-Container mit einer
Schnittstelle, die die Export-Datei speichert und wieder ausliefert. In der App im Eltern-
Bereich „Auf Server sichern“ und „Vom Server laden“. Ohne Server muss alles wie bisher gehen.
```

**Mehrere Geräte abgleichen**
```text
Gleiche den Fortschritt zwischen PC und Tablet über den eigenen Server ab. Bei Konflikten gilt
je Lied das bessere Ergebnis, Übungszeiten werden zusammengezählt.
```

**Tests**
```text
Schreib automatische Tests für die App (ohne Bibliotheken oder mit Playwright): Lied
durchspielen per Computertastatur, Level-Freischaltung bei 80 %, Serie über Tage mit
Schneeflocke, Export und Import. Die App selbst bleibt eine einzige Datei.
```

**Datei aufteilen**
```text
Teile die App für die Weiterentwicklung in Dateien auf (HTML, CSS, JS, Lieder als JSON), mit
einem kleinen Skript, das daraus wieder eine einzige index.html baut.
```
