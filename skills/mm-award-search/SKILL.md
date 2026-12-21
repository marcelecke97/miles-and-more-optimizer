---
name: mm-award-search
description: Prämienflug-Verfügbarkeit für Miles & More finden (Lufthansa, SWISS, Austrian und Star Alliance Partner) über den offiziellen Seats.aero MCP-Server. Verwenden bei Fragen nach freien Prämienplätzen, günstigen Prämientagen oder Business/First mit Meilen.
---

# Miles & More Prämiensuche

**Ausgabe:** Vor dem Antworten `${CLAUDE_SKILL_DIR}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen und Kreditkarte laut `${CLAUDE_SKILL_DIR}/references/profile.md` holen.

**Dateien:** Alle Pfade in diesem Skill gelten relativ zu seinem eigenen Ordner (`${CLAUDE_SKILL_DIR}`). Im Claude-Chat liegt dieser Ordner in der Sandbox, die Dateien sind also dort, auch ohne Plugin-Hauptordner.

Sucht Prämienplätze, die mit Miles & More Meilen buchbar sind. Basis ist der Seats.aero MCP-Server (`seats-aero`), den dieses Plugin mitbringt. Regeln und Werte stehen in `${CLAUDE_SKILL_DIR}/data/mm-rules.json`.

## Zugang

| Situation | Weg |
|---|---|
| Standard (kein Abo) | MCP anonym. Cache-Daten, Abflug max. 60 Tage im Voraus, 50 Treffer je Abfrage, 1.000 Anfragen pro Tag und IP |
| Konkrete Langstrecke mit mehr als 60 Tagen Vorlauf | Den Nutzer fragen, ob er Seats.aero Pro für einen Monat aktivieren will. Dann `/mcp` → `seats-aero` → Authenticate |
| `SEATS_AERO_API_KEY` gesetzt | Partner API per curl (siehe unten) |

Zuerst immer `get_capabilities` aufrufen. Das zeigt, ob der Nutzer angemeldet ist und welches Zeitfenster gilt. Nie nach Passwort oder Token fragen. Live-Suchen und Alerts verbrauchen sein Kontingent, also vorher nachfragen.

## Suchstrategie für Miles & More

1. **Programm filtern:** `programs: ["lufthansa"]` für die Miles & More Quelle. Für Partner mit fester Prämientabelle zusätzlich `united` und `aeroplan` als Signal abfragen. Was dort als Saver-Platz bei einer Star Alliance Airline auftaucht, ist oft auch über Miles & More in Klasse X/I/O buchbar.
2. **Abflughäfen:** Seats.aero erfasst Miles & More vor allem ab FRA, MUC, ZRH und VIE. Regionale Flughäfen (z. B. HAM, DUS, BER) sind kaum abgedeckt. Deshalb ab den Hubs suchen und den Zubringer ab dem Heimatflughafen (`profile.home`) separat einplanen.
3. **`max_stops` setzen:** Standard ist 0 (nur Nonstop). Für Umsteigeverbindungen explizit erhöhen.
4. **Kabine:** `business` oder `first` für hohe Meilenwerte. Economy-Prämien lohnen sich selten (Ø 0,7 Cent je Meile).
5. **Dynamische Preise:** LH, LX, OS, Discover und Air Dolomiti sind dynamisch bepreist. Seats.aero filtert teure dynamische Prämien standardmäßig aus. Mit Pro `include_filtered=true` (Partner API) oder `show_dynamic_pricing=true` (Live) setzen, sonst fehlen Treffer.
6. **Frische:** `minutes_old` prüfen. Ältere Werte als 24 Stunden als unsicher markieren.

## Ergebnis prüfen, bevor der Nutzer handelt

- `get_flights` liefert keinen direkten Suchlink. Keinen Link erfinden. Stattdessen den Gegenprüfweg nennen: seats.aero mit Programm „Lufthansa Miles & More“ und Strecke, plus Kalendersuche auf miles-and-more.com. Liefert ein Tool doch eine URL, diese mitgeben.
- Gesamtstrecke inkl. Zubringer auf miles-and-more.com nachsuchen. Manche Langstrecken-Prämien verschwinden, sobald ein Zubringer dazukommt.
- Steuern und Zuschläge sind in bar zu zahlen. Seats.aero liefert sie in USD (bei Aeroplan in CAD). Mit dem EZB-Kurs in Euro umrechnen (siehe `references/output.md`) und als „X Meilen + ca. Z €“ angeben, USD-Betrag und Kursdatum klein dahinter. Den verbindlichen Euro-Betrag zeigt miles-and-more.com.
- Regionale Flughäfen liefern bei Seats.aero oft `ERROR_INDIRECT_ROUTE`. Nicht ab dort suchen, sondern ab FRA, MUC, ZRH, VIE.
- Bei Fragen zu SWISS First daran denken: als Prämie nur für Senator und HON Circle buchbar.
- Danach im Skill `mm-flight` den Teil „Meilen oder bar“ für den Cent-pro-Meile-Wert verwenden.
- Hold-Option nennen: Miles & More hält Prämien bis zu 5 Tage telefonisch.

## Quellenstatus

Die Miles & More Quelle bei Seats.aero ist als Beta markiert und fällt zeitweise aus. Wenn `get_flights` für `lufthansa` leer bleibt, auf https://seats.aero/status verweisen und auf United/Aeroplan-Signale plus die Kalendersuche auf miles-and-more.com ausweichen. Google Flights dient als Preisindikator: günstige Cash-Tage sind bei LH/LX/OS meist auch günstige Prämientage.

## Partner API (nur mit Pro-Key)

```bash
curl -s -H "Partner-Authorization: $SEATS_AERO_API_KEY" \
  "https://seats.aero/partnerapi/search?origin_airport=FRA,MUC,ZRH,VIE&destination_airport=HND,NRT&start_date=2027-05-01&end_date=2027-05-31&cabins=business&sources=lufthansa&include_filtered=true&order_by=lowest_mileage" \
  | jq '.data[] | {date: .Date, route: "\(.Route.OriginAirport)-\(.Route.DestinationAirport)", miles: .JMileageCost, seats: .JRemainingSeats, carriers: .JAirlines, direct: .JDirect}'
```

Routen, die Seats.aero für Miles & More verfolgt: `GET /partnerapi/routes?source=lufthansa`.

Die Pro-API ist nur für nicht-kommerzielle Nutzung erlaubt. Nicht für die Reiseplanung im Auftrag eines Unternehmens einsetzen.

## Grenzen

- Keine Upgrade-Verfügbarkeit für Lufthansa. Upgrades laufen über die Online-Warteliste im Miles & More Konto.
- Kein direkter Zugriff auf das Miles & More Konto. Den Meilenstand liefert der Tracker (siehe `references/profile.md`).
