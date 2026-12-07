# Hardware-Aufbau

Die App braucht nur einen Browser. Ein echtes Klavier ist schön, aber kein Muss. Es gibt drei Aufbauten.

## Überblick

```
Variante A: PC
  Digitalpiano ──USB-Kabel (USB-B ↔ USB-A)──► Windows-PC mit Chrome
                                               (index.html als Datei geöffnet)

Variante B: Android-Tablet
  Digitalpiano ──USB-Kabel──► USB-Hub mit Netzteil / OTG-Adapter ──► Android-Tablet mit Chrome
                                                                     (App über https geöffnet)

Variante C: ohne Klavier
  PC:     Computertastatur (A S D F G H J K = weiße Tasten ab dem mittleren C,
                            W E T Z/Y U = schwarze Tasten)
  Tablet: Tasten am Bildschirm antippen (Ton am Gerät einschalten)
```

## Die Teile

| Teil | Was man braucht | Im Einsatz / getestet |
|---|---|---|
| **Klavier** | Digitalpiano oder Keyboard mit USB-Buchse („USB to Host“), das sich als USB-MIDI-Gerät meldet. Alternativ ein MIDI-Interface für die runden 5-poligen MIDI-Buchsen | Kawai-Digitalpiano mit USB-Buchse (genaues Modell nicht notiert) |
| **Kabel** | USB-Kabel vom Klavier zum Gerät. Meist USB-B (eckig, am Klavier) auf USB-A oder USB-C | USB-MIDI-Kabel |
| **PC** | Windows, Mac oder Linux mit Google Chrome (oder Edge). Firefox kann Web MIDI erst seit neueren Versionen und nur mit Nachfrage | Windows-PC mit Chrome |
| **Tablet** | Android-Tablet mit Chrome, mindestens 10 Zoll empfohlen, Querformat | Android-Tablet mit Chrome |
| **USB-Hub / OTG** | Für das Tablet: USB-OTG-Adapter oder USB-Hub. Ein Hub mit **eigenem Netzteil** ist am zuverlässigsten, weil das Tablet sonst den Strom liefern muss | USB-Hub |
| **Server (optional)** | Nur, wenn die App im eigenen Netz laufen soll: ein Rechner mit Docker, z. B. ein Raspberry Pi, und ein Reverse Proxy mit https-Zertifikat | Raspberry Pi 5 mit Docker (nginx) und Nginx Proxy Manager |

iPads und iPhones gehen nicht mit dem Klavier: Safari kennt kein Web MIDI. Die Tasten am Bildschirm funktionieren dort trotzdem.

## Variante A: Klavier am PC

1. Erst das Klavier einschalten, dann das USB-Kabel einstecken.
2. `index.html` in Chrome öffnen und auf „🎹 Klavier verbinden“ drücken.
3. Chrome fragt einmal, ob die Seite MIDI-Geräte nutzen darf: **Zulassen**.
4. Der Name des Klaviers erscheint grün.

Gut zu wissen:
- Unter Windows kann immer nur **ein** Programm das Klavier nutzen. Andere Musikprogramme vorher schließen.
- Wird das Kabel gezogen und wieder eingesteckt, sucht die App alle 2,5 Sekunden von selbst neu.
- Im Eltern-Bereich unter „Verbindung prüfen“ stehen das gefundene Klavier und die zuletzt gedrückte Taste.

## Variante B: Klavier am Android-Tablet

1. Klavier → USB-Kabel → USB-Hub (mit Netzteil) oder OTG-Adapter → Tablet.
2. Fragt Android, wofür die USB-Verbindung ist, **MIDI** wählen.
3. In Chrome die App über eine **https-Adresse** öffnen (GitHub Pages oder eigener Server, siehe [betrieb.md](betrieb.md)).
4. Auf „🎹 Klavier verbinden“ drücken und den MIDI-Zugriff **zulassen**.
5. Über die drei Punkte → **„App installieren“** oder „Zum Startbildschirm hinzufügen“ legt man ein Symbol an. Darüber startet die App im Vollbild und im Querformat.

Warum https? Chrome gibt Web MIDI nur an „sichere“ Seiten heraus. Eine Datei, die man auf dem Tablet direkt öffnet (`file://` oder `content://`), wird von vielen Android-Versionen blockiert oder gar nicht als Adresse angenommen. Am PC ist eine geöffnete Datei dagegen kein Problem.

## Variante C: ohne Klavier

- **Computertastatur:** Die App zeigt auf den Bildschirmtasten die Buchstaben, die wirklich auf der Tastatur stehen. Bei deutscher Tastatur steht dort **Z** statt Y, an derselben Stelle.
- **Bildschirm antippen:** geht überall, auch auf dem iPad. Dafür den Ton einschalten („🔇 Ton aus“ → an).
- Der Ton am Gerät ist ein einfacher, weicher Klang, den die App selbst erzeugt. Ist ein Klavier verbunden, ist er von selbst aus, weil das Klavier klingt.

## Was die App vom Klavier liest

- Jeder MIDI-Kanal zählt.
- „Note an“ mit Lautstärke 0 gilt als „Taste losgelassen“ (manche Klaviere schicken das so).
- Kommt dieselbe Nachricht doppelt gleichzeitig an (ein Klavier, das sich zweimal meldet), wird sie nur einmal gezählt.
- Der Tastenbereich am Bildschirm reicht von C3 bis C6. Im Eltern-Bereich kann man einstellen, dass jede Oktave zählt.
