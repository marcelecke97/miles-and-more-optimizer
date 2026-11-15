---
name: mm-cash-vs-miles
description: Rechnet aus, ob sich ein Prämienflug mit Miles & More Meilen lohnt oder Barzahlen besser ist (Cent pro Meile in Euro, inkl. entgangener Meilen). Verwenden bei Fragen wie "Meilen oder bar?", "lohnt sich diese Prämie?" oder nach jeder Prämiensuche.
---

# Cash oder Meilen

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen und Kreditkarte laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md` holen.

Werte und Schwellen: `${CLAUDE_PLUGIN_ROOT}/data/mm-rules.json` → `award_redemption.valuation_eur_cent_per_mile`.

## Formel

```
Wert je Meile (Cent) = (Cash-Preis − Zuzahlung bei Prämie − entgangene Meilen × 1,0 ct) / Meilenpreis × 100
```

- **Cash-Preis:** gleicher Flug, gleiche Kabine, gleicher Tag. Quelle nennen (miles-and-more.com Barpreis, Google Flights, Airline-Website).
- **Zuzahlung:** Steuern, Gebühren und Zuschläge der Prämie in Euro. Bei LH-Langstrecke in Business oft mehrere hundert Euro.
- **Entgangene Meilen:** Wer bar zahlt, sammelt Meilen. Mit Status Faktor 6 (LH, LX, OS, SN, EN, OU, LO, United, Air Canada, ANA) oder 5 (Discover, Eurowings, Luxair, andere) auf Flugpreis + Airline-Zuschläge ohne Steuern. Mit 1,0 Cent je Meile ansetzen.
- **Entgangene Statuspunkte:** Prämienflüge bringen keine Points und keine QP. Wenn der Nutzer Punkte für seinen Status braucht, separat ausweisen. Dafür `mm-status-planner` nutzen.

## Status zum Flugdatum

Der Meilenfaktor richtet sich nach dem Status am Flugdatum (siehe `${CLAUDE_PLUGIN_ROOT}/references/profile.md`). Ohne Status Faktor 4. Ist der Status zum Flugdatum unklar, beide Varianten nennen.

## Bewertung

| Cent je Meile | Urteil |
|---|---|
| unter 1,0 | Schwach. Bar zahlen und Meilen sammeln |
| 1,0 bis 1,5 | Okay, wenn Meilen ohnehin für diesen Zweck gespart wurden |
| 1,5 bis 2,0 | Gut |
| über 2,0 | Sehr gut. Buchen |

Referenz laut reisetopia: Economy im Schnitt 0,7 Cent, Business 1,7 Cent, First 2,3 Cent.

## Typische Muster

- **Europa-Economy mit LH/LX/OS:** dynamischer Preis plus Zuschläge, meist unter 1 Cent. Fast immer bar zahlen.
- **Meilenschnäppchen bei Partnern** (Brussels, ITA, LOT): ab 12.000 Meilen Europa hin und zurück in Economy. Kann sich lohnen, Zuzahlung prüfen.
- **Langstrecke Business/First:** hier entsteht der Wert. Partner mit fester Tabelle (United, ANA, Singapore, Air Canada) haben oft niedrigere Zuschläge als LH.
- **Abflug im Ausland** (CPH, AMS, ZRH): Bar- und Prämienpreise ab dort vergleichen, Positionierungsflug ab dem Heimatflughafen einrechnen.

## Ausgabeformat

Kurze Tabelle mit Cash-Preis, Meilen + Zuzahlung, entgangene Meilen, Wert je Meile, Urteil. Darunter ein Satz Empfehlung. Annahmen (z. B. geschätzte Zuschläge) klar als Annahme markieren.

```python
def cents_per_mile(cash_eur, award_miles, award_cash_eur, fare_base_eur, factor=6, mile_value_ct=1.0):
    forgone = fare_base_eur * factor * mile_value_ct / 100
    return round((cash_eur - award_cash_eur - forgone) / award_miles * 100, 2)
```
