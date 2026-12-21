---
name: mm-optimizations
description: Zeigt alle Miles & More Optimierungsmöglichkeiten als bewerteten Katalog (Status-Points und QP, Meilen sammeln, Meilen einlösen, Kreditkarte), gefiltert nach dem Profil des Nutzers, mit Erledigt-Status aus dem Tracker. Verwenden bei "Was kann ich noch optimieren?", "Zeig mir alle Möglichkeiten", "Welche Hebel habe ich noch nicht genutzt?", "Was lohnt sich für mich?" oder um Hebel als erledigt abzuhaken.
---

# Alle Optimierungen

**Ausgabe:** Vor dem Antworten `${CLAUDE_SKILL_DIR}/references/output.md` lesen und anwenden. Kontext laut `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Dateien:** Alle Pfade in diesem Skill gelten relativ zu seinem eigenen Ordner (`${CLAUDE_SKILL_DIR}`). Im Claude-Chat liegt dieser Ordner in der Sandbox, die Dateien sind also dort, auch ohne Plugin-Hauptordner.

Katalog: `${CLAUDE_SKILL_DIR}/data/mm-levers.json` (57 Hebel, Stand im Feld `_meta.last_verified`). Jeder Hebel hat `id`, `cat`, `title`, `what`, `gain`, `cost`, `rating` (1 bis 5), `effort`, `freq`, `requires`, optional `until`, `source`, `confidence`.

## Ablauf

1. **Profil und Erledigtes holen** (siehe `references/profile.md`). Im Tracker-Zustand stehen erledigte Hebel unter `levers.done` als `{ "<id>": "<Datum>" }`. Jährliche Hebel (`freq` = „jährlich“) gelten nur im Jahr des Datums als erledigt.
2. **Eignung je Hebel bestimmen** aus `requires`:
   - `flight`: nur relevant, wenn der Nutzer fliegt oder Flüge plant.
   - `card`: nur mit einem der genannten Kartentypen (`profile.card`).
   - `cardNone`: nur ohne Miles & More Karte der Deutschen Bank in den letzten 12 Monaten.
   - `status`: nur mit einem der genannten Status.
   - `minQP`: erst ab so vielen QP im Jahr (Prognose zählt).
   - `statusOrPlanned`: Status vorhanden oder `profile.cardPlan` gesetzt.
   - `until`: nach diesem Datum abgelaufen. Den Hebel dann als „abgelaufen, auf neue Aktion achten“ zeigen.
3. **Filtern** nach dem, was der Nutzer fragt: Kategorie, Mindestbewertung, „nur passende“, „nur offene“. Ohne Angabe: offene und passende Hebel, sortiert nach Bewertung, dann Aufwand.
4. **Persönlich gewichten:** Fehlen QP für den Ziel-Status, Hebel mit Tag `qp` nach oben. Ist der Status sicher, Meilen- und Einlöse-Hebel nach oben.

## Ausgabe

- Ein Satz zum Stand: „Von 57 Hebeln passen X zu dir, Y hast du schon erledigt.“
- Kleine Grafik: Balken offene vs. erledigte Hebel je Kategorie.
- Tabelle der Top-Hebel (max. 10): Bewertung als ★, Titel, Ertrag, Kosten, Aufwand, Häufigkeit.
- Darunter, gruppiert: „Passt gerade nicht“ mit Grund (z. B. „braucht Gold-Karte“) und „Abgelaufen“. Nur auf Nachfrage vollständig.
- Hebel mit `confidence` LIKELY oder CHECK als „bitte prüfen“ kennzeichnen. Quelle verlinken.

## Abhaken

Sagt der Nutzer, dass er etwas schon macht oder erledigt hat:
1. Passende `id` aus dem Katalog nennen und bestätigen lassen.
2. claude.ai: `db_get` auf `tracker/state`, dann `db_write` mit `levers.done.<id> = "<heutiges Datum>"`, alles andere unverändert. Version beachten.
3. Ohne Artifact-Tools: Hinweis, dass im Cockpit unter „Jetzt tun“ → „Alle Hebel anzeigen“ der Haken gesetzt werden kann.

Nichts abhaken, was der Nutzer nicht bestätigt hat.

## Pflege

Nur für die Pflege im Repo, nicht im Chat: Der Katalog wird aus `tools/levers_src.py` im Plugin-Hauptordner erzeugt. Neue Hebel dort ergänzen, dann `python3 tools/levers_src.py`, `python3 tools/build_tracker.py` und `python3 tools/sync_skills.py` ausführen, damit Tracker, Daten und die Kopien in den Skill-Ordnern gleich bleiben.
