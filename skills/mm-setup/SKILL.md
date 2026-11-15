---
name: mm-setup
description: Richtet den persönlichen Miles & More Status-Tracker ein - Profil (Name, Heimatflughafen, Status, Kreditkarte), echter Kontostand per Screenshot-Upload oder Browser-Login (Claude liest nur ab) und optional geplante Flüge. Verwenden bei "Richte meinen Miles & More Tracker ein", "Kontostand übernehmen", "Daten aus Miles & More importieren", "Tracker aktualisieren", "geplante Flüge eintragen" oder beim ersten Einsatz des Plugins.
---

# Setup: persönlicher Tracker

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden. Kontext laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md`.

Ziel: Der Tracker zeigt den echten, persönlichen Stand. **Nie erfundene, geschätzte oder Beispielwerte eintragen.** Was nicht sicher abgelesen oder genannt wurde, bleibt leer und wird genannt.

Ablauf in vier Teilen: Tracker → Kontostand → Profil → optional geplante Flüge. Jeder Teil endet mit einer Bestätigung. Nicht mehr als zwei Fragen auf einmal stellen.

## 1. Tracker finden oder anlegen

**claude.ai mit Artifact-Tools:**
1. `list_artifacts` mit query „Miles & More Status-Tracker“. Gibt es einen eigenen, diesen nehmen.
2. Sonst: `publish_files` mit `${CLAUDE_PLUGIN_ROOT}/tracker/index.html` als `index.html`, Titel „Miles & More Status-Tracker“, Icon „chart“. Danach `declare_capabilities` mit `{"db":{"rules":[{"path":"","read":"owner","write":"owner"}]}}`.
3. Ein neuer Tracker ist leer und zeigt nur eine Anleitung.

**Claude Code oder ohne Artifact-Tools:** `${CLAUDE_PLUGIN_ROOT}/tracker/index.html` in den Arbeitsordner kopieren, im Browser öffnen lassen. Daten kommen per Import-Text (Teil 5).

## 2. Kontostand: Weg wählen lassen

Mit AskUserQuestion fragen, sonst kurz im Text. Genau diese zwei Optionen:

- **Screenshot hochladen:** Du lädst 1 bis 3 Bilder aus der Miles & More App oder von miles-and-more.com hoch. Schnell und ohne Login. Ich sehe nur, was auf den Bildern steht.
- **Login im Browser:** Ich öffne miles-and-more.com im Browser, du loggst dich selbst ein, ich lese nur ab. Vollständiger, auch geplante Flüge aus „Aktuelle Buchungen“. Braucht Claude in Chrome oder den Claude-Browser.

Ohne Browser-Tool nur den Screenshot-Weg anbieten und das in einem Satz sagen.

**Screenshot:** Um App-Startseite (Meilen, Points, Status) und Statusseite (Points, QP, HON Circle Points, gültig bis) bitten, optional „Aktuelle Buchungen“. Unscharfe Zahlen nicht raten, nachfragen.

**Browser:**
1. Vorher den passenden Browser-Skill laden (`chrome-browser` oder `built-in-browser`).
2. https://www.miles-and-more.com öffnen: „Bitte logge dich jetzt selbst ein und sag Bescheid.“
3. **Nie** nach Passwort, PIN, Servicekartennummer oder 2FA-Code fragen und nichts davon eintippen.
4. Nur lesen: Kontoübersicht, Statusseite, Kontoauszug des Jahres, „Aktuelle Buchungen“.
5. Nichts anklicken, was etwas auslöst: kein Meilentausch, keine Buchung, keine Upgrade-Anfrage, keine Profiländerung, keine Downloads.

Abzulesen: Qualifikationsjahr, aktueller Status, Status gültig bis, Points, QP, HON Circle Points, Meilenstand, Vorname (nur der Vorname aus der Begrüßung).

## 3. Profil abfragen

Was nicht schon abgelesen wurde, kurz fragen (AskUserQuestion, max. zwei Fragen je Runde):

1. **Vorname** (für die Begrüßung im Tracker) und **Heimatflughafen** (IATA, z. B. HAM).
2. **Miles & More Kreditkarte:** keine / Blue / Gold / Gold Business / Statuskarte / andere Karte. Kurz dazusagen, warum: Davon hängen Kartentausch und Willkommensbonus ab.
3. Nur wenn eine Karte vorhanden ist: **Kartenumsatz-Meilen** dieses und letztes Jahr (ungefähr reicht, dann als ungefähr kennzeichnen) und ob der **Kartentausch** dieses Jahr schon genutzt wurde (wie viele Meilen).
4. Nur bei Gold oder Gold Business ohne Status: ob ein Wechsel zur Frequent Traveller Karte geplant ist, sobald der Status erreicht ist.
5. Nur wenn keine Deutsche-Bank-Karte: Ob in den letzten 12 Monaten eine Miles & More Karte der Deutschen Bank bestand (Neukunden-Regel für den Willkommensbonus).

Bei „keine Karte“ die Angebote mit Kosten nennen, aus `data/mm-rules.json` → `credit_cards`, mit Stand-Datum und Antragsfrist. Keine Empfehlung erzwingen.

## 4. Bestätigen lassen

Eine Tabelle, bevor geschrieben wird:

| Feld | Wert | Quelle |
|---|---|---|
| Vorname | ‹Wert› | ‹Bild, Seite oder „von dir“› |
| Heimatflughafen | ‹Wert› | |
| Status / gültig bis | ‹Wert› | |
| Qualifikationsjahr | ‹Wert› | |
| Points / QP / HCP | ‹Werte› | |
| Meilenstand | ‹Wert› | |
| Kreditkarte | ‹Wert› | |
| Kartenumsatz-Meilen / Tausch genutzt | ‹Werte oder „fehlt“› | |

Darunter **Fehlt:** Liste. Dann: „Passt das? Soll ich es eintragen?“ In der Tabelle stehen nur abgelesene oder genannte Werte.

## 5. In den Tracker schreiben

Zustand (Dokument `tracker/state`, Version 2). Die Werte sind Platzhalter, eingetragen werden nur bestätigte:

```json
{
  "version": 2,
  "year": 2026,
  "status": "BASE",
  "statusValidUntil": "",
  "target": "FTL",
  "profile": { "name": "", "home": "", "card": "", "cardNew": false, "cardExchangeUsed": 0, "cardPlan": "" },
  "baseline": { "p": 0, "q": 0, "h": 0 },
  "miles": 0,
  "cardMiles": 0,
  "entries": [],
  "started": true,
  "source": "screenshot TT.MM.JJJJ"
}
```

- `status`: `BASE`, `FTL`, `SEN`, `HON`. `target`: nächster Status über dem aktuellen, bei HON `SEN` zur Requalifikation.
- `statusValidUntil`: ISO-Datum, z. B. `2028-02-29`.
- `profile.card`: `none`, `blue`, `gold`, `gold_business`, `status`, `other` oder `""` (unbekannt).
- `profile.cardNew`: true, wenn in den letzten 12 Monaten keine Deutsche-Bank-Karte.
- `profile.cardExchangeUsed`: genutzte 5.000er-Pakete dieses Jahr (0 bis 5).
- `profile.cardPlan`: `status`, wenn der Nutzer mit Erreichen des Status von Gold zur Statuskarte wechseln will (5,41 € statt 11,50 € pro Monat), sonst `""`.
- `baseline`: nur bereits gutgeschriebene Werte des laufenden Jahres. Gutgeschriebene Flüge nicht zusätzlich als Einträge anlegen.

**claude.ai:** Erst `db_get` (slug, Pfad `tracker/state`). Ist schon ein Stand da: fragen, ob ersetzt oder nur Kontostand und Profil aktualisiert werden (Einträge bleiben). Dann `db_write` mit dem vollständigen Zustand plus `"updatedAt"`.

**Sonst:** JSON in einem Codeblock ausgeben mit Anleitung: Tracker öffnen → „Daten importieren oder exportieren“ → einfügen → „Aus Textfeld importieren“.

## 6. Optional: geplante Flüge

Nach dem Eintragen fragen: „Willst du jetzt geplante Flüge eintragen? Dann zeigt der Tracker die Prognose gestrichelt. Geht auch später.“

Quellen: „Aktuelle Buchungen“ (Browser), Buchungsbestätigung (Screenshot oder Mail) oder Angaben des Nutzers. **Jede Teilstrecke einzeln mit der durchführenden Airline** erfassen, weil nur Flüge der Lufthansa Group und Miles & More Airlines QP bringen. Bei Codeshares zählt die durchführende Airline, nicht die Flugnummer.

Eintrag je Buchungsrichtung:

```json
{"id":"<zufällig 8 Zeichen>","kind":"flight","date":"2026-12-05","route":"JFK-MUC-HAM","cabin":"Y",
 "segments":[{"airline":"CA","region":"cont"},{"airline":"CA","region":"inter"},{"airline":"LH","region":"cont"}],
 "ticketAirline":"LH","fare":0,"co2":0,"green":false,"mm":true,"milesOverride":null,"state":"planned"}
```

- `region`: `cont` innerhalb einer Miles & More Region (z. B. Europa, oder CTS–HND innerhalb Asiens), `inter` zwischen Regionen.
- Airline-Codes: LH, LH-City, LX, OS, SN, EN, OU, LO, AZ, 4Y, EW, LG, WK (QP) sowie UA, AC, NH, CA, SQ, TK, TP, TG, SA-OTHER (nur Points).
- `ticketAirline`: wer das Ticket ausgestellt hat (für den Meilenfaktor).
- `fare`: Flugpreis ohne Steuern, nur wenn sichtbar oder genannt. Bei Hin- und Rückflug auf einem Ticket den Preis nur bei einer Richtung eintragen, sonst zählt er doppelt. Unbekannt: 0 und sagen, dass die Meilen fehlen.
- `cabin`: Y, W, J, F.
- Flüge vor dem heutigen Datum, die noch nicht gutgeschrieben sind: `"state":"flown"`.

Vor dem Schreiben die Flüge als kurze Liste zeigen (Datum, Strecke, Airlines je Teilstrecke, Kabine) und bestätigen lassen. Dann in `entries` ergänzen, bestehende Einträge behalten, Dubletten (gleiches Datum und gleiche Strecke) nicht doppelt anlegen.

## 7. Abschluss

- Link zum Tracker und ein Satz zum Ergebnis, z. B. „Mit deinen Flügen erreichst du Frequent Traveller am 19.11.“
- Kleine Grafik laut `references/output.md`: Points und QP gegen die Zielschwelle, Prognose gestrichelt.
- Ein nächster Schritt, z. B. Kartentausch oder Willkommensbonus, wenn das zum Profil passt, oder `mm-status-planner`.

## Datenschutz

- Nicht übernehmen oder wiederholen: Servicekartennummer, Kreditkartennummer, Adresse, Geburtsdatum, Buchungscodes. Stehen sie auf einem Screenshot, ignorieren.
- Nur den Vornamen speichern.
- Keine Werte im Gedächtnis speichern, außer der Nutzer bittet ausdrücklich darum.
