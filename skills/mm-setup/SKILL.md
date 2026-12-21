---
name: mm-setup
description: Richtet das persönliche Miles & More Cockpit ein und hält es aktuell - legt das Cockpit an (Mein Stand, Jetzt tun, Flug buchen), übernimmt den echten Kontostand per Screenshot oder Browser-Login (Claude liest nur ab), fragt Profil und Kreditkarte ab und trägt optional geplante und geflogene Flüge ein. Verwenden bei /mmsetup, "Richte mein Miles & More Cockpit ein", "Richte meinen Tracker ein", "Kontostand übernehmen", "Cockpit aktualisieren" oder beim ersten Einsatz des Plugins.
---

# Setup: persönliches Miles & More Cockpit

**Ausgabe:** Vor dem Antworten `${CLAUDE_SKILL_DIR}/references/output.md` lesen und anwenden. Kontext laut `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Dateien:** Alle Pfade in diesem Skill gelten relativ zu seinem eigenen Ordner (`${CLAUDE_SKILL_DIR}`). Im Claude-Chat liegt dieser Ordner in der Sandbox, die Dateien sind also dort, auch ohne Plugin-Hauptordner.

Ziel: In wenigen Minuten ein fertiges Cockpit mit dem echten Stand des Nutzers. **Nie erfundene, geschätzte oder Beispielwerte eintragen.** Was nicht sicher abgelesen oder genannt wurde, bleibt leer und wird genannt.

Tempo-Regeln:
- Sofort loslegen. Das Cockpit wird ohne Rückfrage angelegt.
- Alle Fragen einer Runde gebündelt in **einem** AskUserQuestion-Aufruf (bis zu vier Fragen), nie einzeln nacheinander.
- Hat der Nutzer schon Screenshots angehängt oder Werte genannt, diese sofort nutzen und nicht noch einmal fragen.
- Insgesamt höchstens zwei Frage-Runden vor dem Bestätigen.

## 1. Cockpit anlegen (ohne Rückfrage)

**claude.ai mit Artifact-Tools:**
1. `list_artifacts` mit query „Miles & More Cockpit“, danach mit „Miles & More Status-Tracker“ (alter Name). **Nur Einträge mit `mine` zählen.** Ein Cockpit, das jemand anderes geteilt hat (`shared`), nie verwenden, nie lesen und nie überschreiben. Es gehört der anderen Person und enthält deren Daten. Gibt es ein eigenes, dieses nehmen und auf die aktuelle Version bringen: `get_artifact` für `version`, dann `publish_files` mit `slug`, `base_version` und `${CLAUDE_SKILL_DIR}/assets/cockpit.html` als `index.html`. Die gespeicherten Daten bleiben dabei erhalten. Weiter mit Schritt 3.
2. Sonst neu: `publish_files` mit `${CLAUDE_SKILL_DIR}/assets/cockpit.html` als `index.html`, Titel „Miles & More Cockpit“, Icon „chart“. Lehnt `publish_files` die Datei ab, den Inhalt der Datei lesen und mit `publish_version` (gleicher Titel und Icon) anlegen.
3. Danach `read_declaration` und `declare_capabilities` mit:
   ```json
   {"db":{"rules":[{"path":"","read":"owner","write":"owner"}]},
    "sample":{"images":true},
    "mcp":{"servers":[{"server":"seats-aero","tools":["get_flights"]}]}}
   ```
   `db` speichert den Stand nur für den Besitzer, `sample` erlaubt den Screenshot-Import unter „Profil & Kontostand“, `mcp` die Prämiensuche. Heißt der Seats.aero Connector im Konto anders, den Namen anpassen.
4. Ein neues Cockpit ist leer und zeigt nur eine Anleitung.

**Claude Code oder ohne Artifact-Tools:** `${CLAUDE_SKILL_DIR}/assets/cockpit.html` in den Arbeitsordner kopieren und zum Öffnen im Browser anbieten. Daten kommen per Sicherungstext (Schritt 5). Die Tools für Screenshot, Suche und Fragen laufen dort nicht, die Rechner schon.

Dem Nutzer in einem Satz sagen, dass das Cockpit angelegt ist, dann direkt Schritt 2.

## 2. Eine Frage-Runde

Ein AskUserQuestion-Aufruf mit diesen Fragen (weglassen, was schon bekannt ist):

1. **Kontostand übernehmen** (Header „Kontostand“):
   - „Screenshot hochladen (empfohlen)“: 1 bis 3 Bilder aus der Miles & More App oder von miles-and-more.com, Startseite und Statusseite.
   - „Login im Browser“: Claude öffnet miles-and-more.com, du loggst dich selbst ein, Claude liest nur ab. Nur anbieten, wenn ein Browser-Tool vorhanden ist.
   - „Später selbst eintragen“: im Cockpit über „Profil & Kontostand“ (selbst eintragen oder Screenshot).
2. **Kreditkarte** (Header „Karte“): keine / MyFlex / Blue / Gold / Gold Business / Statuskarte (FTL, Senator, HON). Davon hängen Kartentausch, Willkommensbonus und das Kreditkarten-Cockpit ab.
3. **Heimatflughafen** (Header „Flughafen“): zwei bis drei naheliegende Optionen, falls bekannt, sonst Freitext über „Other“.
4. **Geplante Flüge** (Header „Flüge“): „Ja, ich schicke Buchungen“ / „Später“.

Antwortet der Nutzer nicht (unbeaufsichtigter Lauf), Screenshot-Weg annehmen und das oben im Text sagen.

## 3. Kontostand ablesen

**Screenshot:** Um App-Startseite (Meilen, Points, Status) und Statusseite (Points, QP, HON Circle Points, gültig bis) bitten. Unscharfe Zahlen nicht raten, nachfragen.

**Browser:**
1. Vorher den passenden Browser-Skill laden (`chrome-browser` oder `built-in-browser`).
2. https://www.miles-and-more.com öffnen: „Bitte logge dich jetzt selbst ein und sag Bescheid.“
3. **Nie** nach Passwort, PIN, Servicekartennummer oder 2FA-Code fragen und nichts davon eintippen.
4. Nur lesen: Kontoübersicht, Statusseite, Kontoauszug des Jahres, „Aktuelle Buchungen“.
5. Nichts anklicken, was etwas auslöst: kein Meilentausch, keine Buchung, keine Upgrade-Anfrage, keine Profiländerung, keine Downloads.

Abzulesen: Qualifikationsjahr, aktueller Status, Status gültig bis, Points, QP, HON Circle Points, Meilenstand, Vorname (nur aus der Begrüßung).

Bei Gold oder Gold Business ohne Status in derselben Antwort kurz fragen, ob der Wechsel zur Frequent Traveller Karte geplant ist, sobald der Status steht (5,41 statt 11,50 € pro Monat). Bei Kartenbesitz nach Kartenumsatz-Meilen und genutztem Kartentausch fragen, ungefähr reicht.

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
| Kreditkarte / Kartenmeilen / Tausch genutzt | ‹Werte oder „fehlt“› | |

Darunter **Fehlt:** Liste. Dann: „Passt das? Soll ich es eintragen?“

## 5. Ins Cockpit schreiben

Zustand im Dokument `tracker/state`. Werte sind Platzhalter, eingetragen werden nur bestätigte:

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
  "levers": { "done": {} },
  "history": [],
  "started": true,
  "source": "Screenshot TT.MM.JJJJ"
}
```

- `status`: `BASE` (Member), `FTL`, `SEN`, `HON`. `target`: nächster Status über dem aktuellen, bei HON `SEN` zur Requalifikation.
- `statusValidUntil`: ISO-Datum.
- `profile.card`: `none`, `myflex`, `blue`, `gold`, `gold_business`, `status`, `other` oder `""`.
- `profile.cardNew`: true, wenn in den letzten 12 Monaten keine Miles & More Karte der Deutschen Bank.
- `profile.cardExchangeUsed`: genutzte 5.000er-Pakete dieses Jahr (0 bis 5).
- `profile.cardPlan`: `status`, wenn von Gold zur Statuskarte gewechselt werden soll, sonst `""`. Das Cockpit zeigt dann automatisch die neue Karte, sobald der Status eingetragen ist.
- `baseline`: nur bereits gutgeschriebene Werte des laufenden Jahres.
- `history`: Rückblicke abgeschlossener Jahre, schreibt das Cockpit beim Jahreswechsel selbst. Nicht verändern.
- `levers.done`: erledigte Optimierungen `{ "<id>": "<Datum>" }`, IDs aus `data/mm-levers.json`. Nur abhaken, was der Nutzer bestätigt.

**claude.ai:** Erst `db_get` (Pfad `tracker/state`). Ist schon ein Stand da: Kontostand und Profil aktualisieren, Einträge, Haken und `history` behalten. Ist `year` älter als das laufende Jahr, den Nutzer bitten, das Cockpit einmal zu öffnen und den Jahreswechsel zu bestätigen. Erst danach den neuen Kontostand eintragen, sonst landen die neuen Werte im alten Jahr. Dann `db_write` (merge, mit `ifVersion`) plus `"updatedAt"`.

**Sonst:** Den vollständigen Zustand als JSON in einem Codeblock ausgeben: Cockpit öffnen → „Profil & Kontostand“ → „Sicherung und Übertragung“ → Text einfügen → „Einspielen“.

## 6. Optional: Flüge

**Geplante Flüge** aus „Aktuelle Buchungen“, Buchungsbestätigungen oder Angaben. **Jede Teilstrecke einzeln mit der durchführenden Airline**, weil nur Lufthansa Group und Miles & More Airlines QP bringen.

```json
{"id":"<zufällig 8 Zeichen>","kind":"flight","date":"2026-12-05","route":"HAM-MUC-JFK","cabin":"Y",
 "segments":[{"from":"HAM","to":"MUC","airline":"LH","region":"cont"},{"from":"MUC","to":"JFK","airline":"LH","region":"inter"}],
 "ticketAirline":"LH","fare":0,"co2":0,"green":false,"mm":true,"milesOverride":null,"state":"planned"}
```

- `region`: `cont` innerhalb einer Miles & More Region, `inter` zwischen Regionen.
- Airline-Codes: LH, LH-City, LX, OS, SN, EN, OU, LO, AZ, 4Y, EW, LG, WK (mit QP) sowie UA, AC, NH, CA, SQ, TK, TP, TG, SA-OTHER (nur Points).
- `fare`: Flugpreis ohne Steuern, bei Hin- und Rückflug auf einem Ticket nur bei einer Richtung. Unbekannt: 0.
- `state`: `planned`. Geflogen, aber nicht gutgeschrieben: `flown`. Gutgeschriebene Flüge nicht anlegen, sie stecken in `baseline`.

**Bereits geflogene Segmente des Jahres** (optional, z. B. aus einem Flighty-Screenshot „Top Airlines“) als Zählung:

```json
"flightStats": {"year": 2026, "lh": 0, "group": 0, "star": 0, "none": 0, "source": "Flighty TT.MM.", "asOf": "JJJJ-MM-TT"}
```

`lh` = Lufthansa, `group` = übrige Lufthansa Group und QP-Airlines, `star` = Star Alliance Partner (nur Points), `none` = zählt nicht (z. B. Ryanair, Vueling, SAS seit 2024 nicht mehr Star Alliance). Unsichere Zuordnungen nennen.

Vor dem Schreiben die Flüge als kurze Liste zeigen und bestätigen lassen. Dubletten (gleiches Datum und gleiche Strecke) nicht doppelt anlegen.

## 7. Abschluss

- Ein Satz zum Ergebnis, z. B. „Mit deinen Flügen erreichst du Frequent Traveller am 12.12.“
- Kleine Grafik laut `references/output.md`: Points und QP gegen die Zielschwelle.
- Kurz die drei Bereiche nennen: Mein Stand, Jetzt tun, Flug buchen. Hilfe über „?“ oben rechts.
- Ein nächster Schritt, der zum Profil passt, z. B. Kartentausch, Willkommensbonus oder „Was kann ich noch optimieren?“.

## Datenschutz

- Nicht übernehmen oder wiederholen: Servicekartennummer, Kreditkartennummer, Adresse, Geburtsdatum, Buchungscodes. Stehen sie auf einem Screenshot, ignorieren.
- Nur den Vornamen speichern.
- Keine Werte im Gedächtnis speichern, außer der Nutzer bittet ausdrücklich darum.
