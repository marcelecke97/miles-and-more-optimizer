# Changelog

## 3.16.0 (26/12/2026)
- Seat map: connecting flights are looked up too. Before, a second leg without its own date was skipped without a message.
- If Seats.aero has no data for your day, the cockpit shows the usual aircraft of this flight in the days around it, marked as "Usually".
- The link goes straight to the seat map of the aircraft for more types, e.g. nearly the whole SWISS fleet.
- New under "Trips": "Seat map search" for any flight and any airline. Nothing is saved and your status figures stay the same.
- Stored data stays valid.

## 3.15.0 (25/12/2026)
- New design, made for the phone first: one statement, one action, everything else as calm rows.
- "Overview" opens with what is still missing for your status. The two bars show the account and your planned flights together, a full bar means target reached. They replace the rings and the separate forecast.
- "Optimise": tick off a step with one tap on the circle. Tap the row for the reason and the other actions.
- "Trips": one line per flight. Benefits, lounges, seat map and actions open on tap.
- Everything that opens at the end of a page sits in one framed group: icon, short name, one line that says what is inside. One row is open at a time.
- The line shows live information where there is some, e.g. "3 exchange packages ready" or the next voucher expiry.
- "All tips" (before: "Look up all actions") works like the steps: tick at the left, details on tap. The first 10 are shown, the filter is shorter.
- Vouchers, status benefits and card benefits are three equal rows. The archive only shows once something is credited.
- Light or dark: follows your device, or choose it yourself in the profile under "Appearance".
- Language and help moved into the profile (person icon at the top right).
- The number on "Optimise" now only counts steps due within 14 days.
- The design rules are in `docs/design-guide.md`.
- Stored data stays valid.

## 3.14.0 (25/12/2026)
- New under "Trips": each planned flight has a "Seat map" line. The cockpit finds the aircraft planned for your flight from the flight number and links to its seat map on AeroLOPA.
- Flights from a pasted booking, Gmail or Google Calendar bring their flight numbers along. For existing flights you can enter them in the seat map line.
- The aircraft type comes from Seats.aero, free for flights in the next 60 days. Not every flight is known there, and it names the type, not the cabin version. On the phone Claude adds it in the chat.
- AeroLOPA is an independent site and only linked. The cockpit copies no seat maps and Claude does not open the site.
- Stored data stays valid.

## 3.13.0 (25/12/2026)
- New, optional: flights from Gmail. Write "Find my flights in Gmail" in the chat, pick the booking mails and confirm the flights. Claude only reads the mails you pick.
- Optional button "Search Gmail" in the cockpit under "Trips" › "Paste booking", on the web and in the desktop app. It is off until you write "Turn on Gmail in my cockpit".
- Flight prices from the optional Expedia connector are now split into fare and taxes. That makes the miles calculation more accurate.
- New, optional: flights from Google Calendar. Write "Find my flights in my calendar", or use the button "Search calendar" in the cockpit after "Turn on Google Calendar in my cockpit". Flights already in the cockpit are left out, connections are joined. The calendar is only read, never changed.
- Without Gmail, Google Calendar and Expedia everything works as before. Nothing asks you to connect them.
- Stored data stays valid.

## 3.12.0 (24/12/2026)
- New command `/mmupdate`: brings your cockpit to the version of the installed plugin. It asks no setup questions, keeps your data and tells you briefly what is new.
- The cockpit now shows its version under "?" at the bottom.
- An older plugin never overwrites a newer cockpit.
- Award search results link to Seats.aero as the source.
- Stored data stays valid.

## 3.11.0 (24/12/2026)
- Clearer names and a fourth area: Overview, Optimise, Book and Trips (German: Übersicht, Optimieren, Buchen, Reisen).
- "Book" is now only about planning: trip goal, award search, miles or cash and the connection comparison. The three tools open on tap.
- "Trips" holds your flights and the lounge search.
- Details are folded in: benefits and lounges per flight, each lounge, the ways to close the miles gap and how the trip goal is calculated.
- Stored data stays valid.

## 3.10.0 (24/12/2026)
- New "Lounge search" under "Book a flight": choose an airport and see the lounges you may enter with your status, with location, opening hours and a link. Airline, cabin and Schengen or non-Schengen can be changed. It starts with your home airport.
- Lounges you may not enter are listed separately with the reason. Paid lounges are marked.
- `data/mm-lounges.json` now covers 55 airports instead of 24, checked on 24/12/2026. New: lounges of Star Alliance partners and contract lounges. Opening hours and locations added for the existing airports.
- Contract lounges are confirmed for Eurowings flights only. With another airline the cockpit asks you to check first.
- Rules in the data: partner lounges are for Senator, HON Circle and Business. Frequent Travellers may use the LOT lounges in Warsaw with selected airlines.
- Planned flights use the same rules and link to the search. Eurowings Business now counts for the lounge.
- It is a checked list, not a live query. For other airports the cockpit links to the Lufthansa lounge finder.
- Stored data stays valid.

## 3.9.0 (24/12/2026)
- New "Monthly check" under "Do now". Claude writes once a month what changed, which deadline is next, what to do next and which offers are good. From October the year-end check is included. The cockpit has the text to copy for the scheduled task.
- New traffic light for limited-time offers: good, usual level or weaker than usual, compared with earlier offers, with source and end date. Data in the new `data/mm-offers.json`, checked on 24/12/2026.
- The monthly check updates the offers in the cockpit. An offer that has ended is shown as ended, never as current.
- The result is stored in a separate document `tracker/check`. Your figures in `tracker/state` are not touched.
- Corrected: Gold card welcome bonus (4,000 miles + 40 Points until 31/12/2026, not 20,000), prices for Bundle&Go and Multiply&Go. The welcome bonus only becomes a step when it is a good one.
- Offers can be personalised in your Miles & More account. The terms there decide.
- Stored data stays valid.

## 3.8.0 (23/12/2026)
- New "Trip goal" under "Book a flight": destination, cabin, one way or return, people and period. The cockpit shows the miles needed, what is missing and the fastest way there. Planned flights and exchanges are counted in. The progress also appears on "My status".
- Guide prices come from the fixed Miles & More award chart (as of 3 March 2026, from Europe) in the new `data/mm-awards.json`. Lufthansa, SWISS and Austrian have dynamic prices, so you can enter your own price or take one over from the award search.
- One click starts the award search for the outbound or the return flight. A step reminds you once your miles are enough and the period is within the 60 days of the free search.
- New "Purchase check" under "Do now": type "hotel", "Amazon" or "rental car" and see the best way to earn miles, the ones you have set up first, plus the miles from your card. With an amount it calculates the miles. Rates in the new `data/mm-shopping.json`.
- The step "Look for an award flight" now leads to the trip goal.
- `mm-award-search` starts from the trip goal, `mm-optimizations` answers "how do I earn the most on this purchase?".
- Not included: daily promotions. The cockpit links to the partner.
- Stored data stays valid. New optional field `wish`.

## 3.7.1 (23/12/2026)
- Planned flights list the lounges for the trip: per departure and transfer airport with location, opening hours, services and a link. Chosen by status, cabin, operating airline and Schengen or non-Schengen.
- For the destination the cockpit shows what applies to a return flight. Where no lounge is included (e.g. Barcelona) it names a paid one.
- New data file `data/mm-lounges.json` with 24 airports, checked on 23/12/2026. It is not a complete list. Airports outside it link to the official lounge finder. Outside the hubs some locations come from a specialist site, marked with `source`.
- Stored data stays valid.

## 3.7.0 (23/12/2026)
- New section "My benefits" on "My status": what your status and your credit card include, each with a source. Without a status it shows what the target status would bring.
- Vouchers with remaining quantity and expiry date: eVouchers, lounge vouchers, Flexiroam packages, Worldshop and your own. "Use 1" counts down. From 60 days before the expiry the voucher appears in your next steps.
- Next Extra Benefit with progress (e.g. an eVoucher from 700 QP as a Frequent Traveller). Once reached, a step reminds you to check it, "Received" adds the voucher.
- Planned flights show the matching benefits: lounge, extra bag, check-in, cancellation cover, eVoucher. If the status ends before the flight, its benefits are not shown.
- Benefits that need a one-off registration (Avis, Marriott Bonvoy, Flexiroam, Wolt+) can be ticked off. One step reminds you of the open ones.
- If you are short of your target and hold eVouchers, swapping them for status points is part of the plan.
- New data file `data/mm-benefits.json`, embedded with `tools/build_tracker.py`. `mm-optimizations` answers questions about benefits and vouchers.
- Not included: card benefits of the HON Circle credit card, because no source was checked.
- Stored data stays valid. New optional fields `benefits` and `vouchers`.

## 3.6.0 (23/12/2026)
- "Paste booking" under "My flights": paste the text of a booking confirmation, choose a screenshot or paste one from the clipboard. Claude reads route, date, operating airline, cabin and fare. You check and correct, then the flights are in the forecast. Outbound and return become two entries, a change of cabin becomes separate entries.
- Flights already in the cockpit, past flights that are probably in your balance and airlines without Points are recognised and not ticked.
- Where the cockpit cannot ask Claude (e.g. in the smartphone app), it gives you a sentence to copy. `mm-setup` can now add a booking directly from the chat.
- Date of the figures: miles, Points and QP show when they were last compared with your account. After 30 days, or 3 days after a flight, "Check your balance" appears with a direct way to the screenshot import or "Still correct".
- Fixed: flown flights counted twice when a newly read balance already contained them. The import now asks and moves them to the archive. Under "Profile & balance" the button "Included" does the same.
- Fixed: "Undo" is now also usable while "Profile & balance" is open.
- Stored data stays valid. New optional field `asOf`, taken from the previous source text where possible.

## 3.5.0 (23/12/2026)
- New "Your next step" on "My status": exactly one concrete action from your own data, with gain, deadline and the buttons "Done", "Later" and "Why?". On phones it sits at the very top.
- "Do now" is one list instead of four sections. Every step appears once. General rules stay in the help and in the catalogue ("Look up all actions"). The credit card section is folded in.
- "Done" updates the figures: a CO₂ package is set on the flight, miles exchange, Uptrip and Marriott become entries that wait for the credit. Every tap can be undone.
- "Later" hides a step for 14 days, but brings it back at least 3 days before its deadline.
- New steps: confirm past flights, claim missing credits (up to 6 months back), create a buffer if the status is only reached in December, compare the balance in the last two weeks of the year, look for an award from 30,000 miles, switch to the new year.
- If the target is no longer realistic this year, the cockpit says so and advises against paid boosters.
- Fixed: the miles exchange is possible once per calendar year. The cockpit no longer suggests a second one. Crediting an exchange now updates "exchange used" and card miles.
- Fixed: the CO₂ package is no longer suggested for Eurowings flights (PlanetBlu instead) or for flights that already have a package.
- Stored data stays valid. New optional field `steps`.

## 3.4.0 (21/12/2026)
- English everywhere: repo, README, skills, references, rules, lever catalogue and cockpit are now written in British English.
- Language toggle EN | DE in the cockpit header. English is the default. The choice is stored in `profile.lang` (and in the browser) and survives a reset and a backup restore.
- Numbers, dates and currency follow the language (1,234 and 21/12/2026 in English, 1.234 and 21.12.2026 in German). The AI answers in the cockpit follow the language too.
- Lever catalogue: English first, German under `de` for each lever. Category, effort and frequency are now ids (`status`, `earn`, `redeem`, `card`, `low`/`medium`/`high`). Maintained in `tools/levers_src.py` and `tools/levers_en.py`.
- Setup asks for the language first and stores it as `profile.lang`. Skills answer in the language the user writes in.
- Stored data stays valid. Free-text entries you made earlier keep the language you typed them in.

## 3.3.0 (21/12/2026)
- Setup for colleagues: the skills now find their files in the Claude chat as well. Each skill folder holds a copy of `references/`, `data/` and, for setup, the cockpit template (`skills/mm-setup/assets/cockpit.html`). Paths use `${CLAUDE_SKILL_DIR}` instead of `${CLAUDE_PLUGIN_ROOT}`.
- New script `tools/sync_skills.py` keeps the copies identical (`--check` to verify).
- Setup and profile only use your own cockpit (`mine`), never a shared cockpit of another person.
- Setup updates an existing cockpit with `publish_files` and `slug`. Your data is kept. Fallback to `publish_version` if a file cannot be attached.
- README: installation by ZIP, update steps, note on Pro and Claude Code, maintenance section.
- Cockpit: search description in the page head, otherwise unchanged.

## 3.2.0 (21/12/2026)
- Cockpit simplified: three areas instead of six tabs.
  - **My status:** ring, status, miles with value, credit card, forecast. Segment tiles and the year chart are gone.
  - **Do now:** top 5 levers, "Set up once" list (shopping portal, Amazon, Payback, card exchange, app), path to status, card exchange and next card level. All 57 levers behind "Show all levers".
  - **Book a flight:** award search, miles or cash, connection comparison and "My flights" as one four-step flow.
  - Help (formerly Quick Guide) via "?" at the top right and in the side bar.
  - Screenshot import and "Backup and transfer" moved to "Profile & balance".
  - Removed: comparison of all cards, "Ask Claude", year-end check card in the cockpit (stays as a skill), filters in the flight log.
- Skills reduced from 9 to 5: `mm-status` (status planner and year-end check), `mm-flight` (booking check, miles per flight, miles or cash, booking rules), `mm-award-search`, `mm-optimizations`, `mm-setup`.
- Stored data is unchanged. A previously opened old tab is redirected to the matching new area.

## 3.1.0 (21/12/2026)
- Year change in the cockpit: on the first visit in a new year a dialogue asks whether to switch over. It includes a review of the previous year (Points, QP, HCP, flights, status).
- On switching: Points, QP and HCP go to 0, the status reached is carried over with validity to the end of February of the year after next, card exchange is free again. Miles, card miles, flight log and profile stay.
- "Later" shows the note "Year change pending" at the top. Reviews stay available under "Profile & balance".
- The validity date is calculated instead of a fixed "28 Feb" (leap year 2028).
- Date uses local time instead of UTC.
- The empty cockpit points to `/mmsetup` and "Backup and transfer".
- Year-change rules added to `data/mm-rules.json`.

## 3.0.0 (16/11/2026)
- New command `/mmsetup`: create the cockpit at once, one bundled round of questions, balance by screenshot or browser, confirmation, done.
- The tracker becomes the **Miles & More Cockpit** in the Miles & More colour scheme with six tabs: Dashboard, Flight log & data, Credit cards, Tools, Optimise miles, Quick Guide.
- Dashboard: ring with Points, QP and HCP (account balance only), tiles without duplicates, credit card with automatic switch to the status card, forecast with an "achieved" marker, year chart with a solid line up to today.
- Flight log: filters, statuses planned, flown and credited, archive with "Restore", flown segments by airline group.
- Credit card cockpit: card comparison (MyFlex to HON Circle), card exchange progress, usage tips, next card level with rating.
- Tools: plugin workflows with input in the cockpit, screenshot setup, award search and questions to Claude in the artifact.
- "Backup and transfer" replaces "Import or export data", with an explanation.
- "Member" instead of "no status".

## 2.1.0 (15/11/2026)
- New skill `mm-optimizations`: 57 optimisation levers in four categories with a rating from 1 to 5, gain, cost, effort, frequency, fit and source.
- Catalogue in `data/mm-levers.json`, generated from `tools/levers_src.py`. `tools/build_tracker.py` copies it into the tracker.
- Tracker: "All optimisations" area with filters (category, rating, fitting only, sorting), ticking off with date and a "Done" archive. Yearly levers reopen in the new year.

## 2.0.0 (15/11/2026)
- Usable for everyone: no personal assumptions any more. Context comes from the own tracker or is asked for (`references/profile.md`).
- Tracker v2: profile, credit card with cost and welcome bonus, planned card change, dashed forecast with year chart, flights with segments and info notes, warning when the status deadline is tight.
- `mm-setup`: screenshot or browser login, profile, optional planned flights.
- Card exchange in packs of 5,000.

## 1.x
- First skills, status tracker, test run with 25 test cases.
