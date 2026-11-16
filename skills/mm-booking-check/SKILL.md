---
name: mm-booking-check
description: Prüft eine konkrete Flugbuchung vor dem Kauf auf maximale Miles & More Points, Qualifying Points und Meilen - Airline-Wahl (LH/LX/OS/LO/ITA statt Eurowings oder Partner), Green Fare vs. CO₂-Paket, Eurowings PlanetBlu, Express Rail statt Zubringer, Kosten je Statuspunkt. Verwenden bei "ich muss nach X fliegen", "welche Verbindung soll ich buchen?", "lohnt sich das CO₂-Paket?" oder vor jeder Geschäftsreise-Buchung.
---

# Buchungs-Check vor dem Kauf

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen.

Regeln: `${CLAUDE_PLUGIN_ROOT}/data/mm-rules.json` → `points_per_segment`, `airlines`, `award_miles_earning`, `non_flight_status_sources`.

Kontext laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md` holen (Status, Heimatflughafen, Ziel). Bei Geschäftsreisen zahlt oft der Arbeitgeber das Ticket. Dann ist der Flugpreis nicht das Geld des Nutzers, Bonuspakete wie das CO₂-Paket aber schon. Immer fragen oder annehmen und nennen: **Wer zahlt das Ticket, wer zahlt Extras?**

## Eingaben

- Strecke und Datum (Pflicht)
- Kabine und Budget- oder Reiserichtlinie (falls Firma zahlt)
- Aktueller Stand im Jahr: Points, QP, Ziel (FTL oder Senator). Wenn unbekannt: Tracker-Export erfragen oder ohne Statuslücke rechnen.

## Ablauf

1. **Optionen sammeln** (2 bis 4 realistische Varianten):
   - Direkt oder über Hub mit QP-Airline (LH via FRA/MUC, LX via ZRH, OS via VIE, LO via WAW, SN via BRU, AZ via FCO)
   - Eurowings direkt ab dem Heimatflughafen (Faktor 5, QP ja, PlanetBlu möglich)
   - Star Alliance Partner (nur Points, keine QP)
   - Bahn mit Flugnummer als Zubringer (Lufthansa Express Rail zu FRA oder MUC, nur wenn im Flugticket mit LH-Flugnummer)
   Barpreise live holen, Reihenfolge laut `references/output.md`: Expedia-Connector für den schnellen Überblick (Gesamtpreise, Umstiege), lufthansa.com im Browser für die Aufschlüsselung in Tarif und Steuern. Bei Expedia die durchführende Airline je Segment prüfen. Geschätzte Werte als Annahme markieren.

2. **Je Option rechnen:**
   - Segmente zählen, jedes kontinental oder interkontinental. Ein Umstieg verdoppelt die Segmente und damit die Points und QP.
   - Points/QP nach Tabelle (kontinental 20/20/40/40, interkontinental 60/80/200/400 für Y/W/J/F). QP nur auf QP-Airlines.
   - Meilen = Flugpreis ohne Steuern × 6 (LH, LX, OS, SN, EN, OU, LO, UA, AC, NH) oder × 5 (Eurowings, Discover, Luxair, andere), bei Ticket einer Miles & More Airline.
   - Bonus wählen, **nur einer pro Flug**:
     - CO₂-Paket: bis +80 % Points/QP, bis +20 % HCP. Auch nachträglich im laufenden Jahr kaufbar. Nicht für Flüge mit bereits geleistetem Lufthansa-Group-CO₂-Beitrag.
     - Green Fare: +20 % Europa, +10 % Langstrecke. Nur bei Buchung. Nicht mit CO₂-Paket kombinierbar.
     - PlanetBlu (nur Eurowings): +5 / +10 / +50 %. Sweet Spot Eurowings BIZclass.
   - Kosten je Statuspunkt = Aufpreis in € / zusätzliche QP (oder Points). Benchmarks: CO₂-Paket teils unter 0,50 €, PlanetBlu teils unter 1 €, Uptrip ca. 0,80 €.

3. **Bewerten:**
   - Fehlen dem Nutzer QP für sein Ziel, zählen QP am meisten.
   - Ist der Status sicher, zählen Meilen und Reisezeit mehr.
   - Mehr Umstiege nur empfehlen, wenn der Zusatznutzen die Reisezeit klar rechtfertigt. Bei Geschäftsreisen die Reiserichtlinie respektieren.

## Ausgabeformat

Eine kurze Tabelle, danach eine Empfehlung in ein bis zwei Sätzen:

| Option | Preis | Segmente | Points | QP | Meilen | Bonus | Kosten je QP |
|---|---|---|---|---|---|---|---|

Dann:
- **Empfehlung:** welche Option, welcher Bonus.
- **Annahmen:** Preise, Steuern, Paketpreise.
- **Nach der Buchung:** CO₂-Paket gleich oder später kaufen, Miles & More Nummer in der Buchung prüfen, Flug im Cockpit unter Flugbuch & Daten als „geplant“ eintragen (den eigenen Miles & More Status-Tracker (per `list_artifacts` mit query „Miles & More Status-Tracker“ finden, sonst `mm-setup` anbieten)).

## Beispiel

Hamburg–Mailand, Economy, Firma zahlt, dem Nutzer fehlen 120 QP (Verbindungen hypothetisch, vor Nutzung Flugplan prüfen):
- LH HAM–FRA–MXP: 2 Segmente = 40 QP, mit CO₂ +80 % = 72 QP
- Eurowings HAM–MXP direkt: 1 Segment = 20 QP, mit PlanetBlu Pro = 30 QP
- Ergebnis: LH via FRA bringt 2,4× so viele QP. Bei kurzer Umsteigezeit und gleicher Firmenkostenlage LH empfehlen, das CO₂-Paket privat dazubuchen.

## Grenzen
- **Umfang des CO₂-Pakets:** Ob ein Paket alle Segmente eines Tickets inklusive Zubringer abdeckt oder je Flug gekauft wird, ist nicht belegt (CHECK). Rechnungen wie 864 für HAM–FRA–JFK–FRA–HAM gehen von allen Segmenten aus. Diese Annahme immer nennen.


- Paketpreise schwanken je Strecke und Tarif. Erst im Buchungsdialog sichtbar, daher immer als Schätzung kennzeichnen.
- Bei Eurowings BIZclass wurde die Kabine beim CO₂-Kauf teils falsch als Economy angezeigt. Vor dem Kauf prüfen.
- Keine Buchung ausführen. Nur empfehlen.
