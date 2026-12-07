# Werkzeuge für die geistlichen Lieder

Mit diesen Python-Skripten (Python 3, ohne Zusatzpakete) wurden die Melodien, Texte und Silben der „Kleinen Sammlung geistlicher Lieder“ erzeugt. Für die App selbst braucht man sie nicht. Sie sind hier, damit man den Weg nachvollziehen und auf ein anderes Liederbuch übertragen kann.

Die Eingangsdaten (MIDI-Dateien, Textseiten, Titelverzeichnis) liegen **nicht** im Repository. Sie stammen von [bruederbewegung.de](https://www.bruederbewegung.de/themen/lieder/uebersicht.html).

| Skript | Eingang | Ausgang | Aufgabe |
|---|---|---|---|
| `midiread.py` | – | – | kleiner MIDI-Leser (Spuren, Töne, Tempo, Takt, Tonart) |
| `ksgl_convert.py` | `ksgl_mid/*.mid`, `ksgl_titel.md` | `hymns.js` | Sopran-Spur ins Notenformat der App, prüft Takte und Länge |
| `ksgl_lyrics.py` | Ordner mit den Textseiten (`001_010.html` …) | `ksgl_lyrics.json` | Strophen je Liednummer, prüft Lebensdaten der Dichter |
| `syl.py` | – | – | einfache deutsche Silbentrennung |
| `align.py` | `hymns.js`, `ksgl_lyrics.json` | `ksgl_align.json` | ordnet Silben den Tönen zu (dynamische Programmierung) |
| `accept.py` | wie `align.py` | `ksgl_align.json` | strengere Annahmeregeln, verwirft unsichere Strophen |

Ablauf:

```bash
python ksgl_convert.py            # -> hymns.js (HYMNS in index.html)
python ksgl_lyrics.py ksgl_txt    # -> ksgl_lyrics.json (LYRICS in index.html)
python accept.py                  # -> ksgl_align.json (SYL in index.html)
```

`ksgl_titel.md` ist das Titelverzeichnis der Seite als Markdown (Zeilen der Form `| Titel | Nr | [Text](…) | [Melodie](…/midi/001_038.mid) |`).

Das Einfügen von `HYMNS`, `LYRICS` und `SYL` in `index.html` wurde von Hand bzw. von der KI erledigt. Ein Skript dafür gibt es noch nicht.
