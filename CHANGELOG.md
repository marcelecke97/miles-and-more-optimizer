# Changelog

## 2.1.0 (15.11.2026)
- Neuer Skill `mm-optimizations`: 57 Optimierungshebel in vier Kategorien mit Bewertung 1 bis 5, Ertrag, Kosten, Aufwand, Häufigkeit, Eignung und Quelle.
- Katalog in `data/mm-levers.json`, erzeugt aus `tools/levers_src.py`. `tools/build_tracker.py` überträgt ihn in den Tracker.
- Tracker: Bereich „Alle Optimierungen“ mit Filter (Kategorie, Bewertung, nur passende, Sortierung), Abhaken mit Datum und Archiv „Erledigt“. Jährliche Hebel öffnen sich im neuen Jahr wieder.

## 2.0.0 (15.11.2026)
- Für alle nutzbar: keine persönlichen Annahmen mehr, Kontext kommt aus dem eigenen Tracker oder wird abgefragt (`references/profile.md`).
- Tracker v2: Profil, Kreditkarte mit Kosten und Willkommensbonus, geplanter Kartenwechsel, Prognose gestrichelt mit Jahresverlauf, Flüge mit Teilstrecken und Info-Hinweisen, Warnung bei knappem Statustermin.
- `mm-setup`: Screenshot oder Browser-Login, Profil, optional geplante Flüge.
- Kartentausch in 5.000er-Paketen.

## 1.x
- Erste Skills, Status-Tracker, Testlauf mit 25 Testfällen.
