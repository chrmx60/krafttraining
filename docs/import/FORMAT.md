# Austauschformat „krafttracker-plaene“, Version 1

Mit diesem Format lassen sich Programme, Pläne und Blöcke in die App laden und teilen. Trainingsdaten, Rekorde und Notizen zu Sätzen sind nie enthalten.

## So bekommen Freunde ihre Pläne in die App

1. In der App: „Neuer Plan“ → „Ja, ich habe einen“ → „Auf meinem Handy“ oder „Auf Papier“ → „ChatGPT öffnen“. Die Vorlage wird dabei kopiert.
2. Die Vorlage in die KI einfügen und Screenshots, Fotos oder Text des alten Plans anhängen.
3. Die KI zeigt jeden Trainingstag so, wie sie ihn gelesen hat, und fragt, ob das stimmt.
4. Ihre letzte Nachricht kopieren und in der App auf „Plan einfügen“ tippen. Nach der Vorschau zeigt die App Tag für Tag die vorgeschlagenen Ersatzübungen. Erst am Ende wird der Plan angelegt. Das lässt sich direkt danach rückgängig machen.

Teilen geht umgekehrt: Pläne → „Pläne teilen“ erzeugt eine Datei oder einen Text im selben Format.

## Aufbau

```json
{
  "format": "krafttracker-plaene",
  "version": 1,
  "program": { "name": "Push Pull Beine" },
  "plans": [
    {
      "name": "Push A",
      "blocks": [
        {
          "name": "Brust",
          "exercises": ["Bankdrücken", { "name": "Brustpresse", "sets": 4, "reps": "10–15" }],
          "warmup": 1, "sets": 3, "reps": "8–12", "rest": 120, "adaptive": false
        }
      ]
    }
  ],
  "blocks": []
}
```

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `format` | ja | immer `"krafttracker-plaene"` |
| `version` | ja | immer `1` |
| `program.name` | nein | Wenn vorhanden, entsteht ein neues Programm, das aktiv wird. Ohne `program` landen die Pläne im aktiven Programm. |
| `plans[]` | `plans` oder `blocks` | Trainingstage, max. 50. `name` (Pflicht), `blocks[]` (Pflicht, max. 40) |
| `blocks[]` (oben) | `plans` oder `blocks` | einzelne Blöcke als Vorlagen, ohne Plan, max. 200 |
| Block `name` | ja | Muskelgruppe in einfachen Worten, z. B. „Brust“, max. 80 Zeichen |
| Block `exercises[]` | ja | 1–30 Übungen, als Text oder Objekt. Mehrere Übungen bedeuten Alternativen. |
| Block `warmup` | nein | Aufwärmsätze 0–10, Standard 0 |
| Block `sets` | nein | Arbeitssätze 0–20, Standard 3 |
| Block `reps` | nein | Ziel-Wdh. als Text, z. B. `"8–12"` (Bindestrich wird zu Halbgeviertstrich) |
| Block `rest` | nein | Pause in Sekunden 0–900, Standard aus den Einstellungen |
| Block `adaptive` | nein | letzter Arbeitssatz adaptiv (eGym) |
| Übung `name` | ja | max. 80 Zeichen. Gleiche Namen (ohne Groß-/Kleinschreibung) werden mit vorhandenen Übungen zusammengeführt. |
| Übung `type` | nein | `weight` (Standard), `reps`, `assist`, `carry`, `time`. Unbekannte Arten werden zu `weight`, mit Hinweis. |
| Übung `note` | nein | dauerhafte Übungsnotiz, max. 300 Zeichen. Überschreibt keine vorhandene Notiz. |
| Übung `muscle` | nein | Muskelgruppe (Hauptmuskel): `brust`, `ruecken`, `schultern`, `bizeps`, `trizeps`, `unterarme`, `bauch`, `quads`, `hams`, `gesaess`, `adduktoren`, `waden`, `ganzkoerper`, `ausdauer`. Gilt nur für neu angelegte Übungen; unbekannte Werte werden mit Hinweis ignoriert. |
| Übung `alternatives` | nein | Vorschläge für Ersatzübungen, als Text oder Objekt mit `name`, `type`, `muscle`. Es zählen höchstens drei. Sie werden erst nach der Auswahl in der App zu Übungen des Blocks. Fehlt `type`, gilt bei `time` und `reps` die Art der Übung. |
| Übung `warmup`/`sets`/`reps`/`adaptive` | nein | eigene Sätze für diese Übung im Block |

## Verhalten beim Import

- Es wird nie etwas überschrieben oder gelöscht. Alles kommt neu dazu.
- Vorhandene Übungen werden über den Namen wiederverwendet. Eine archivierte Übung wird dabei wiederhergestellt. Die Art einer vorhandenen Übung bleibt unverändert.
- Unbekannte Namen landen im Schritt „Übungen zuordnen“. Die App schlägt passende vorhandene Übungen vor. Dafür vergleicht sie Namen tolerant: Groß- und Kleinschreibung, Umlaute, Satzzeichen, Plural sowie Synonyme Deutsch/Englisch (z. B. „Bench Press“ = „Bankdrücken“). Vorausgewählt ist nur ein eindeutiger Treffer derselben Art. Zusätze in Klammern (Gerät, Hersteller, Studio) gelten als echte Unterscheidung: „Dipmaschine“ wird nie automatisch „Dipmaschine (Gym80)“ zugeordnet. Bestehende Übungen werden nie von selbst zusammengelegt.
- Jede Zuordnung wird als Alias an der Übung gespeichert, damit derselbe Name beim nächsten Import automatisch erkannt wird.
- „KI-Vorlage kopieren“ hängt die Namen deiner vorhandenen Übungen an, damit die KI sie direkt verwendet.
- Doppelte Übungen, die schon existieren, lassen sich auf der Übungsseite über „Zusammenführen“ vereinen. Verlauf, Rekorde und Pläne wandern mit, es gibt Rückgängig.
- Ein Block, der inhaltlich genau einem vorhandenen Block entspricht, wird verknüpft statt doppelt angelegt.
- Gleichnamige Pläne oder Programme bekommen „(2)“, „(3)“ … angehängt.
- Vor dem Übernehmen wird der komplette Stand gesichert (Zahnrad → „Stand vor dem letzten Plan-Import wiederherstellen“, getrennt von der Sicherung beim Backup-Laden). Direkt danach gibt es außerdem „Rückgängig“.
- Vorhandene Übungen mit anderer Art und archivierte Übungen werden in der Vorschau als Hinweis genannt.
- Alle Namen werden als Text behandelt, HTML wird nie ausgeführt.
- Der Text darf Codeblöcke oder Erklärungen der KI enthalten. Stehen mehrere Pläne im Text, zählt der letzte vollständige.
- Ein vollständiges App-Backup wird erkannt und abgelehnt, mit Verweis auf „Backup laden“.

## Versionierung

`version` steigt nur bei inkompatiblen Änderungen. Neue optionale Felder kommen ohne Versionswechsel dazu und werden von älteren App-Ständen ignoriert.

## KI-Vorlage

Der Text steht in `KI-Vorlage.txt` und ist das, was die App für einen vorhandenen Plan in die Zwischenablage legt (ohne die Liste vorhandener Übungen).

## Muskelgruppen per KI (v11)
In der App unter Übungen → „Muskelgruppen zuordnen“ → „Liste für eine KI kopieren“. Antwortformat: `{ "format": "krafttracker-muskelgruppen", "version": 1, "exercises": [ { "name": "Bankdrücken", "group": "brust" } ] }`. Die Antwort füllt nur die Auswahlfelder vor; gespeichert wird erst mit „Übernehmen“.
