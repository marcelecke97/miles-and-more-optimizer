---
name: mm-flight
description: Alles rund um einen konkreten Flug mit Miles & More - Buchung vor dem Kauf prüfen (Airline, Umstieg, CO₂-Paket, Green Fare, PlanetBlu, Express Rail, Kosten je Statuspunkt), Meilen je Flug berechnen, Meilen oder bar in Cent je Meile, Prämienregeln (buchbare Airlines, Prämienklassen X/I/O, Hold, Stopover, Upgrades, Stornierung). Verwenden bei "ich muss nach X fliegen", "welche Verbindung soll ich buchen?", "wie viele Meilen bekomme ich?", "Meilen oder bar?", "kann ich X mit Meilen buchen?".
---

# Flug buchen mit Miles & More

**Ausgabe:** Vor dem Antworten `${CLAUDE_SKILL_DIR}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen, Kreditkarte und Ziel laut `${CLAUDE_SKILL_DIR}/references/profile.md` holen.

**Dateien:** Alle Pfade in diesem Skill gelten relativ zu seinem eigenen Ordner (`${CLAUDE_SKILL_DIR}`). Im Claude-Chat liegt dieser Ordner in der Sandbox, die Dateien sind also dort, auch ohne Plugin-Hauptordner.

Regeln: `${CLAUDE_SKILL_DIR}/data/mm-rules.json` → `points_per_segment`, `airlines`, `award_miles_earning`, `award_redemption`, `non_flight_status_sources`. Einträge mit `confidence: CHECK` oder `LIKELY` vor einer verbindlichen Aussage auf miles-and-more.com prüfen und das im Text sagen.

Welcher Teil passt:
- Bar buchen und Points sammeln → „Buchung prüfen“
- Meilen für einen Flug oder Sammelwege → „Meilen sammeln“
- Prämie gefunden, lohnt sie sich? → „Meilen oder bar“
- Was ist mit Meilen buchbar? → „Prämienregeln“
- Freie Prämienplätze suchen → Skill `mm-award-search`

## Buchung prüfen

Bei Geschäftsreisen zahlt oft der Arbeitgeber das Ticket. Dann ist der Flugpreis nicht das Geld des Nutzers, Bonuspakete wie das CO₂-Paket aber schon. Immer fragen oder annehmen und nennen: **Wer zahlt das Ticket, wer zahlt Extras?**

### Eingaben

- Strecke und Datum (Pflicht)
- Kabine und Budget- oder Reiserichtlinie (falls Firma zahlt)
- Aktueller Stand im Jahr: Points, QP, Ziel (FTL oder Senator). Wenn unbekannt: Tracker-Export erfragen oder ohne Statuslücke rechnen.

### Ablauf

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

### Ausgabeformat

Eine kurze Tabelle, danach eine Empfehlung in ein bis zwei Sätzen:

| Option | Preis | Segmente | Points | QP | Meilen | Bonus | Kosten je QP |
|---|---|---|---|---|---|---|---|

Dann:
- **Empfehlung:** welche Option, welcher Bonus.
- **Annahmen:** Preise, Steuern, Paketpreise.
- **Nach der Buchung:** CO₂-Paket gleich oder später kaufen, Miles & More Nummer in der Buchung prüfen, Flug im Cockpit unter „Flug buchen“ → „Meine Flüge“ als „geplant“ eintragen (das eigene Miles & More Cockpit per `list_artifacts` mit query „Miles & More Cockpit“ finden, sonst `mm-setup` anbieten).

### Beispiel

Hamburg–Mailand, Economy, Firma zahlt, dem Nutzer fehlen 120 QP (Verbindungen hypothetisch, vor Nutzung Flugplan prüfen):
- LH HAM–FRA–MXP: 2 Segmente = 40 QP, mit CO₂ +80 % = 72 QP
- Eurowings HAM–MXP direkt: 1 Segment = 20 QP, mit PlanetBlu Pro = 30 QP
- Ergebnis: LH via FRA bringt 2,4× so viele QP. Bei kurzer Umsteigezeit und gleicher Firmenkostenlage LH empfehlen, das CO₂-Paket privat dazubuchen.

### Grenzen
- **Umfang des CO₂-Pakets:** Ob ein Paket alle Segmente eines Tickets inklusive Zubringer abdeckt oder je Flug gekauft wird, ist nicht belegt (CHECK). Rechnungen wie 864 für HAM–FRA–JFK–FRA–HAM gehen von allen Segmenten aus. Diese Annahme immer nennen.

- Paketpreise schwanken je Strecke und Tarif. Erst im Buchungsdialog sichtbar, daher immer als Schätzung kennzeichnen.
- Bei Eurowings BIZclass wurde die Kabine beim CO₂-Kauf teils falsch als Economy angezeigt. Vor dem Kauf prüfen.
- Keine Buchung ausführen. Nur empfehlen.

## Meilen sammeln

### Meilen für einen Flug berechnen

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

### Status zum Flugdatum

Der Meilenfaktor richtet sich nach dem Status am Flugdatum (siehe `${CLAUDE_SKILL_DIR}/references/profile.md`). Ohne Status Faktor 4. Ist der Status zum Flugdatum unklar, beide Varianten nennen.

### Effizient Meilen sammeln

1. **Fliegen mit Status-Faktor 6:** Geschäftsreisen auf LH, LX, OS, SN, LO, United, Air Canada, ANA mit Miles & More Nummer buchen. Partner-Tickets bringen oft weniger.
2. **Miles & More Kreditkarte:** 1 Meile je 2 € (Gold privat), Business-Karte 1 je 1 €. Kartenumsatz-Meilen zählen zusätzlich für den Points-Tausch (je 5.000 Meilen 20 Points + 20 QP, max. 25.000 Meilen pro Jahr, nur Gold, Gold Business, Statuskarte). Doppeleffekt. Willkommensbonus Gold bis 30.11.2026: 20.000 Meilen + 40 Points (privat), 50.000 + 40 (Business). Revolut-Umsätze zählen laut Leserkommentar bis 5.000 € pro Monat für die Kartenmeilen (CHECK).
3. **Shopping-Portal und Aktionen:** regelmäßig 2 bis 4 Meilen je Euro bei Partnern (Booking, Mietwagen). Vor großen Online-Käufen prüfen.
4. **Hotels und Mietwagen:** Partner mit Meilengutschrift wählen, wenn der Preis gleich ist.
5. **Meilenkauf:** Bundle&Go ab ca. 1,18 Cent je Meile, Pakete L/XL bringen zusätzlich 100/150 Points. Zeitschriftenabos ab ca. 1,06 Cent je Meile. Nur bei konkretem Einlöseziel mit Wert über 1,5 Cent.
6. **Meilen nicht horten ohne Ziel:** Dynamische Preise und Abwertungen (Business-Prämien 2026 im Schnitt +6,8 % Meilen und deutlich höhere Zuzahlungen) drücken den Wert gelagerter Meilen.

### Meilenverfall

Mit Status verfallen Meilen nicht, nach Statusverlust bleiben sie 36 Monate gültig. Eine Miles & More Kreditkarte schützt zusätzlich.

### Ausgabeformat

Für eine Flugberechnung: Tabelle mit Strecke, Airline, Flugbasis, Faktor, Meilen, Points, QP. Für eine Sammelstrategie: drei bis fünf konkrete Hebel mit geschätztem Jahresertrag und Aufwand.

## Meilen oder bar

### Formel

```
Wert je Meile (Cent) = (Cash-Preis − Zuzahlung bei Prämie − entgangene Meilen × 1,0 ct) / Meilenpreis × 100
```

- **Cash-Preis:** gleicher Flug, gleiche Kabine, gleicher Tag. Quelle nennen (miles-and-more.com Barpreis, Google Flights, Airline-Website).
- **Zuzahlung:** Steuern, Gebühren und Zuschläge der Prämie in Euro. Bei LH-Langstrecke in Business oft mehrere hundert Euro.
- **Entgangene Meilen:** Wer bar zahlt, sammelt Meilen. Mit Status Faktor 6 (LH, LX, OS, SN, EN, OU, LO, United, Air Canada, ANA) oder 5 (Discover, Eurowings, Luxair, andere) auf Flugpreis + Airline-Zuschläge ohne Steuern. Mit 1,0 Cent je Meile ansetzen.
- **Entgangene Statuspunkte:** Prämienflüge bringen keine Points und keine QP. Wenn der Nutzer Punkte für seinen Status braucht, separat ausweisen. Dafür den Skill `mm-status` nutzen.

### Bewertung

| Cent je Meile | Urteil |
|---|---|
| unter 1,0 | Schwach. Bar zahlen und Meilen sammeln |
| 1,0 bis 1,5 | Okay, wenn Meilen ohnehin für diesen Zweck gespart wurden |
| 1,5 bis 2,0 | Gut |
| über 2,0 | Sehr gut. Buchen |

Referenz laut reisetopia: Economy im Schnitt 0,7 Cent, Business 1,7 Cent, First 2,3 Cent.

### Typische Muster

- **Europa-Economy mit LH/LX/OS:** dynamischer Preis plus Zuschläge, meist unter 1 Cent. Fast immer bar zahlen.
- **Meilenschnäppchen bei Partnern** (Brussels, ITA, LOT): ab 12.000 Meilen Europa hin und zurück in Economy. Kann sich lohnen, Zuzahlung prüfen.
- **Langstrecke Business/First:** hier entsteht der Wert. Partner mit fester Tabelle (United, ANA, Singapore, Air Canada) haben oft niedrigere Zuschläge als LH.
- **Abflug im Ausland** (CPH, AMS, ZRH): Bar- und Prämienpreise ab dort vergleichen, Positionierungsflug ab dem Heimatflughafen einrechnen.

### Ausgabeformat

Kurze Tabelle mit Cash-Preis, Meilen + Zuzahlung, entgangene Meilen, Wert je Meile, Urteil. Darunter ein Satz Empfehlung. Annahmen (z. B. geschätzte Zuschläge) klar als Annahme markieren.

```python
def cents_per_mile(cash_eur, award_miles, award_cash_eur, fare_base_eur, factor=6, mile_value_ct=1.0):
    forgone = fare_base_eur * factor * mile_value_ct / 100
    return round((cash_eur - award_cash_eur - forgone) / award_miles * 100, 2)
```

## Prämienregeln

### Welche Airlines sind mit Meilen buchbar?

- **Miles & More Airlines:** Lufthansa, Lufthansa City, SWISS, Austrian, Brussels, Air Dolomiti, Discover, Eurowings, ITA, LOT, Croatia, Luxair.
- **Star Alliance:** alle Mitglieder, darunter United, Air Canada, ANA, Singapore, Turkish, Thai, TAP, EVA, Air India, Air New Zealand, Asiana, Avianca, Copa, EgyptAir, Ethiopian, Shenzhen, South African.
- **Bilaterale Partner:** z. B. Cathay Pacific, Air Astana, LATAM. Verfügbarkeit im Einzelfall prüfen.

### Preislogik

| Airline-Gruppe | Preis | Konsequenz |
|---|---|---|
| LH, LH City, LX, OS, Discover, Air Dolomiti | dynamisch, folgt dem Barpreis | Günstige Cash-Tage = günstige Prämientage. Google Flights als Indikator |
| Alle anderen Partner | feste Prämientabelle | Nur die Verfügbarkeit in X/I/O zählt. Hier bringt die Prämiensuche am meisten |

Steuern, Gebühren und Zuschläge sind immer bar zu zahlen. Meilen decken sie nicht mehr ab.

### Prämienklassen für Partner

Partnerflüge sind verlässlich nur in **X (Economy), I (Business), O (First)** buchbar. Auf united.com (ohne Login) lässt sich die Klasse in den Flugdetails ablesen.

### Hold

Bis zu **5 Tage** kostenlos telefonisch über das Miles & More Service Center. Gilt für LH, LX, OS, SN und ausgewählte Star Alliance Partner. Bei seltenen Business/First-Plätzen zuerst halten, dann in Ruhe Zuzahlung und Urlaub klären.

### Zubringer ab dem Heimatflughafen

Langstrecken-Prämien starten meist ab FRA, MUC, ZRH oder VIE. Manche Prämie ist mit Zubringer nicht mehr buchbar. Immer die komplette Strecke vom Heimatflughafen bis zum Ziel auf miles-and-more.com testen. Alternative: Zubringer bar buchen, Mindestumsteigezeit großzügig planen.

### Weitere Produkte

- **Stopover:** bis 2 Stopover oder Gabelflüge je Hin- und Rückflug bei 3-Regionen-Prämien (LIKELY).
- **Round the World:** 195.000 (Y) / 400.000 (J) / 540.000 (F) Meilen, Atlantik und Pazifik queren, max. 7 Stopover, 10 Segmente, nur telefonisch.
- **Meilenschnäppchen:** nur noch bei Partnern, monatlich wechselnd. Europa Economy ab 12.000 Meilen hin und zurück.
- **LH First:** wird nicht mehr an Partnerprogramme freigegeben. Miles & More ist der einzige Meilenweg.
- **SWISS First als Prämie:** nur für Senator und HON Circle.

### Upgrades

Seit 17. Februar 2026 über die Online-Warteliste unter „Aktuelle Buchungen“. Frequent Traveller haben keine Upgrade-Priorität und keine eVoucher (Ausnahme: 1 eVoucher als Extra Benefit ab 700 QP). Die Prämiensuche zeigt keine LH-Upgradeverfügbarkeit.

### Stornierung

Flex-Prämien in Economy, Premium Economy und Business seit Juni 2026 wieder kostenlos stornierbar. Bei anderen Tarifen Gebühr im Tarif prüfen.
