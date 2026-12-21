# Changelog

## 3.3.0 (21.12.2026)
- Setup für Kollegen: Die Skills finden ihre Dateien jetzt auch im Claude-Chat. Jeder Skill-Ordner enthält eine Kopie von `references/`, `data/` und beim Setup die Cockpit-Vorlage (`skills/mm-setup/assets/cockpit.html`). Pfade über `${CLAUDE_SKILL_DIR}` statt `${CLAUDE_PLUGIN_ROOT}`.
- Neues Skript `tools/sync_skills.py` hält die Kopien gleich (`--check` zum Prüfen).
- Setup und Profil nutzen nur ein eigenes Cockpit (`mine`), nie ein geteiltes Cockpit einer anderen Person.
- Setup aktualisiert ein vorhandenes Cockpit per `publish_files` mit `slug`, die Daten bleiben erhalten. Fallback auf `publish_version`, wenn eine Datei nicht angehängt werden kann.
- README: Installation per ZIP, Update-Ablauf, Hinweis zu Pro und Claude Code, Pflege-Abschnitt.
- Cockpit: Such-Beschreibung im Kopf der Seite, sonst unverändert.

## 3.2.0 (21.12.2026)
- Cockpit vereinfacht: drei Bereiche statt sechs Reiter.
  - **Mein Stand:** Ring, Status, Meilen mit Wert, Kreditkarte, Prognose. Segment-Kacheln und Jahresverlauf entfallen.
  - **Jetzt tun:** Top 5 Hebel, Liste „Einmal einrichten“ (Shopping-Portal, Amazon, Payback, Kartentausch, App), Weg zum Status, Kartentausch und nächstes Kartenlevel. Alle 57 Hebel hinter „Alle Hebel anzeigen“.
  - **Flug buchen:** Prämiensuche, Meilen oder bar, Verbindungsvergleich und „Meine Flüge“ als ein Ablauf in vier Schritten.
  - Hilfe (früher Quick Guide) über „?“ oben rechts und in der Seitenleiste.
  - Screenshot-Import und „Sicherung und Übertragung“ liegen jetzt unter „Profil & Kontostand“.
  - Entfallen: Kartenvergleich aller Karten, „Frag Claude“, Jahresend-Check-Karte im Cockpit (bleibt als Skill), Filter im Flugbuch.
- Skills von 9 auf 5 zusammengelegt: `mm-status` (Statusplaner und Jahresend-Check), `mm-flight` (Buchungs-Check, Meilen je Flug, Meilen oder bar, Buchungsregeln), `mm-award-search`, `mm-optimizations`, `mm-setup`.
- Gespeicherte Daten bleiben unverändert. Ein zuletzt geöffneter alter Reiter wird auf den passenden neuen Bereich umgeleitet.

## 3.1.0 (21.12.2026)
- Jahreswechsel im Cockpit: Beim ersten Öffnen im neuen Jahr fragt ein Dialog, ob umgestellt werden soll. Mit Rückblick auf das Vorjahr (Points, QP, HCP, Flüge, Status).
- Beim Wechsel: Points, QP und HCP auf 0, erreichter Status wird mit Gültigkeit Ende Februar des übernächsten Jahres übernommen, Kartentausch wieder frei. Meilen, Kartenmeilen, Flugbuch und Profil bleiben.
- „Später“ blendet oben den Hinweis „Jahreswechsel offen“ ein. Rückblicke bleiben unter „Profil & Kontostand“ abrufbar.
- Gültigkeitsdatum wird berechnet statt fest „28.02.“ (Schaltjahr 2028).
- Datum nach lokaler Zeit statt UTC.
- Leeres Cockpit verweist auf `/mmsetup` und „Sicherung und Übertragung“.
- Regeln zum Jahreswechsel in `data/mm-rules.json`.

## 3.0.0 (16.11.2026)
- Neuer Befehl `/mmsetup`: Cockpit sofort anlegen, eine gebündelte Frage-Runde, Kontostand per Screenshot oder Browser, Bestätigung, fertig.
- Tracker wird zum **Miles & More Cockpit** im Miles & More Farbschema mit sechs Reitern: Dashboard, Flugbuch & Daten, Kreditkarten, Tools, Meilen optimieren, Quick Guide.
- Dashboard: Ring mit Points, QP und HCP (nur Kontostand), Kacheln ohne Dopplungen, Kreditkarte mit automatischem Wechsel zur Statuskarte, Prognose mit „erreicht“-Anzeige, Jahresverlauf mit durchgezogener Linie bis heute.
- Flugbuch: Filter, Status geplant, geflogen und gutgeschrieben, Archiv mit „Zurückholen“, geflogene Segmente nach Airline-Gruppe.
- Kreditkarten-Cockpit: Kartenvergleich (MyFlex bis HON Circle), Kartentausch-Fortschritt, Nutzungstipps, nächstes Kartenlevel mit Bewertung.
- Tools: Plugin-Workflows mit Eingabe im Cockpit, Screenshot-Setup, Prämiensuche und Fragen über Claude im Artifact.
- „Sicherung und Übertragung“ ersetzt „Daten importieren oder exportieren“, mit Erklärung.
- „Member“ statt „ohne Status“.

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
