---
name: mm-earn-miles
description: Miles & More Prämienmeilen berechnen und effizient sammeln - Gutschrift für Flüge (umsatzbasiert mit Faktor 4/5/6 oder distanzbasiert bei Partnertickets), Kreditkarte, Shopping, Partner, Meilenkauf. Verwenden bei "wie viele Meilen bekomme ich für diesen Flug?" oder "wie sammle ich schneller Meilen?".
---

# Prämienmeilen sammeln

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen und Kreditkarte laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md` holen.

Regeln: `${CLAUDE_PLUGIN_ROOT}/data/mm-rules.json` → `award_miles_earning`.

## Meilen für einen Flug berechnen

**Ticket von einer Miles & More Airline ausgestellt** (LH, LX, OS, SN, EN, 4Y, EW, AZ, LO, OU, LG):

```
Meilen = (Flugpreis + Airline-Zuschläge, ohne Steuern/Gebühren) × Faktor
```

| Status | LH, LH City, LX, OS, SN, EN, OU, LO, UA, AC, NH | Discover, Eurowings, Luxair, andere |
|---|---|---|
| ohne Status | 4 | 4 |
| Frequent Traveller und höher | 6 | 5 |

Beispiel mit Status: 1.000 € Flugbasis auf LH = 6.000 Meilen, ohne Status 4.000.

Wenn nur der Gesamtpreis bekannt ist, Steuern grob abziehen und das als Annahme markieren (Europa oft 50 bis 120 €, Langstrecke 150 bis 400 €).

**Ticket von einer Partner-Airline ausgestellt** (z. B. united.com): distanzbasiert, Prozentsatz der Flugstrecke je Buchungsklasse. Den Miles & More Meilenrechner auf miles-and-more.com nennen und keine Prozentwerte erfinden.

## Status zum Flugdatum

Der Meilenfaktor richtet sich nach dem Status am Flugdatum (siehe `${CLAUDE_PLUGIN_ROOT}/references/profile.md`). Ohne Status Faktor 4. Ist der Status zum Flugdatum unklar, beide Varianten nennen.

## Effizient Meilen sammeln

1. **Fliegen mit Status-Faktor 6:** Geschäftsreisen auf LH, LX, OS, SN, LO, United, Air Canada, ANA mit Miles & More Nummer buchen. Partner-Tickets bringen oft weniger.
2. **Miles & More Kreditkarte:** 1 Meile je 2 € (Gold privat), Business-Karte 1 je 1 €. Kartenumsatz-Meilen zählen zusätzlich für den Points-Tausch (je 5.000 Meilen 20 Points + 20 QP, max. 25.000 Meilen pro Jahr, nur Gold, Gold Business, Statuskarte). Doppeleffekt. Willkommensbonus Gold bis 30.11.2026: 20.000 Meilen + 40 Points (privat), 50.000 + 40 (Business). Revolut-Umsätze zählen laut Leserkommentar bis 5.000 € pro Monat für die Kartenmeilen (CHECK).
3. **Shopping-Portal und Aktionen:** regelmäßig 2 bis 4 Meilen je Euro bei Partnern (Booking, Mietwagen). Vor großen Online-Käufen prüfen.
4. **Hotels und Mietwagen:** Partner mit Meilengutschrift wählen, wenn der Preis gleich ist.
5. **Meilenkauf:** Bundle&Go ab ca. 1,18 Cent je Meile, Pakete L/XL bringen zusätzlich 100/150 Points. Zeitschriftenabos ab ca. 1,06 Cent je Meile. Nur bei konkretem Einlöseziel mit Wert über 1,5 Cent.
6. **Meilen nicht horten ohne Ziel:** Dynamische Preise und Abwertungen (Business-Prämien 2026 im Schnitt +6,8 % Meilen und deutlich höhere Zuzahlungen) drücken den Wert gelagerter Meilen.

## Meilenverfall

Mit Status verfallen Meilen nicht, nach Statusverlust bleiben sie 36 Monate gültig. Eine Miles & More Kreditkarte schützt zusätzlich.

## Ausgabeformat

Für eine Flugberechnung: Tabelle mit Strecke, Airline, Flugbasis, Faktor, Meilen, Points, QP. Für eine Sammelstrategie: drei bis fünf konkrete Hebel mit geschätztem Jahresertrag und Aufwand.
