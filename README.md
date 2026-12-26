# Miles & More Optimizer (unofficial)

A plugin for Claude that helps you get more out of Miles & More: plan your status, use your benefits, find award flights and spend miles well. You get a personal cockpit with your own figures, in English or German.

**You need Claude Pro or higher.** The free award search covers the next 60 days only. See [requirements and limits](#requirements-and-limits).

![Cockpit overview with status, next step, miles and credit card](docs/images/overview.png)

*Sample data. Your own cockpit starts empty and only shows figures you confirm.*

> This is a private, non-commercial project. It is not affiliated with, endorsed by or supported by Deutsche Lufthansa AG or Miles & More GmbH.

## Requirements and limits

| | You need | Good to know |
|---|---|---|
| **Claude** | **Claude Pro or higher** (Pro, Max, Team or Enterprise) | The free plan is not enough |
| **Miles & More** | Your own free membership | A screenshot of your account is enough. Claude never needs your password |
| **Award search** | [Seats.aero](https://seats.aero), free and without an account | **Only flights in the next 60 days.** Everything else works without Seats.aero |
| **Gmail, Google Calendar, Expedia** | Nothing, all three are optional | [Extra convenience](#optional-connectors) if you already use them |

**Why Claude Pro?** The cockpit saves your figures inside Claude and connects to the award search. Claude offers [storage and connectors in artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts) from the Pro plan upwards. On Team and Enterprise an owner may have to allow plugins and connectors first. Set up the plugin on the web or in the desktop app.

**Why only 60 days?** Miles & More offers no public interface for award seats, so this plugin asks Seats.aero, an independent search service. Seats.aero limits its free access. This plugin cannot change that:

| Award search | Seats.aero free | [Seats.aero Pro](https://seats.aero/register) (paid, optional) |
|---|---|---|
| How far ahead | Next 60 days | Up to a full year |
| Results | Saved results, can be a day old or more | Also live search |
| Connecting flights | Not promised, but found in our test | Yes |
| Requests per day | 1,000 per internet connection | Depends on your account |

Source: [Seats.aero, Free vs. Pro](https://docs.seats.aero/article/119-free-vs-pro-whats-included) and [AI assistants](https://docs.seats.aero/article/137-how-to-use-seats-aero-with-chatgpt-claude-gemini-and-other-ai-assistants), as of 24 December 2026.

- **Trip further away?** Set it as a trip goal. The cockpit tells you from which day the free search covers it. Until then, search on [miles-and-more.com](https://www.miles-and-more.com).
- **Coverage:** For Miles & More, Seats.aero mainly covers Frankfurt, Munich, Zurich and Vienna. Search from there and plan the feeder flight separately.
- **Not guaranteed:** Award seats go quickly. Check on miles-and-more.com before you plan around a result. You also book there, not here.
- **No live balance:** Miles & More offers no public interface for your account. You update your figures with a new screenshot.

## Get started

1. In Claude open [**Customize › Plugins**](https://claude.ai/customize/plugins), choose **Add › Add marketplace** and enter `marcelecke97/miles-and-more-optimizer`.
2. Add the plugin "miles-and-more-optimizer".
3. Optional, for the award search: open the plugin, go to the **Connectors** tab and connect **Seats.aero**.
4. Open a new chat and type **`/mmsetup`**.

Claude creates your cockpit, reads your balance from a screenshot and asks the rest in one round.

### Optional connectors

The plugin works fully without them. Connect them in Claude under **Customize › Connectors** if you like. They cost nothing extra.

| Connector | With it | Without it |
|---|---|---|
| **Gmail** | "Find my flights in Gmail" fills in your trips from the booking mails you pick | Paste the booking or send a screenshot |
| **Google Calendar** | "Find my flights in my calendar" takes over flights from your main calendar. You add the cabin | Paste the booking or send a screenshot |
| **Expedia** | Live flight prices split into fare and taxes, for a more accurate miles calculation | Claude looks up prices in the browser or uses the price you name |

You can also have the buttons "Search Gmail" and "Search calendar" in the cockpit (web and desktop app). Both are off by default. Write "Turn on Gmail in my cockpit" or "Turn on Google Calendar in my cockpit", and "Turn off ..." to remove them.

## What it looks like

**Optimise** turns your figures into a list of concrete steps, sorted by benefit and deadline.

![List of next steps with gain and deadline, a circle to tick each one off](docs/images/optimise.png)

It works on the phone too.

| Overview | Book | Trips |
|---|---|---|
| ![Overview on a phone](docs/images/phone-overview.png) | ![Trip goal and award search on a phone](docs/images/phone-book.png) | ![Planned flights on a phone](docs/images/phone-trips.png) |

- **Overview:** status, Points, Qualifying Points (QP), miles, credit card, benefits, vouchers and your most important next step.
- **Optimise:** all steps, a purchase check that shows the best way to earn miles, a monthly check and 57 rated actions to look up.
- **Book:** trip goal, award search, miles or cash, and a comparison of connections by Points.
- **Trips:** your flights with benefits, lounges and a link to the seat map on [AeroLOPA](https://www.aerolopa.com). Paste a booking confirmation and Claude fills in the flights. The lounge search covers 55 airports, the seat map search any airline.

In the Claude smartphone app the cockpit cannot ask Claude or search awards by itself. It gives you a sentence to copy into the chat instead.

## Ask Claude

| You write | You get |
|---|---|
| `/mmsetup` | Your personal cockpit, or a new balance in the existing one |
| `/mmupdate` | Your cockpit in the version of the installed plugin |
| "Is this enough for Frequent Traveller this year?" | A forecast and the cheapest ways to close the gap |
| "Find business award seats from Frankfurt to Tokyo in the next 4 weeks." | Free award seats via Seats.aero |
| "70,000 miles + €450 or €2,900 in cash?" | The value per mile in cents and a recommendation |
| "I have to go to Milan, the company pays. What should I book?" | Connections compared by Points, QP and miles |
| "Do my monthly check" | What changed, the next deadline and which offers are good |

You can write in English or German. You switch the cockpit between **EN | DE** in your profile (person icon at the top right).

## Update

The plugin and your cockpit are separate, so an update has two steps:

1. Get the new plugin version: select **Check for updates** on the marketplace in **Customize › Plugins**, or turn on **Sync automatically**.
2. Open a new chat and type **`/mmupdate`**. Your data stays.

The cockpit shows its version in the help, at the bottom: person icon › **Help and basics**.

<details>
<summary>Install from a ZIP file</summary>

1. Save the ZIP file. Do not unzip it.
2. In **Customize › Plugins** choose **Add › Upload plugin** and select the file.
3. Continue with step 3 under "Get started".

To update, open the plugin, choose **Remove** in its menu, upload the new ZIP and type `/mmupdate` in a new chat. Removing the plugin does not delete your cockpit.

</details>

<details>
<summary>Use it in Claude Code</summary>

```bash
claude
/plugin marketplace add marcelecke97/miles-and-more-optimizer
/plugin install miles-and-more-optimizer@marcelecke
```

Without artifacts, setup creates the cockpit as an HTML file that you open in the browser. The data then stays in that browser only.

</details>

## Your data

- The cockpit is an artifact in your own Claude account. It is private unless you share it.
- It stores what you confirm: first name, home airport, status, Points, miles, type of credit card, flights and vouchers. No card numbers and no service card numbers.
- Screenshots and figures you send are processed by Claude under the terms of your Claude account. The author of this plugin receives nothing.
- An award search sends route, dates and cabin to Seats.aero. A price search via Expedia sends route and dates to Expedia. The cockpit loads its fonts from Google Fonts.
- Gmail is only used if you ask for it. Claude searches for airline booking mails, opens only the ones you pick and takes over only the flights.
- Google Calendar is only used if you ask for it. Claude searches your main calendar for flights and never changes an entry.
- **Never give Claude your password, PIN or a 2FA code.** The plugin does not ask for them. The screenshot is the recommended way to take over your balance. If you use the browser instead, you log in yourself and Claude only reads.
- The plugin books nothing, exchanges no miles and changes nothing in your Miles & More account.

## How reliable are the rules?

Miles & More changes its rules several times a year. The rulebook [`data/mm-rules.json`](data/mm-rules.json) rates its entries as `VERIFIED`, `LIKELY` or `CHECK`. Main rules as of 15 November 2026, lounges and offers as of 24 December 2026. Offers and award prices change often, so check them before you act. Your Miles & More account and the official terms always decide.

Found something outdated? Open an issue with a link to the source. Please do not post screenshots of your account.

## For developers

<details>
<summary>Structure and maintenance</summary>

| Skill | Purpose |
|---|---|
| `mm-setup` | Create and update the cockpit, balance, profile, flights |
| `mm-status` | Status forecast, monthly check, year-end check |
| `mm-flight` | Booking check, miles per flight, miles or cash, award rules |
| `mm-award-search` | Award seats via the Seats.aero MCP server |
| `mm-optimizations` | Catalogue of all actions |

The source is in `data/`, `references/` and `tracker/index.html`. Every skill folder holds a copy, because a skill in the Claude chat only gets its own folder. After a change:

```bash
python3 tools/levers_src.py      # only after changes to the action catalogue
python3 tools/build_tracker.py   # writes the data into the cockpit
python3 tools/sync_skills.py     # copies the files into the skills
node tools/screenshots.js        # new pictures for this page, needs Playwright
```

Build the ZIP:

```bash
python3 tools/sync_skills.py --check && git archive --format=zip -o miles-and-more-optimizer.zip HEAD
```

The pictures use the invented data in [`docs/sample-state.json`](docs/sample-state.json).

</details>

## Legal

- **Trademarks:** "Miles & More", "Lufthansa" and all other airline, card and partner names belong to their owners. They are used only to say what this plugin works with. No official logos are used. The card in the cockpit is a simplified drawing, not a real card design.
- **No guarantee:** Miles, Points, prices and card details are given without guarantee and are not financial advice. The software comes without warranty, see [LICENSE](LICENSE).
- **Sources:** Rules and offers are summarised in our own words, with links to the sources.
- **Seats.aero:** Award data comes from [Seats.aero](https://seats.aero), an independent service with its own [terms](https://seats.aero/terms). Using its API or the data from it for a commercial purpose needs written permission from Seats.aero.
- **Personal use:** Miles & More does not allow trading miles, Points or awards. This plugin is not made for that.

## Licence and credits

[MIT](LICENSE), copyright (c) 2026 Marcel Ecke. The licence covers the code and texts of this project, not the trademarks or the content of linked sites.

Derived from [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit), copyright (c) 2026 Michael Borohovski, MIT. Reduced to Miles & More and rewritten.
