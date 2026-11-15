---
name: mm-booking-rules
description: Buchungsregeln für Miles & More Prämien - welche Airlines buchbar sind, Prämienklassen X/I/O, 5-Tage-Hold, dynamische vs. feste Preise, Stopover, Round the World, Upgrades, Stornierung. Verwenden vor jeder Buchungsempfehlung oder bei Fragen "kann ich X mit Meilen buchen?".
---

# Miles & More Buchungsregeln

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen und Kreditkarte laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md` holen.

Alle Werte: `${CLAUDE_PLUGIN_ROOT}/data/mm-rules.json` → `award_redemption` und `airlines`. Einträge mit `confidence: CHECK` oder `LIKELY` vor einer verbindlichen Aussage auf miles-and-more.com prüfen und das im Text sagen.

## Welche Airlines sind mit Meilen buchbar?

- **Miles & More Airlines:** Lufthansa, Lufthansa City, SWISS, Austrian, Brussels, Air Dolomiti, Discover, Eurowings, ITA, LOT, Croatia, Luxair.
- **Star Alliance:** alle Mitglieder, darunter United, Air Canada, ANA, Singapore, Turkish, Thai, TAP, EVA, Air India, Air New Zealand, Asiana, Avianca, Copa, EgyptAir, Ethiopian, Shenzhen, South African.
- **Bilaterale Partner:** z. B. Cathay Pacific, Air Astana, LATAM. Verfügbarkeit im Einzelfall prüfen.

## Preislogik

| Airline-Gruppe | Preis | Konsequenz |
|---|---|---|
| LH, LH City, LX, OS, Discover, Air Dolomiti | dynamisch, folgt dem Barpreis | Günstige Cash-Tage = günstige Prämientage. Google Flights als Indikator |
| Alle anderen Partner | feste Prämientabelle | Nur die Verfügbarkeit in X/I/O zählt. Hier bringt die Prämiensuche am meisten |

Steuern, Gebühren und Zuschläge sind immer bar zu zahlen. Meilen decken sie nicht mehr ab.

## Prämienklassen für Partner

Partnerflüge sind verlässlich nur in **X (Economy), I (Business), O (First)** buchbar. Auf united.com (ohne Login) lässt sich die Klasse in den Flugdetails ablesen.

## Hold

Bis zu **5 Tage** kostenlos telefonisch über das Miles & More Service Center. Gilt für LH, LX, OS, SN und ausgewählte Star Alliance Partner. Bei seltenen Business/First-Plätzen zuerst halten, dann in Ruhe Zuzahlung und Urlaub klären.

## Zubringer ab dem Heimatflughafen

Langstrecken-Prämien starten meist ab FRA, MUC, ZRH oder VIE. Manche Prämie ist mit Zubringer nicht mehr buchbar. Immer die komplette Strecke vom Heimatflughafen bis zum Ziel auf miles-and-more.com testen. Alternative: Zubringer bar buchen, Mindestumsteigezeit großzügig planen.

## Weitere Produkte

- **Stopover:** bis 2 Stopover oder Gabelflüge je Hin- und Rückflug bei 3-Regionen-Prämien (LIKELY).
- **Round the World:** 195.000 (Y) / 400.000 (J) / 540.000 (F) Meilen, Atlantik und Pazifik queren, max. 7 Stopover, 10 Segmente, nur telefonisch.
- **Meilenschnäppchen:** nur noch bei Partnern, monatlich wechselnd. Europa Economy ab 12.000 Meilen hin und zurück.
- **LH First:** wird nicht mehr an Partnerprogramme freigegeben. Miles & More ist der einzige Meilenweg.
- **SWISS First als Prämie:** nur für Senator und HON Circle.

## Upgrades

Seit 17. Februar 2026 über die Online-Warteliste unter „Aktuelle Buchungen“. Frequent Traveller haben keine Upgrade-Priorität und keine eVoucher (Ausnahme: 1 eVoucher als Extra Benefit ab 700 QP). Die Prämiensuche zeigt keine LH-Upgradeverfügbarkeit.

## Stornierung

Flex-Prämien in Economy, Premium Economy und Business seit Juni 2026 wieder kostenlos stornierbar. Bei anderen Tarifen Gebühr im Tarif prüfen.
