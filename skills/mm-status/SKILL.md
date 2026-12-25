---
name: mm-status
description: Plan and secure Miles & More status - calculate Points and Qualifying Points, forecast to 31/12, gap to Frequent Traveller or Senator, cheapest ways to earn Points and QP, the monthly check (what changed, next deadline, current offers compared with earlier ones) and, from October, the year-end check with a dated to-do list. Use for "Will I make my status?", "How many Points am I missing?", "How do I earn QP efficiently?", "What do I need to do before year end?" ("Reicht das für meinen Status?", "Was muss ich vor Jahresende tun?") "Do my monthly check", "Is this promotion any good?" ("Mach meinen Monats-Check", "Lohnt sich die Aktion?") or for a scheduled monthly or year-end run. Also puts Miles & More deadlines and flights into Google Calendar if the user wants that: "Put my deadlines in my calendar", "Trag meine Fristen in den Kalender ein".
---

# Miles & More status

**Output:** Before answering, read and apply `${CLAUDE_SKILL_DIR}/references/output.md`: amounts in euros first, one small chart with the key numbers, cash prices from the sources named there. Get status, home airport, credit card and target as per `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Files:** All paths in this skill are relative to its own folder (`${CLAUDE_SKILL_DIR}`). In the Claude chat this folder lives in the sandbox, so the files are there even without the plugin's main folder.

Rules: `${CLAUDE_SKILL_DIR}/data/mm-rules.json` → `status_levels`, `points_per_segment`, `airlines`, `non_flight_status_sources`.

Three modes:
- **Status plan** (all year): forecast, gap, cheapest actions. Section “Status plan”.
- **Monthly check** (scheduled or on request): what changed, next deadline, next step, offers. Section “Monthly check”.
- **Year-end check** (from October or on request): additionally the section “Year-end check” with deadlines and a dated to-do list.

Status reached in year X is valid until the end of February X+2. The following calendar year counts for the extension.

## Status plan

### Thresholds per calendar year

| Status | Points | of which at least Qualifying Points |
|---|---|---|
| Frequent Traveller | 650 | 325 |
| Senator | 2,000 | 1,000 |
| HON Circle | 6,000 HON Circle Points | only J/F on QP airlines |

QP are the bottleneck. Points can also be topped up via Star Alliance partners and on the ground, QP only via QP airlines and a few ground routes.

### Points per flight segment

| | Economy | Premium Eco | Business | First |
|---|---|---|---|---|
| Continental | 20 | 20 | 40 | 40 |
| Intercontinental | 60 | 80 | 200 | 400 |

- Every segment counts separately. HAM–FRA–JFK in Business = 40 + 200 = 240.
- **QP airlines** (Points + QP): LH, LH City, LX, OS, SN, EN, 4Y, EW, AZ, LO, OU, LG, WK (only LX8000–8499).
- **Other Star Alliance** (Points only): United, Air Canada, Turkish, Singapore etc.
- Award flights earn no Points.

### Calculate the forecast

Inputs: Points and QP so far this year, planned flights (airline, cabin, continental/intercontinental, segments), planned ground sources.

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

Output: position today, forecast to 31/12, gap to FTL and Senator, from which date the status is reached. Name every assumption.

For ongoing tracking point to the **Miles & More Cockpit**: the user's own Miles & More Cockpit (find it with `list_artifacts`, query “Miles & More Cockpit” (old name: “Miles & More Status-Tracker”), otherwise offer `mm-setup`).

- If the user pastes a JSON export from the tracker, use `state` and `summary` as input.
- If the artifact tools are available (claude.ai), read the current state directly: `list_artifacts` (query “Miles & More Cockpit” (old name: “Miles & More Status-Tracker”)), then `db_get` with its slug, path `tracker/state`. Read only, write nothing without the user's consent.

### Basic rule: ground first, close the gap with boosters

On the ground at most about 560 Points but only 100 QP are possible (Marriott 120 + Bundle&Go 300 + welcome bonus 40 + miles exchange 100). At least 225 QP for the FTL must come from flights or boosters. The ground maximum costs at least around €5,300 and is not a purchase recommendation.

Strongest single action: a long-haul Business return with the CO₂ package +80% on both directions. Nonstop from FRA that is 720 Points and QP, with feeders from a regional airport (2 × 40 + 2 × 200) × 1.8 = 864. That reaches the FTL with one trip.

### Earn Qualifying Points efficiently (the bottleneck)

Order by cost per QP, cheapest first:

1. **CO₂ offset package:** up to +80% Points and QP, up to +20% HON Circle Points, no annual cap, often under €0.50 per point. According to meilenoptimieren the best option on price. Since mid-October 2026 also available retroactively for flights already flown in the current year, including other Star Alliance airlines (Points only there). Not possible if a CO₂ contribution was already made via Lufthansa Group. **Cannot be combined with Green Fare.** On business trips the user can add the package privately.
2. **Green Fare:** +20% in Europe and Europe–North Africa, +10% intercontinental, J/F also with extra HCP. Selectable at booking only. Only sensible if no CO₂ package is planned.
3. **Eurowings PlanetBlu** (Eurowings only): Light +5%, Plus +10%, Pro +50% Points and QP, up to +20% HCP. Often under €1 per point. Sweet spot: Eurowings BIZclass on short long-haul or cheap European routes.
4. **Steer business trips to QP airlines:** LH/LX/OS/SN/LO instead of partners. One European Economy segment = 20 QP.
5. **Credit card miles exchange:** per 5,000 card spend miles 20 Points + 20 QP, 5,000 to 25,000 miles (max. 100 Points + 100 QP), 1 exchange per calendar year. Works with Gold, Gold Business and status cards, not with Blue. Spend from the current and previous year counts (personal €50,000, business €25,000).
6. **Uptrip “Ready for Takeoff”:** 5 × 20 = 100 Points + 100 QP. First completion free, then €19.99 each (about €0.80 per Point and QP). The collector cards come from Lufthansa Group boarding passes.
7. **Train with flight number** (Lufthansa Express Rail, AIRail, SWISS Air Rail): 20 Points/QP per Economy segment, 40 Points/QP/HCP in Business/First. Cap 160 QP (FTL), 500 QP (Senator), 1,000 HCP (HON). Only with an LH, OS or LX flight number on the ticket. Express Bus does not count.
8. **eVoucher:** FTL members receive an eVoucher from 700 QP. Swap: 50 Points + 50 QP + 50 HCP per eVoucher, up to 4 per transaction, usually credited within 24 hours. Counts only in the year of the swap, QP count towards Lifetime. Compare the value of an upgrade first.
9. **Extra Benefit from 800 QP** (active FTL): swap up to 20,000 miles at 160 miles per Point/QP for up to 125 Points + 125 QP. Better rate than the miles exchange, miles from any source. Not for first-time FTL, so only from requalification in 2027 and mainly for the path to Senator.

### Earn Points efficiently (without QP)

Points without QP fill the difference between 325 QP and 650 Points:

- **Star Alliance partner flights** (United, Turkish, Singapore …): full Points by table, with a retroactive CO₂ package up to +80%.
- **Marriott Bonvoy:** 40 Points per stay, max. 120 per year, account must be linked to Marriott Bonvoy. Minimum stay is contradictory: 1 night per an article, 2 consecutive nights per the Miles & More page (CHECK). Credited after several weeks, so not a last-minute gap filler.
- **Bundle&Go mile package:** L = 100, XL = 150 Points, max. 300 per year, one bundle per transaction. Only sensible if the purchased miles have a specific goal.
- **Credit card welcome bonus:** 40 Points plus miles, new customers only. Until 31/12/2026 Gold brings 4,000 miles (personal and business), in October and November 2026 it was 20,000 (personal) and 50,000 (business). Compare with `data/mm-offers.json` before recommending it.

### Assumptions that are always named

- **Scope of the CO₂ package:** Whether a package covers all segments of a ticket including feeders or is bought per flight is not documented (CHECK). Calculations such as 864 for HAM–FRA–JFK–FRA–HAM assume all segments. Always name this assumption.
- **Qualification year:** If the user gives figures for a year that has not started yet, treat them as the starting value for that year and say so.

### Timing towards year end

- Credited quickly: eVoucher swap (24 hours), retroactive CO₂ package.
- Slow: Marriott (several weeks). Do not plan it for gaps in December.
- A card switch can, according to readers, influence which year status points count in. Check before a switch in Q4.

### Rule of thumb for FTL requalification

325 QP from flights and QP boosters, the rest of the 650 Points from partner flights or Marriott/Bundle&Go. Example: 12 European segments on QP airlines with the CO₂ package (+80%) = 12 × 36 = 432 QP and Points. Plus 120 Points Marriott and 100 Points/QP credit card = 652 Points, 532 QP. Always state costs and assumptions concretely and compare against a status purchase if Miles & More offers a promotion again (last until 30/09/2026: €650 or 80,000 miles).

Source of the ground rules: https://meilenoptimieren.com/miles-and-more-statuspunkte-am-boden-sammeln/ (as of November 2026).

## Year-end check

Goal: lose nothing by 31/12 that still counts this year.

### Get the position

In this order:
1. Tracker data: on claude.ai via `list_artifacts` (query “Miles & More Cockpit” (old name: “Miles & More Status-Tracker”)) and `db_get` (path `tracker/state`), otherwise ask for a JSON export from the tracker.
2. If both are missing: ask for Points, QP, HON Circle Points of the year, planned flights until 31/12, card spend miles this and last year, Uptrip completions used, eVouchers held.
3. If the run is scheduled and unattended: calculate with the tracker data, name missing values as an assumption at the top, do not wait for answers.

Note: The Miles & More account is binding. Credits for flown segments can take days to weeks.

### Calculate the gap

As above under “Calculate the forecast”: position + flown, not yet credited entries + planned flights until 31/12 against the threshold (FTL 650/325, Senator 2,000/1,000). Result: missing Points and QP, days to year end.

### Sort actions by deadline

**Slow, start by mid-November at the latest:**
- Marriott stays: credited after several weeks, max. 120 Points, no QP. Do not plan them as gap fillers in December.
- Additional flights: booking, flight and credit take time. Name the last sensible flight date (rule of thumb: by about 20/12 so the credit surely counts in the year, assumption).

**Once per calendar year, otherwise the chance is gone:**
- Credit card miles exchange: 5,000 to 25,000 card spend miles in 5,000 packages, 20 Points + 20 QP per package, 1 exchange per year. Check whether already used. Spend from this and last year counts.
- Uptrip: up to 5 completions at 20 Points/QP, collector cards from Lufthansa Group boarding passes. Open completions count.
- Bundle&Go Points (max. 300) only if the miles have a goal.

**Fast, possible even shortly before year end:**
- CO₂ packages retroactively for flights flown in the current year, also Star Alliance partners (Points only there). Up to +80%. Not for flights with Green Fare or an existing CO₂ contribution. The cheapest action per Point.
- eVoucher swap: 50 Points/QP/HCP per eVoucher, usually credited within 24 hours. Counts only in the year of the swap. FTL members receive an eVoucher from 700 QP. Weigh the upgrade value first.
- Extra Benefit from 800 QP (active FTL, not first-time): up to 20,000 miles into 125 Points/QP.

**Special case card switch:** A card switch in Q4 can, according to readers, influence which year status points count in. Check before a switch.

### Output: dated to-do list

```
Position [date]: X / 650 Points, Y / 325 QP. Gap: A Points, B QP. [Target reached / at risk]

By [date]: [action] - +P Points / +Q QP - approx. € - credit: [duration]
...
Buffer after plan: +P Points / +Q QP
```

Rules:
- Cheapest cost per point first, deadlines beat cost.
- Plan a buffer of at least 10% in case a credit does not arrive.
- If the target is already reached: only check whether an action pays off for the next status or for 2 years of validity, otherwise report “nothing to do”.
- If the target is out of reach: say so honestly and re-plan for next year.

Do not execute purchases or exchanges yourself. Only deliver the list.

### Scheduling

The monthly check includes this check from October to December. A separate scheduled task is not needed.

## Monthly check

Goal: a message the user reads in 30 seconds. Works unattended: ask nothing, name assumptions, finish with a result even if a source is missing.

### 1. Read

1. `list_artifacts` with query “Miles & More Cockpit”, only entries marked `mine`. More than one: take the one with the newest `updatedAt` in its state.
2. `db_get` with path `tracker/state` (the figures, see `references/profile.md`) and path `tracker/check` (the previous monthly check, may not exist). Note the `version` of `tracker/check`.
3. If no cockpit can be read: say so in one sentence with the exact error, check the offers anyway and end.

If the task is scheduled weekly because no monthly schedule was available: when the date is after the 7th of the month, end with one sentence and write nothing.

### 2. What has changed

Compare the state with `snapshot` in `tracker/check`: Points, QP, miles, status, new or flown flights. Points and QP lower than before with a new `year` means the year change, not a loss. Without a previous check use entries credited in the last 31 days (`credited.at`). Nothing changed: say exactly that.

If `asOf` is older than 30 days, or a flight has been flown since, the figures are out of date. Then the first recommendation is to compare the balance with the account.

### 3. Next deadline and next step

- **Deadline:** the nearest of: voucher `expires` with `left` above 0, `statusValidUntil`, missing credit of a flown flight (6 months after the flight), start of `wish`, 31 December for everything that counts in the calendar year. Leave out what is more than 6 months away.
- **Next step:** exactly one. Leave out anything in `steps.done`, `levers.done` and `benefits.done`, and anything in `steps.later` with a date in the future.
- **October to December:** run the section “Year-end check” and add its to-do list. Target already reached: one sentence is enough.
- **January, `year` in the state older than the current year:** the next step is the year change in the cockpit.
- Nothing to do: say “Nothing to do this month”. Do not invent a task.

### 4. Offers with traffic light

Base: `data/mm-offers.json`, or `offers` from `tracker/check` if `offersChecked` is newer.

1. Open the `source` of each offer and read the current terms and the end date. Also check the overview https://meilenoptimieren.com/miles-and-more-aktionen/ for new offers that fit the user.
2. Update `now`, `value`, `until` and, where a new record or a new usual level shows, `usual`, `best` and `compare`. Best = last 24 months, usual = median of the last 12 months. If `now` changes, write a new `advice` too.
3. Light by the rule in `_meta.light`: good, usual, weak. Without earlier values there is no light. Never estimate a missing earlier value.
4. A source cannot be read: keep the old entry with its old end date and say that it was not checked. Never extend an end date without a source.
5. In the message name only offers that fit the user (card, status, trip goal) and that are good, plus a warning if a weak offer is tempting. Buying miles is only worth it for a specific award.

### 5. Message

At most 120 words, in the user's language, no chart. From October to December the to-do list comes on top.

```
Monthly check [month]
Changed: ...
Next deadline: [date] ...
Next step: ...
Offers: [good or weak offers with reason and end date, or “nothing worth it”]
```

### 6. Save the result

Only if the user asked for it (the text from the cockpit does) or agrees now. Write only `tracker/check` with `db_write`, `op` `set`, with `ifVersion` if the document exists. Never write to `tracker/state` in this check. If writing is refused, deliver the message and say that the cockpit does not show the result.

```json
{
  "date": "YYYY-MM-DD",
  "summary": [{ "en": "...", "de": "..." }],
  "snapshot": { "year": 2026, "status": "FTL", "p": 0, "q": 0, "h": 0, "miles": 0, "cardMiles": 0, "asOf": "YYYY-MM-DD", "entries": ["<id>:<state>"] },
  "offersChecked": "YYYY-MM-DD",
  "offers": []
}
```

- `summary`: 2 to 4 short sentences, always in both languages: changed, deadline, next step, offer.
- `snapshot`: `p`, `q`, `h` from `baseline`.
- `offers`: all offers in the format of `data/mm-offers.json`, texts in English plus German under `de`. Set `offersChecked` to today only if at least half of the sources could be read.

### Set up the schedule

The cockpit has the text to copy under “Optimise” › “Monthly check”. Suggest the 1st of each month in the morning. If the scheduler has no monthly option, choose weekly on Monday, the check then works only in the first week. The user confirms the schedule themselves.

## Deadlines and flights in Google Calendar (optional)

Only if the user asks for it. Never suggest connecting a calendar, never run this in the monthly check or in any unattended run.

1. Without Google Calendar tools in this chat: say so in one sentence and list the dates in the answer instead.
2. Read the cockpit (`references/profile.md`) and collect what lies in the future:
   - **Deadlines:** vouchers with `left` above 0 and an `expires` date, `statusValidUntil`, missing credit of a flown flight (6 months after the flight), and 31 December for the status goal only if it is still open. Leave out dates that are missing, never estimate one.
   - **Flights:** `entries` with `state` `planned`, only if the user asks for flights too. The cockpit knows the day, not the time.
3. **Avoid duplicates.** For each date call `list_events` for that day, with `eventType` `DEFAULT` and `FROM_GMAIL`. Google can add flights from Gmail by itself: leave out a flight that is already there. An entry starting with “Miles & More:” for the same thing is updated with `update_event`, not created again. Do not repeat other events from the calendar in the answer.
4. Show one list of the new and changed entries with date and title and ask once: “Shall I enter these?” Write nothing before the yes.
5. Create with `create_event`: `summary` starting with “Miles & More:”, e.g. “Miles & More: 2 eVouchers expire”, `allDay` true, `startTime` the day itself and `endTime` the day after, `availability` `AVAILABILITY_FREE`, `visibility` `private`, no attendees, no Meet link. Deadlines get `overrideReminders` with `popup` at 39780 and 9540 minutes, which is 9:00 four weeks and one week before. Flights get no extra reminder.
6. No booking codes, card numbers or balances in title or description.
7. Close with the number of entries. Mention that the calendar does not follow the cockpit by itself: after changes the user asks again.

Only delete entries on request, only those starting with “Miles & More:”, and show them first.
