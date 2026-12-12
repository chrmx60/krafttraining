# Krafttraining

Persönlicher Krafttraining-Tracker als Web-App für das iPhone (zum Home-Bildschirm hinzufügen).
Alle Trainingsdaten bleiben lokal auf dem Gerät; dieses Repository enthält nur den Code der App.

- `index.html`: die komplette App
- `sw.js`, `manifest.webmanifest`, `icon-*.png`: Offline-Betrieb und Homescreen-Icon
- `tools/build_pwa.py`: erzeugt diese Dateien aus der Quell-`index.html`

## Installieren (iPhone)

1. In **Safari** öffnen: https://chrmx60.github.io/krafttraining/
2. Teilen-Symbol → **Zum Home-Bildschirm** → Hinzufügen.
3. Ab jetzt die App über das Icon starten. Daten aus Safari und aus der Homescreen-App sind getrennt; Backups gehen über Einstellungen → Daten kopieren / Backup einfügen.
