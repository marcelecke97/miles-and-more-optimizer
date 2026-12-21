# Nutzerprofil: woher die Skills den Kontext holen

Das Plugin kennt den Nutzer nicht von selbst. Jeder Skill, der Status, Heimatflughafen oder Kreditkarte braucht, holt den Kontext in dieser Reihenfolge:

1. **Aus dem eigenen Tracker** (claude.ai mit Artifact-Tools): `list_artifacts` mit query „Miles & More Cockpit“ (alter Name: „Miles & More Status-Tracker“), nur Einträge mit `mine` (nie ein geteiltes Cockpit einer anderen Person), dann `db_get` mit dessen slug und Pfad `tracker/state`. Relevante Felder:
   - `status` (`BASE`, `FTL`, `SEN`, `HON`) und `statusValidUntil`
   - `profile.name`, `profile.home` (Heimatflughafen), `profile.card`, `profile.cardPlan`
   - `baseline` (Points, QP, HCP im Konto), `miles`, `cardMiles`
   - `entries`: Flüge und Gutschriften mit `state` `planned`, `flown` (geflogen, nicht gutgeschrieben) oder `credited` (im Archiv, Werte stecken schon in `baseline`)
   - `levers.done` (erledigte Optimierungen), `flightStats` (geflogene Segmente nach Airline-Gruppe)
   - `history`: ein Rückblick je abgeschlossenem Jahr (`year`, `p`, `q`, `h`, `reached`, `statusAfter`, `validUntil`). Ist `year` im Zustand älter als das laufende Jahr, steht der Jahreswechsel noch aus: Werte als Vorjahr behandeln und auf den Jahreswechsel im Cockpit hinweisen.
2. **Aus einem eingefügten Tracker-Export** (JSON mit `state` und `summary`).
3. **Aus dem Gespräch:** was der Nutzer in dieser Unterhaltung gesagt hat.
4. **Nachfragen**, aber nur, was für die Antwort wirklich nötig ist. Höchstens zwei Fragen.
5. **Annahme**, wenn eine Frage den Fluss stört: dann klar markiert, z. B. „Annahme: ohne Status, Faktor 4“.

Gibt es kein Cockpit, einmal am Ende der Antwort `/mmsetup` anbieten: „Soll ich dir dein persönliches Miles & More Cockpit einrichten?“

## Was davon abhängt

| Feld | Wofür | Wenn unbekannt |
|---|---|---|
| Status am Flugdatum | Meilenfaktor (4 ohne Status, 6 bzw. 5 mit Status) | Fragen oder mit 4 rechnen und 6 als Vergleich nennen |
| Heimatflughafen | Zubringer, Abflughafen-Vergleich | Fragen. Prämiensuche trotzdem ab FRA, MUC, ZRH, VIE |
| Kreditkarte | Kartentausch, Willkommensbonus | Hebel nennen, aber als „mit Gold- oder Statuskarte“ kennzeichnen |
| Ziel-Status | Statusplanung | Nächster Status über dem aktuellen |
| Wer zahlt Tickets und Extras | Buchungs-Check | Fragen oder „Annahme: Firma zahlt Ticket, du zahlst Extras“ |

## Ansprache

Den Nutzer mit „du“ ansprechen. Den Vornamen aus `profile.name` nur zur Begrüßung nutzen, nicht in jedem Satz. Antworten in der Sprache des Nutzers, Beträge in Euro (siehe `output.md`).
