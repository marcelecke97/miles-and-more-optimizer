# Miles & More Optimizer

Ein Plugin für Claude, das dir hilft, mit Lufthansa Miles & More mehr aus deinen Flügen herauszuholen: Status planen, Prämienflüge finden, Meilen richtig einsetzen. Dazu gehört ein persönliches Cockpit, das nur deine echten Daten zeigt.

**Schnellstart:** Plugin installieren, dann `/mmsetup` eingeben. Claude legt dein Cockpit an, liest deinen Kontostand per Screenshot oder Browser ab und fragt den Rest in einer Runde. Nach wenigen Minuten steht dein persönlicher Stand.

Nicht offiziell. Kein Angebot von Lufthansa oder Miles & More. Alle Regeln mit Stand und Quelle in [`data/mm-rules.json`](data/mm-rules.json).

## Was du damit machen kannst

| Frag Claude zum Beispiel | Was passiert |
|---|---|
| `/mmsetup` | Claude legt dein persönliches Cockpit an und übernimmt deinen Kontostand per Screenshot oder Login, bei dem Claude nur abliest |
| „Reicht das dieses Jahr für Frequent Traveller?“ | Prognose für Points und Qualifying Points mit den günstigsten Wegen, die Lücke zu schließen |
| „Finde Business-Prämien von FRA nach Tokio in den nächsten 4 Wochen.“ | Live-Suche nach freien Prämienplätzen über Seats.aero |
| „70.000 Meilen + 450 € oder 2.900 € bar?“ | Wert je Meile in Cent, inklusive der Meilen, die dir beim Barzahlen entgehen |
| „Ich muss nach Mailand, die Firma zahlt. Was soll ich buchen?“ | Vergleich der Verbindungen nach Points, QP und Meilen, mit Kosten je Statuspunkt |
| „Jahresend-Check“ | Datierte To-do-Liste bis 31.12., damit nichts verfällt |
| „Was kann ich noch optimieren?“ | Alle 57 Hebel bewertet und nach deinem Profil gefiltert, Erledigtes abgehakt |

## Enthalten

| Skill | Wofür |
|---|---|
| `mm-setup` (Befehl `/mmsetup`) | Erster Schritt: Cockpit anlegen, Kontostand, Profil, Kreditkarte, optional Flüge |
| `mm-status-planner` | Statusprognose, Lücke zu Frequent Traveller oder Senator, günstigste Points und QP |
| `mm-optimizations` | Katalog aller Hebel (Status, Meilen sammeln, Einlösen, Kreditkarte) mit Bewertung, Filter und Abhaken |
| `mm-year-end-check` | Ab Oktober: Hebel nach Frist und Gutschriftdauer |
| `mm-booking-check` | Vor jeder Buchung: Airline, Bonuspaket, Zubringer, Kosten je Statuspunkt |
| `mm-award-search` | Prämienplätze über den Seats.aero MCP-Server (gratis bis 60 Tage im Voraus) |
| `mm-cash-vs-miles` | Meilen oder bar, in Cent je Meile |
| `mm-booking-rules` | Was mit Meilen buchbar ist, Prämienklassen, Hold, Upgrades, Round the World |
| `mm-earn-miles` | Meilen je Flug berechnen, Sammelhebel am Boden |

Außerdem:
- **Cockpit** (`tracker/index.html`): startet leer mit Anleitung, keine Beispieldaten. Sechs Reiter:
  - **Dashboard:** Ring mit Points, QP und HON Circle Points, Kacheln zu Meilen, Status, geflogenen und geplanten Segmenten und Kreditkarte, Prognose mit „erreicht“-Anzeige, Jahresverlauf.
  - **Flugbuch & Daten:** Flüge und Gutschriften mit Filtern, „geflogen“ und „gutgeschrieben“ zählen direkt ins Dashboard, Archiv, Sicherung und Übertragung.
  - **Kreditkarten:** deine Karte, Kartentausch-Fortschritt, Tipps zum Abhaken, nächstes Kartenlevel und Vergleich aller Miles & More Karten.
  - **Tools:** die Plugin-Workflows mit Eingabemasken: Einrichten per Screenshot, Prämiensuche, Meilen oder bar, Buchung prüfen, Jahresend-Check, Frag Claude.
  - **Meilen optimieren:** 57 bewertete Hebel mit Filter und Archiv.
  - **Quick Guide:** Basics, Begriffe, Faustregeln.
  - Oben rechts „Profil & Kontostand“ zum Anpassen.
- **MCP-Server:** nur `seats-aero` (https://seats.aero/mcp), anonym nutzbar.
- **Ausgaberegeln** (`references/output.md`): Beträge in Euro, eine kleine Grafik pro Antwort.

## Installation

Das Repo ist privat. Du brauchst eine Einladung als Collaborator von `marcelecke97`. Frag Marcel nach Zugang.

### Claude Code

```bash
claude
/plugin marketplace add marcelecke97/miles-and-more-optimizer
/plugin install miles-and-more-optimizer@marcelecke
```

Claude Code nutzt dafür deinen GitHub-Zugang (z. B. `gh auth login`). Danach Claude Code neu starten. Dann `/mmsetup` eingeben. In Claude Code legt das Setup das Cockpit als HTML-Datei an, die du im Browser öffnest.

### Claude (Web, Desktop, App)

1. Oben auf dieser Seite **Code → Download ZIP** wählen.
2. In Claude als eigenes Plugin hochladen (dort, wo du auch andere Plugins verwaltest).
3. In einem neuen Chat **`/mmsetup`** eingeben (oder „Richte mein Miles & More Cockpit ein“). Screenshots deines Miles & More Kontos kannst du direkt mitschicken.

In Claude wird das Cockpit ein eigenes Artifact in deinem Konto. Nur du siehst es, deine Daten liegen in deinem Konto. Beim ersten Einsatz der Tools fragt Claude, ob das Cockpit Claude und den Seats.aero Connector nutzen darf.

## Datenschutz und Sicherheit

- Claude fragt **nie** nach Passwort, PIN, Servicekartennummer oder 2FA-Code. Beim Browser-Weg loggst du dich selbst ein, Claude liest nur ab.
- Claude bucht nichts, tauscht keine Meilen und ändert nichts in deinem Miles & More Konto.
- Der Tracker speichert nur, was du bestätigst: Vorname, Heimatflughafen, Status, Punkte, Meilen, Kreditkartentyp, geplante Flüge. Keine Karten- oder Servicekartennummern.
- Seats.aero wird anonym genutzt. Ein Pro-Abo ist optional und nur für Suchen mehr als 60 Tage im Voraus nötig.

## Aktualität

Miles & More ändert Regeln mehrmals im Jahr. Jede Regel in `data/mm-rules.json` hat ein Prüfdatum und eine Konfidenz (`VERIFIED`, `LIKELY`, `CHECK`). Die Skills nennen unsichere Regeln als solche. Verbindlich ist immer dein Miles & More Konto.

Stand der Regeln: 15.11.2026.

## Rechtliches

- **Inoffiziell:** Dieses Projekt steht in keiner Verbindung zur Deutschen Lufthansa AG, zu Miles & More GmbH oder zur Deutschen Bank. „Lufthansa“, „Miles & More“ und alle Airline- und Kartennamen sind Marken ihrer Inhaber und werden nur genannt, um zu beschreiben, wofür das Plugin gedacht ist. Es werden keine Logos verwendet.
- **Keine Beratung:** Alle Angaben zu Meilen, Statuspunkten, Kreditkarten und Kosten sind ohne Gewähr. Verbindlich sind die Bedingungen von Miles & More und der jeweiligen Anbieter. Prüfe wichtige Entscheidungen immer dort.
- **Quellen:** Regeln sind als Fakten mit eigenen Worten zusammengefasst und mit Quelle verlinkt. Es werden keine Texte von Drittseiten wiedergegeben.
- **Seats.aero:** Die Prämiensuche nutzt den öffentlichen MCP-Server von Seats.aero. Die Pro-API von Seats.aero ist laut deren Bedingungen nur für nicht-kommerzielle Nutzung erlaubt. Wer das Plugin kommerziell einsetzen will, muss das vorher mit Seats.aero klären.
- **Open Source:** Teile der Struktur und der Seats.aero-Anleitung stammen aus [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit), Copyright (c) 2026 Michael Borohovski, veröffentlicht unter der MIT-Lizenz. Der Lizenz- und Copyright-Hinweis ist in [LICENSE](LICENSE) enthalten.
- **Haftung:** Die Software wird ohne Gewährleistung bereitgestellt, siehe MIT-Lizenz.

## Credits

Abgeleitet aus [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) (MIT), auf Miles & More reduziert und neu geschrieben. Regeln und Quellen u. a. von miles-and-more.com, meilenoptimieren.com, reisetopia.de, pointsmag.com, travel-dealz.de.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
