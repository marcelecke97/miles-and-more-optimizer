# Ausgaberegeln für alle mm-Skills

Jeder Skill in diesem Plugin wendet diese Regeln auf seine Antwort an.

## 1. Währung: immer Euro zuerst

Seats.aero liefert Steuern und Zuschläge in USD (Aeroplan in CAD). Ausgabe immer in Euro.

1. Einmal pro Antwort den aktuellen EZB-Referenzkurs holen:
   - claude.ai: WebFetch `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` und den Wert `currency='USD' rate='…'` (bzw. `CAD`) lesen.
   - Claude Code: `curl -s https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml | grep -o "currency='USD' rate='[0-9.]*'"`
2. Umrechnen: **Euro = USD ÷ Kurs**. Beispiel: 482,90 USD ÷ 1,08 = 447 €.
3. Darstellung: `67.000 Meilen + ca. 447 €` und dahinter klein `(482,90 USD, EZB-Kurs vom TT.MM.)`.
4. Ist kein Kurs abrufbar: Kurs aus der letzten bekannten Quelle nennen und als Annahme markieren. Nie USD ohne Euro-Wert stehen lassen.
5. Verbindlich ist der Euro-Betrag auf miles-and-more.com. Die Umrechnung ist eine Näherung, weil Miles & More eigene Zuschläge in Euro berechnet.

## 2. Live-Barpreise

Seats.aero liefert nur Prämien. Für Barpreise in dieser Reihenfolge:

| Quelle | Wofür | Achtung |
|---|---|---|
| Expedia-Connector (`search_flights`) | Schnell, live, viele Verbindungen. Zeigt Preise und Umstiege | Gesamtpreis inkl. Steuern. Flugpreis ohne Steuern fehlt, Meilen deshalb als Schätzung markieren. Durchführende Airline je Segment prüfen (Codeshare = evtl. keine QP). `user_locale` `de-DE`, `user_location` auf den Heimatflughafen des Nutzers setzen, damit Euro kommt |
| lufthansa.com über den Browser (Claude in Chrome) | Endgültiger Preis mit Aufschlüsselung in Tarif, Zuschläge, Steuern | Nur lesen, nichts buchen |
| Google Flights über den Browser | Preistendenz über viele Tage | Zeigt keine Aufschlüsselung |

Für eine Meilenrechnung braucht es den Flugpreis ohne Steuern. Ohne Aufschlüsselung: Steuern schätzen (Europa 50 bis 120 €, Langstrecke 150 bis 400 €) und das sagen.

## 3. Kleine Visualisierung

Jede Antwort mit Zahlen bekommt **eine** kleine Grafik mit den wichtigsten Werten. Sie steht direkt nach dem ersten Satz mit dem Ergebnis, die Details folgen darunter. Reine Regelantworten ohne Zahlen bekommen keine Grafik.

**Welches Werkzeug**
- claude.ai mit Diagramm-Tool (`chart_display_v0`): für Balken- und Liniendiagramme. Erste Wahl, weil es sofort und ohne Code rendert.
- claude.ai mit Visualizer (`show_widget`): für Fortschrittsbalken, Skalen und Mini-Dashboards. Vorher `read_me` aufrufen.
- Claude Code oder kein Grafik-Tool: Textgrafik in einem Codeblock mit Blockzeichen, max. 8 Zeilen, Breite 30 Zeichen:

```
Points  ███████████████░░░░░  468 / 650
QP      ████████████████████  428 / 325 ✓
```

**Was je Skill gezeigt wird**

| Skill | Grafik |
|---|---|
| mm-award-search | Balken: Meilenpreis je Datum oder Flug, günstigster Tag hervorgehoben |
| mm-status, Statusplan | Zwei Fortschrittsbalken Points und QP mit Linien bei FTL und Senator, Prognose heller |
| mm-status, Jahresend-Check | Fortschrittsbalken wie oben plus Zeitleiste der To-dos bis 31.12. |
| mm-flight, Buchung prüfen | Balken: QP je Option, Basis und mit Bonus nebeneinander |
| mm-flight, Meilen sammeln | Balken: Meilen und Points je Option oder Hebel |
| mm-flight, Meilen oder bar | Skala Cent je Meile mit Markern bei 1,0 / 1,5 / 2,0 und dem Ergebnis |
| mm-flight, Prämienregeln | Keine Grafik, außer beim Vergleich von Optionen mit Zahlen |

**Regeln**
- Eine Grafik pro Antwort, klein, max. 6 Kategorien.
- Achsen und Einheiten beschriften (Meilen, €, QP).
- Zahlen in der Grafik müssen exakt zu Text und Tabelle passen.
- Keine Grafik nur um der Grafik willen. Wenn ein Satz reicht, reicht ein Satz.
