---
name: mm-year-end-check
description: Jahresend-Check für den Miles & More Status ab Oktober - prüft die Lücke zu Frequent Traveller oder Senator, sortiert die offenen Hebel nach Gutschriftdauer und Frist und erstellt eine datierte To-do-Liste bis zum 31.12. Verwenden bei "reicht es dieses Jahr noch?", "was muss ich vor Jahresende tun?" oder bei einem geplanten Jahresend-Lauf.
---

# Jahresend-Check

**Ausgabe:** Vor dem Antworten `${CLAUDE_PLUGIN_ROOT}/references/output.md` lesen und anwenden: Beträge in Euro zuerst, eine kleine Grafik mit den wichtigsten Zahlen, Barpreise aus den dort genannten Quellen. Status, Heimatflughafen und Kreditkarte laut `${CLAUDE_PLUGIN_ROOT}/references/profile.md` holen.

Regeln: `${CLAUDE_PLUGIN_ROOT}/data/mm-rules.json` → `status_levels`, `non_flight_status_sources`.

Ziel: Bis 31.12. nichts verlieren, was dieses Jahr noch zählt. Ein im Jahr erreichter Status gilt bis Ende Februar des übernächsten Jahres.

## 1. Stand holen

In dieser Reihenfolge:
1. Tracker-Daten: auf claude.ai per `list_artifacts` (query „Miles & More Cockpit“ (alter Name: „Miles & More Status-Tracker“)) und `db_get` (Pfad `tracker/state`), sonst einen JSON-Export aus dem Tracker erfragen.
2. Fehlt beides: Points, QP, HON Circle Points des Jahres, geplante Flüge bis 31.12., Kartenumsatz-Meilen dieses und letztes Jahr, genutzte Uptrip-Abschlüsse, vorhandene eVoucher erfragen.
3. Wenn der Lauf geplant und unbeaufsichtigt ist: mit den Tracker-Daten rechnen, fehlende Werte als Annahme oben nennen, nicht auf Antworten warten.

Hinweis: Das Miles & More Konto ist verbindlich. Gutschriften für geflogene Strecken können Tage bis Wochen dauern.

## 2. Lücke berechnen

Wie in `mm-status-planner`: Stand + geflogene, noch nicht gutgeschriebene Einträge + geplante Flüge bis 31.12. gegen die Schwelle (FTL 650/325, Senator 2.000/1.000). Ergebnis: fehlende Points und QP, Tage bis Jahresende.

## 3. Hebel nach Frist sortieren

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

## 4. Ausgabe: datierte To-do-Liste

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

## Planung

Dieser Check eignet sich als geplante Aufgabe am 1. Oktober und am 1. Dezember jedes Jahres.
