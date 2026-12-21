---
name: mm-status
description: Miles & More Status planen und absichern - Points und Qualifying Points berechnen, Prognose bis 31.12., Lücke zu Frequent Traveller oder Senator, günstigste Wege für Points und QP und ab Oktober der Jahresend-Check mit datierter To-do-Liste. Verwenden bei "reicht das für meinen Status?", "wie viele Points fehlen mir?", "wie sammle ich effizient QP?", "was muss ich vor Jahresende tun?" oder bei einem geplanten Jahresend-Lauf.
---

# Miles & More Status

**Ausgabe:** Vor dem Antworten `${CLAUDE_SKILL_DIR}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen, Kreditkarte und Ziel laut `${CLAUDE_SKILL_DIR}/references/profile.md` holen.

**Dateien:** Alle Pfade in diesem Skill gelten relativ zu seinem eigenen Ordner (`${CLAUDE_SKILL_DIR}`). Im Claude-Chat liegt dieser Ordner in der Sandbox, die Dateien sind also dort, auch ohne Plugin-Hauptordner.

Regeln: `${CLAUDE_SKILL_DIR}/data/mm-rules.json` → `status_levels`, `points_per_segment`, `airlines`, `non_flight_status_sources`.

Zwei Modi:
- **Statusplan** (ganzjährig): Prognose, Lücke, günstigste Hebel. Abschnitt „Statusplan“.
- **Jahresend-Check** (ab Oktober oder auf Nachfrage): zusätzlich der Abschnitt „Jahresend-Check“ mit Fristen und datierter To-do-Liste.

Ein im Jahr X erreichter Status gilt bis Ende Februar X+2. Für die Verlängerung zählt das folgende Kalenderjahr.

## Statusplan

### Schwellen pro Kalenderjahr

| Status | Points | davon mind. Qualifying Points |
|---|---|---|
| Frequent Traveller | 650 | 325 |
| Senator | 2.000 | 1.000 |
| HON Circle | 6.000 HON Circle Points | nur J/F auf QP-Airlines |

QP sind der Engpass. Points lassen sich auch über Star Alliance Partner und am Boden auffüllen, QP nur über QP-Airlines und wenige Bodenwege.

### Punkte je Flugsegment

| | Economy | Premium Eco | Business | First |
|---|---|---|---|---|
| Kontinental | 20 | 20 | 40 | 40 |
| Interkontinental | 60 | 80 | 200 | 400 |

- Jedes Segment zählt einzeln. HAM–FRA–JFK in Business = 40 + 200 = 240.
- **QP-Airlines** (Points + QP): LH, LH City, LX, OS, SN, EN, 4Y, EW, AZ, LO, OU, LG, WK (nur LX8000–8499).
- **Andere Star Alliance** (nur Points): United, Air Canada, Turkish, Singapore usw.
- Prämienflüge bringen keine Points.

### Prognose rechnen

Eingaben: bisherige Points und QP des Jahres, geplante Flüge (Airline, Kabine, kontinental/interkontinental, Segmente), geplante Bodenquellen.

```python
TABLE = {"cont": {"Y":20,"W":20,"J":40,"F":40}, "inter": {"Y":60,"W":80,"J":200,"F":400}}
QP_AIRLINES = {"LH","LX","OS","SN","EN","4Y","EW","AZ","LO","OU","LG","WK"}

def segment(airline, cabin, region, co2_boost=0.0, green_fare=0.0):
    p = TABLE[region][cabin]
    qp = p if airline in QP_AIRLINES else 0
    boost = 1 + co2_boost + green_fare
    return round(p * boost), round(qp * boost)

def forecast(current_p, current_qp, segments, extra_p=0, extra_qp=0, target=(650, 325)):
    p = current_p + sum(s[0] for s in segments) + extra_p
    qp = current_qp + sum(s[1] for s in segments) + extra_qp
    gap_p, gap_qp = max(0, target[0]-p), max(0, target[1]-qp)
    return {"points": p, "qp": qp, "gap_points": gap_p, "gap_qp": gap_qp,
            "reached": gap_p == 0 and gap_qp == 0}
```

Ausgabe: Stand heute, Prognose zum 31.12., Lücke zu FTL und Senator, ab welchem Datum der Status erreicht wird. Jede Annahme nennen.

Für laufendes Tracking auf den **Miles & More Cockpit** verweisen: das eigene Miles & More Cockpit (per `list_artifacts` mit query „Miles & More Cockpit“ (alter Name: „Miles & More Status-Tracker“) finden, sonst `mm-setup` anbieten)

- Wenn der Nutzer einen JSON-Export aus dem Tracker einfügt, `state` und `summary` als Eingabe nutzen.
- Wenn die Artifact-Tools verfügbar sind (claude.ai), den aktuellen Stand direkt lesen: `list_artifacts` (query „Miles & More Cockpit“ (alter Name: „Miles & More Status-Tracker“)), dann `db_get` mit dessen slug, Pfad `tracker/state`. Nur lesen, nichts schreiben ohne Zustimmung des Nutzers.

### Grundregel: Boden zuerst, Lücke mit Boostern schließen

Am Boden sind maximal etwa 560 Points, aber nur 100 QP möglich (Marriott 120 + Bundle&Go 300 + Willkommensbonus 40 + Kartentausch 100). Mindestens 225 QP für den FTL müssen also aus Flügen oder Boostern kommen. Das Boden-Maximum kostet mindestens rund 5.300 € und ist keine Kaufempfehlung.

Stärkster Einzelhebel: eine Langstrecke Business hin und zurück mit CO₂-Paket +80 % auf beide Richtungen. Nonstop ab FRA sind das 720 Points und QP, mit Zubringern ab einem Regionalflughafen (2 × 40 + 2 × 200) × 1,8 = 864. Damit ist der FTL mit einer Reise erreicht.

### Effizient Qualifying Points sammeln (Engpass)

Reihenfolge nach Kosten je QP, günstigste zuerst:

1. **CO₂-Ausgleichspaket:** bis +80 % Points und QP, bis +20 % HON Circle Points, kein Jahresdeckel, teils unter 0,50 € je Punkt. Laut meilenoptimieren die preislich beste Option. Seit Mitte Oktober 2026 auch nachträglich für bereits geflogene Flüge des laufenden Jahres kaufbar, auch für andere Star Alliance Airlines (dort nur Points). Nicht möglich, wenn schon ein CO₂-Beitrag über die Lufthansa Group geleistet wurde. **Nicht mit Green Fare kombinierbar.** Bei Geschäftsreisen kann der Nutzer das Paket privat dazukaufen.
2. **Green Fare:** +20 % in Europa und Europa–Nordafrika, +10 % interkontinental, J/F auch mit Extra-HCP. Nur bei Buchung wählbar. Nur sinnvoll, wenn kein CO₂-Paket geplant ist.
3. **Eurowings PlanetBlu** (nur Eurowings): Light +5 %, Plus +10 %, Pro +50 % Points und QP, bis +20 % HCP. Teils unter 1 € je Punkt. Sweet Spot: Eurowings BIZclass auf kurzen Langstrecken oder günstigen Europastrecken.
4. **Geschäftsreisen auf QP-Airlines lenken:** LH/LX/OS/SN/LO statt Partner. Ein Europa-Segment Economy = 20 QP.
5. **Kreditkarten-Meilentausch:** Je 5.000 Kartenumsatz-Meilen 20 Points + 20 QP, 5.000 bis 25.000 Meilen (max. 100 Points + 100 QP), 1 Tausch pro Kalenderjahr. Geht mit Gold-, Gold-Business- und Statuskarte, nicht mit Blue. Umsatz aus aktuellem und vorherigem Jahr zählt (privat 50.000 €, Business 25.000 €).
6. **Uptrip „Ready for Takeoff“:** 5 × 20 = 100 Points + 100 QP. Erster Abschluss gratis, danach je 19,99 € (ca. 0,80 € je Point und QP). Die Sammelkarten entstehen aus Bordkarten der Lufthansa Group.
7. **Bahn mit Flugnummer** (Lufthansa Express Rail, AIRail, SWISS Air Rail): 20 Points/QP je Economy-Segment, 40 Points/QP/HCP in Business/First. Deckel 160 QP (FTL), 500 QP (Senator), 1.000 HCP (HON). Nur mit LH-, OS- oder LX-Flugnummer im Ticket. Express Bus zählt nicht.
8. **eVoucher:** FTL erhalten ab 700 QP einen eVoucher. Tausch: 50 Points + 50 QP + 50 HCP je eVoucher, bis 4 je Transaktion, Gutschrift meist binnen 24 Stunden. Zählt nur im Jahr des Tauschs, QP zählen für Lifetime. Vorher den Wert eines Upgrades vergleichen.
9. **Extra Benefit ab 800 QP** (aktiver FTL): bis 20.000 Meilen zu 160 Meilen je Point/QP in bis zu 125 Points + 125 QP tauschen. Besserer Kurs als der Kartentausch, Meilen aus jeder Quelle. Nicht für den erstmaligen FTL, also erst ab Requalifikation 2027 und vor allem für den Weg zum Senator.

### Effizient Points sammeln (ohne QP)

Points ohne QP füllen die Differenz zwischen 325 QP und 650 Points:

- **Star Alliance Partnerflüge** (United, Turkish, Singapore …): volle Points nach Tabelle, mit nachträglichem CO₂-Paket bis +80 %.
- **Marriott Bonvoy:** 40 Points je Aufenthalt, max. 120 pro Jahr, Konto muss mit Marriott Bonvoy verknüpft sein. Mindestaufenthalt widersprüchlich: 1 Nacht laut Artikel, 2 aufeinanderfolgende Nächte laut Miles & More Seite (CHECK). Gutschrift nach mehreren Wochen, also nicht als Last-Minute-Lückenfüller.
- **Bundle&Go Meilenpaket:** L = 100, XL = 150 Points, max. 300 pro Jahr, ein Bundle pro Transaktion. Nur sinnvoll, wenn die gekauften Meilen ein konkretes Ziel haben.
- **Kreditkarte Willkommensbonus:** Gold bis 30.11.2026 mit 20.000 Meilen + 40 Points (privat) oder 50.000 Meilen + 40 Points (Business). Nur Neukunden.

### Annahmen, die immer genannt werden

- **Umfang des CO₂-Pakets:** Ob ein Paket alle Segmente eines Tickets inklusive Zubringer abdeckt oder je Flug gekauft wird, ist nicht belegt (CHECK). Rechnungen wie 864 für HAM–FRA–JFK–FRA–HAM gehen von allen Segmenten aus. Diese Annahme immer nennen.
- **Qualifikationsjahr:** Nennt der Nutzer Stände für ein Jahr, das noch nicht begonnen hat, als Startwert für dieses Jahr behandeln und das sagen.

### Timing zum Jahresende

- Schnell gutgeschrieben: eVoucher-Tausch (24 Stunden), CO₂-Paket nachträglich.
- Langsam: Marriott (mehrere Wochen). Nicht für Lücken im Dezember einplanen.
- Ein Kartenwechsel kann laut Lesern beeinflussen, in welchem Jahr Statuspunkte zählen. Vor einem Wechsel im Q4 prüfen.

### Faustregel für FTL-Requalifikation

325 QP aus Flügen und QP-Boostern, Rest der 650 Points aus Partnerflügen oder Marriott/Bundle&Go. Beispiel: 12 Europa-Segmente auf QP-Airlines mit CO₂-Paket (+80 %) = 12 × 36 = 432 QP und Points. Dazu 120 Points Marriott und 100 Points/QP Kreditkarte = 652 Points, 532 QP. Kosten und Annahmen immer konkret ausweisen und gegen einen Statuskauf vergleichen, falls Miles & More wieder eine Aktion anbietet (zuletzt bis 30.09.2026: 650 € oder 80.000 Meilen).

Quelle der Bodenregeln: https://meilenoptimieren.com/miles-and-more-statuspunkte-am-boden-sammeln/ (Stand November 2026).

## Jahresend-Check

Ziel: Bis 31.12. nichts verlieren, was dieses Jahr noch zählt.

### Stand holen

In dieser Reihenfolge:
1. Tracker-Daten: auf claude.ai per `list_artifacts` (query „Miles & More Cockpit“ (alter Name: „Miles & More Status-Tracker“)) und `db_get` (Pfad `tracker/state`), sonst einen JSON-Export aus dem Tracker erfragen.
2. Fehlt beides: Points, QP, HON Circle Points des Jahres, geplante Flüge bis 31.12., Kartenumsatz-Meilen dieses und letztes Jahr, genutzte Uptrip-Abschlüsse, vorhandene eVoucher erfragen.
3. Wenn der Lauf geplant und unbeaufsichtigt ist: mit den Tracker-Daten rechnen, fehlende Werte als Annahme oben nennen, nicht auf Antworten warten.

Hinweis: Das Miles & More Konto ist verbindlich. Gutschriften für geflogene Strecken können Tage bis Wochen dauern.

### Lücke berechnen

Wie oben unter „Prognose rechnen“: Stand + geflogene, noch nicht gutgeschriebene Einträge + geplante Flüge bis 31.12. gegen die Schwelle (FTL 650/325, Senator 2.000/1.000). Ergebnis: fehlende Points und QP, Tage bis Jahresende.

### Hebel nach Frist sortieren

**Langsam, spätestens bis Mitte November anstoßen:**
- Marriott-Aufenthalte: Gutschrift nach mehreren Wochen, max. 120 Points, keine QP. Im Dezember nicht mehr als Lückenfüller einplanen.
- Zusätzliche Flüge: Buchung, Flug und Gutschrift brauchen Zeit. Letzten sinnvollen Flugtermin nennen (Faustregel: bis ca. 20.12., damit die Gutschrift sicher im Jahr zählt, Annahme).

**Einmal pro Kalenderjahr, sonst verfällt die Chance:**
- Kreditkarten-Meilentausch: 5.000 bis 25.000 Kartenumsatz-Meilen in 5.000er-Paketen, je Paket 20 Points + 20 QP, 1 Tausch pro Jahr. Prüfen, ob schon genutzt. Umsatz aus diesem und dem Vorjahr zählt.
- Uptrip: bis zu 5 Abschlüsse à 20 Points/QP, Sammelkarten aus Lufthansa-Group-Bordkarten. Offene Abschlüsse zählen.
- Bundle&Go Points (max. 300) nur, wenn die Meilen ein Ziel haben.

**Schnell, auch kurz vor Jahresende möglich:**
- CO₂-Pakete nachträglich für geflogene Flüge des laufenden Jahres, auch Star Alliance Partner (dort nur Points). Bis +80 %. Nicht bei Flügen mit Green Fare oder bereits geleistetem CO₂-Beitrag. Der günstigste Hebel je Punkt.
- eVoucher-Tausch: 50 Points/QP/HCP je eVoucher, Gutschrift meist binnen 24 Stunden. Zählt nur im Jahr des Tauschs. FTL erhalten ab 700 QP einen eVoucher. Vorher den Upgrade-Wert abwägen.
- Extra Benefit ab 800 QP (aktiver FTL, nicht erstmalig): bis 20.000 Meilen in 125 Points/QP.

**Sonderfall Kartenwechsel:** Ein Kartenwechsel im Q4 kann laut Lesern beeinflussen, in welchem Jahr Statuspunkte zählen. Vor einem Wechsel prüfen.

### Ausgabe: datierte To-do-Liste

```
Stand [Datum]: X / 650 Points, Y / 325 QP. Lücke: A Points, B QP. [Ziel erreicht / gefährdet]

Bis [Datum]: [Aktion] - +P Points / +Q QP - ca. € - Gutschrift: [Dauer]
...
Puffer nach Plan: +P Points / +Q QP
```

Regeln:
- Günstigste Kosten je Punkt zuerst, Fristen schlagen Kosten.
- Puffer von mindestens 10 % einplanen, falls eine Gutschrift ausbleibt.
- Ist das Ziel schon erreicht: nur prüfen, ob sich ein Hebel für den nächsten Status oder für 2 Jahre Gültigkeit lohnt, sonst „nichts zu tun“ melden.
- Ist das Ziel unerreichbar: das ehrlich sagen und auf das nächste Jahr umplanen.

Keine Käufe oder Tauschaktionen selbst ausführen. Nur die Liste liefern.

### Planung

Dieser Check eignet sich als geplante Aufgabe am 1. Oktober und am 1. Dezember jedes Jahres.
