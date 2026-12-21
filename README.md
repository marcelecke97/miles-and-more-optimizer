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
| `mm-status` | Statusprognose, Lücke zu Frequent Traveller oder Senator, günstigste Points und QP, ab Oktober Jahresend-Check |
| `mm-flight` | Rund um einen Flug: Buchung prüfen, Meilen je Flug, Meilen oder bar, Prämienregeln |
| `mm-award-search` | Prämienplätze über den Seats.aero MCP-Server (gratis bis 60 Tage im Voraus) |
| `mm-optimizations` | Katalog aller Hebel (Status, Meilen sammeln, Einlösen, Kreditkarte) mit Bewertung, Filter und Abhaken |

Außerdem:
- **Cockpit** (`tracker/index.html`): startet leer mit Anleitung, keine Beispieldaten. Drei Bereiche:
  - **Mein Stand:** Status, Points und QP mit Ziel, Meilen, Kreditkarte und ein Satz Prognose bis 31.12.
  - **Jetzt tun:** deine Top 5 Hebel, einmal einzurichtende Sammelwege (Shopping-Portal, Amazon, Payback, Kartentausch, App), dein Weg zum Status und das nächste Kartenlevel. Alle 57 Hebel hinter „Alle Hebel anzeigen“.
  - **Flug buchen:** ein Ablauf aus Prämiensuche, Meilen oder bar, Verbindungsvergleich für Points und „Meine Flüge“ mit geplanten und geflogenen Flügen.
  - Oben rechts „?“ für Hilfe und Grundlagen und „Profil & Kontostand“ mit Screenshot-Import, Sicherung und Rückblick.
- **MCP-Server:** nur `seats-aero` (https://seats.aero/mcp), anonym nutzbar.
- **Ausgaberegeln** (`references/output.md`): Beträge in Euro, eine kleine Grafik pro Antwort.

## Installation

Du brauchst ein bezahltes Claude-Abo (Pro reicht). Das Cockpit ist ein Artifact und läuft in der Claude-App: im Browser auf claude.ai, in der Desktop-App und in Cowork.

### Mit ZIP (für Kollegen)

1. Die ZIP-Datei von Marcel speichern. Nicht entpacken.
2. In Claude **Anpassen › Plugins** öffnen (https://claude.ai/customize/plugins).
3. **Hinzufügen › Plugin hochladen** wählen und die ZIP auswählen.
4. Im Plugin den Reiter **Connectors** öffnen und **Seats.aero** hinzufügen und verbinden. Ohne diesen Schritt geht alles außer der Prämiensuche.
5. Einen neuen Chat öffnen und **`/mmsetup`** eingeben (oder „Richte mein Miles & More Cockpit ein“). Screenshots deines Miles & More Kontos kannst du direkt mitschicken.

Claude legt dabei ein eigenes Artifact „Miles & More Cockpit“ in deinem Konto an. Nur du siehst es, deine Daten liegen nur dort. Beim ersten Öffnen fragt Claude, ob das Cockpit Claude und den Seats.aero Connector nutzen darf.

### Update auf eine neue Version

1. **Anpassen › Plugins**, „Miles & More Optimizer“ öffnen, im Menü **Entfernen**.
2. Die neue ZIP wie oben hochladen.
3. Neuer Chat, `/mmsetup`. Claude findet dein Cockpit, spielt die neue Version ein und behält deine Daten.

Das Entfernen des Plugins löscht dein Cockpit nicht. Das Cockpit ist ein eigenes Artifact in deinem Konto.

### Über GitHub (mit Zugang zum Repo)

Das Repo ist privat. Mit Zugang geht statt der ZIP auch **Hinzufügen › Marketplace hinzufügen** mit `marcelecke97/miles-and-more-optimizer`. Claude fragt dann nach deinem GitHub-Konto. Updates kommen über **Nach Updates suchen**, ohne neue ZIP.

### Claude Code

```bash
claude
/plugin marketplace add marcelecke97/miles-and-more-optimizer
/plugin install miles-and-more-optimizer@marcelecke
```

In Claude Code gibt es keine Artifacts. Das Setup legt das Cockpit dort als HTML-Datei an, die du im Browser öffnest. Die Daten bleiben dann nur in diesem Browser.

### Für die Pflege des Plugins

Quelle für gemeinsame Dateien ist der Hauptordner: `data/`, `references/`, `tracker/index.html`. Im Claude-Chat bekommt ein Skill nur seinen eigenen Ordner, deshalb liegt in jedem Skill-Ordner eine Kopie. Nach jeder Änderung im Hauptordner:

```bash
python3 tools/sync_skills.py
```

ZIP für die Weitergabe bauen:

```bash
python3 tools/sync_skills.py --check && git archive --format=zip -o miles-and-more-optimizer.zip HEAD
```

Die ZIP enthält nur Plugin-Dateien und die leere Cockpit-Vorlage, keine persönlichen Daten.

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
