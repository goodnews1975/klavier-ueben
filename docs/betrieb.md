# Betrieb: App bereitstellen

Am PC genügt es, `index.html` in Chrome zu öffnen. Für ein Android-Tablet muss die App von einer **https-Adresse** kommen, sonst gibt Chrome das Klavier nicht frei. Dafür gibt es zwei Wege.

## Weg 1: GitHub Pages (am einfachsten)

1. Dieses Repository auf GitHub anlegen.
2. **Settings → Pages → Build and deployment:** Source „Deploy from a branch“, Branch `main`, Ordner `/ (root)`.
3. Nach kurzer Zeit ist die App unter `https://<benutzername>.github.io/<repository>/` erreichbar.

Die Seite ist dann öffentlich. In der Datei stehen keine persönlichen Daten: Namen und Fortschritt liegen nur im Browser des Geräts.

## Weg 2: im eigenen Netz mit Docker

Die App ist eine statische Seite. Ein einfacher nginx-Container genügt. Die Datei `docker-compose.yml` im Repository gibt nur die vier Dateien der App frei (`index.html`, `manifest.json`, die beiden Icons), nicht `docs/`, `tools/` oder `.git/`.

```bash
git clone https://github.com/<benutzername>/klavier-ueben.git
cd klavier-ueben
docker compose up -d
```

Danach antwortet die App unter `http://<server-ip>:8766`. Für das Tablet braucht es noch https, z. B. über einen Reverse Proxy (Nginx Proxy Manager, Caddy, Traefik) mit einem Zertifikat für einen eigenen Namen wie `klavier.example.net`. Wer die App nicht ins Internet stellen will, beschränkt den Zugriff im Proxy auf das Heimnetz.

Getestet: Raspberry Pi 5 mit Docker, nginx:alpine, davor Nginx Proxy Manager mit Wildcard-Zertifikat und Zugriffsliste nur fürs Heimnetz.

## Update

- **GitHub Pages:** neue `index.html` hochladen (commit + push).
- **Docker:** im Ordner `git pull` oder die Datei ersetzen. Ein Neustart des Containers ist nicht nötig.
- Vor dem Update im Eltern-Bereich **„Fortschritt exportieren“**. Der Fortschritt bleibt normalerweise erhalten, weil er im Browser an der Adresse hängt und die Adresse gleich bleibt.
- Auf dem Tablet die Seite einmal neu laden.

## Fortschritt auf ein anderes Gerät bringen

Der Fortschritt hängt an der Adresse, unter der die App geöffnet wurde. Eine als Datei geöffnete App, eine GitHub-Pages-Adresse und eine eigene Adresse haben je einen eigenen Speicher.

1. Altes Gerät: Eltern-Bereich → „⬇️ Fortschritt aller Spieler exportieren“. Es entsteht `klavier-fortschritt-JJJJ-MM-TT.json`.
2. Datei aufs neue Gerät kopieren.
3. Neues Gerät: Eltern-Bereich → „⬆️ Fortschritt importieren“. Das ersetzt alle Spieler auf diesem Gerät.
