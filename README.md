# Miles & More Optimizer

A plugin for Claude that helps you get more out of your Lufthansa Miles & More flights: plan your status, find award flights, use miles well. It includes a personal cockpit that shows only your real data. The cockpit and the skills work in English and German.

**Quick start:** install the plugin, then type `/mmsetup`. Claude creates your cockpit, reads your balance from a screenshot or the browser and asks the rest in one round. After a few minutes your personal status is in place.

Unofficial. Not an offer from Lufthansa or Miles & More. All rules with date and source are in [`data/mm-rules.json`](data/mm-rules.json).

## What you can do with it

| Ask Claude, for example | What happens |
|---|---|
| `/mmsetup` | Claude creates your personal cockpit and takes your balance from a screenshot or a login in which Claude only reads |
| "Is this enough for Frequent Traveller this year?" | Forecast for Points and Qualifying Points with the cheapest ways to close the gap |
| "Find business award seats from FRA to Tokyo in the next 4 weeks." | Live search for free award seats via Seats.aero |
| "70,000 miles + €450 or €2,900 in cash?" | Value per mile in cents, including the miles you forgo when paying cash |
| "I have to go to Milan, the company pays. What should I book?" | Comparison of connections by Points, QP and miles, with cost per status point |
| "Do my monthly check" | What changed, the next deadline, your next step and which current offers are good. Can run by itself on the 1st of every month |
| "Year-end check" | Dated to-do list up to 31 December so nothing expires |
| "What else can I optimise?" | All 57 levers rated and filtered by your profile, completed ones ticked off |

## Language

English is the default. The cockpit has an **EN | DE** toggle in the header. The choice is stored in your profile (`profile.lang`) and in the browser, and survives a reset and a backup restore. Numbers, dates and currency follow the language. The skills answer in the language you write in, and `/mmsetup` asks for your language first.

## What is included

| Skill | Purpose |
|---|---|
| `mm-setup` (command `/mmsetup`) | First step: create the cockpit, balance, profile, credit card, optional flights |
| `mm-status` | Status forecast, gap to Frequent Traveller or Senator, cheapest Points and QP, monthly check, year-end check from October |
| `mm-flight` | Everything about one flight: check the booking, miles per flight, miles or cash, award rules |
| `mm-award-search` | Award seats via the Seats.aero MCP server (free up to 60 days ahead) |
| `mm-optimizations` | Catalogue of all levers (status, earning miles, redeeming, credit card) with rating, filter and tick-off |

Also:
- **Cockpit** (`tracker/index.html`): starts empty with instructions and no sample data. Four areas:
  - **Overview:** status, Points and QP with target, miles, credit card, the forecast to 31 December and your single most important next step. Your figures show when they were last compared with your account. "My benefits" lists what your status and card include and keeps track of vouchers and their expiry dates.
  - **Optimise:** one list of concrete next steps from your own figures, sorted by benefit and deadline, each with "Done", "Later" and "Why?". Your credit card and all 57 levers ("Look up all actions") are folded in below. The purchase check shows the best way to earn miles before you buy. The monthly check shows its last result and rates current offers against earlier ones.
  - **Book:** set a trip goal and see how many miles are missing. Award search, miles or cash and the connection comparison for Points open on tap.
  - **Trips:** "My flights" with planned and flown flights, their benefits and lounges. Paste a booking confirmation or a screenshot and Claude fills in the flights. The lounge search shows for 55 airports which lounges your status opens, where they are and when they are open.
  - Top right: "?" for help and basics, "Profile & balance" with screenshot import, backup and review, and the EN | DE toggle.
- **MCP server:** only `seats-aero` (https://seats.aero/mcp), usable anonymously.
- **Output rules** (`references/output.md`): amounts in euros, one small chart per answer.

## Installation

You need a paid Claude plan (Pro is enough). The cockpit is an artifact and runs in the Claude app: in the browser on claude.ai, in the desktop app and in Cowork.

### With a ZIP (for colleagues)

1. Save the ZIP file you received. Do not unzip it.
2. In Claude open **Customize › Plugins** (https://claude.ai/customize/plugins).
3. Choose **Add › Upload plugin** and select the ZIP.
4. In the plugin open the **Connectors** tab, add **Seats.aero** and connect it. Without this step everything works except the award search.
5. Open a new chat and type **`/mmsetup`** (or "Set up my Miles & More cockpit"). You can send screenshots of your Miles & More account right away.

Claude creates its own artifact "Miles & More Cockpit" in your account. Only you see it, and your data is stored only there. On first opening, Claude asks whether the cockpit may use Claude and the Seats.aero connector.

### Update to a new version

1. **Customize › Plugins**, open "Miles & More Optimizer", choose **Remove** in the menu.
2. Upload the new ZIP as above.
3. New chat, `/mmsetup`. Claude finds your cockpit, installs the new version and keeps your data.

Removing the plugin does not delete your cockpit. The cockpit is a separate artifact in your account.

### Via GitHub (with access to the repo)

The repo is private. With access you can use **Add › Add marketplace** with `marcelecke97/miles-and-more-optimizer` instead of the ZIP. Claude then asks for your GitHub account. Updates come through **Check for updates**, without a new ZIP.

### Claude Code

```bash
claude
/plugin marketplace add marcelecke97/miles-and-more-optimizer
/plugin install miles-and-more-optimizer@marcelecke
```

Claude Code has no artifacts. Setup creates the cockpit there as an HTML file that you open in the browser. The data then stays in that browser only.

### Maintaining the plugin

The source for shared files is the main folder: `data/`, `references/`, `tracker/index.html`. In the Claude chat a skill only gets its own folder, so every skill folder holds a copy. After every change in the main folder:

```bash
python3 tools/sync_skills.py
```

The lever catalogue is generated. English texts live in `tools/levers_en.py`, German texts and the other fields in `tools/levers_src.py`. After editing them:

```bash
python3 tools/levers_src.py && python3 tools/build_tracker.py && python3 tools/sync_skills.py
```

Build a ZIP for distribution:

```bash
python3 tools/sync_skills.py --check && git archive --format=zip -o miles-and-more-optimizer.zip HEAD
```

The ZIP contains only plugin files and the empty cockpit template, no personal data.

## Privacy and security

- Claude **never** asks for a password, PIN, service card number or 2FA code. With the browser route you log in yourself and Claude only reads.
- Claude books nothing, exchanges no miles and changes nothing in your Miles & More account.
- The tracker stores only what you confirm: first name, home airport, status, points, miles, credit card type, planned flights. No card or service card numbers.
- Seats.aero is used anonymously. A Pro subscription is optional and only needed for searches more than 60 days ahead.

## Currency of the rules

Miles & More changes its rules several times a year. Every rule in `data/mm-rules.json` has a verification date and a confidence level (`VERIFIED`, `LIKELY`, `CHECK`). The skills name uncertain rules as such. Your Miles & More account is always authoritative.

Rules as of 15 November 2026.

## Legal

- **Unofficial:** This project is not connected to Deutsche Lufthansa AG, Miles & More GmbH or Deutsche Bank. "Lufthansa", "Miles & More" and all airline and card names are trademarks of their owners and are named only to describe what the plugin is for. No logos are used.
- **No advice:** All information on miles, status points, credit cards and costs is without guarantee. The terms of Miles & More and the respective providers are binding. Always check important decisions there.
- **Sources:** Rules are summarised as facts in our own words and linked to their source. No text from third-party sites is reproduced.
- **Seats.aero:** The award search uses the public MCP server of Seats.aero. According to its terms, the Seats.aero Pro API is only permitted for non-commercial use. Anyone who wants to use the plugin commercially must clear this with Seats.aero first.
- **Open source:** Parts of the structure and of the Seats.aero guide come from [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit), Copyright (c) 2026 Michael Borohovski, released under the MIT licence. The licence and copyright notice is in [LICENSE](LICENSE).
- **Liability:** The software is provided without warranty, see the MIT licence.

## Credits

Derived from [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) (MIT), reduced to Miles & More and rewritten. Rules and sources include miles-and-more.com, meilenoptimieren.com, reisetopia.de, pointsmag.com, travel-dealz.de.

## Licence

MIT, see [LICENSE](LICENSE).
