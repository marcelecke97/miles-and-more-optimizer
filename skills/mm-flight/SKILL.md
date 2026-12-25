---
name: mm-flight
description: Everything about a specific flight with Miles & More - check a booking before buying (airline, connection, CO₂ package, Green Fare, PlanetBlu, Express Rail, cost per status point), calculate miles per flight, miles or cash in cents per mile, award rules (bookable airlines, award classes X/I/O, hold, stopover, upgrades, cancellation). Use for "I have to fly to X", "Which connection should I book?", "How many miles will I get?", "Miles or cash?", "Can I book X with miles?" (also in German - "Ich muss nach X fliegen", "Meilen oder bar?").
---

# Book a flight with Miles & More

**Output:** Before answering, read and apply `${CLAUDE_SKILL_DIR}/references/output.md`: amounts in euros first, one small chart with the key numbers, cash prices from the sources named there. Get status, home airport, credit card and target as per `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Files:** All paths in this skill are relative to its own folder (`${CLAUDE_SKILL_DIR}`). In the Claude chat this folder lives in the sandbox, so the files are there even without the plugin's main folder.

Rules: `${CLAUDE_SKILL_DIR}/data/mm-rules.json` → `points_per_segment`, `airlines`, `award_miles_earning`, `award_redemption`, `non_flight_status_sources`. Check entries with `confidence: CHECK` or `LIKELY` on miles-and-more.com before making a binding statement and say so in the text.

Which part fits:
- Pay cash and earn Points → “Check a booking”
- Miles for a flight or ways to earn → “Earn miles”
- Found an award, is it worth it? → “Miles or cash”
- What can be booked with miles? → “Award rules”
- Search free award seats → skill `mm-award-search`

## Check a booking

On business trips the employer often pays the ticket. Then the fare is not the user's money, but bonus packages such as the CO₂ package are. Always ask, or assume and state: **Who pays the ticket, who pays extras?**

### Inputs

- Route and date (required)
- Cabin and budget or travel policy (if the company pays)
- Current position in the year: Points, QP, target (FTL or Senator). If unknown: ask for a tracker export or calculate without a status gap.

### Procedure

1. **Collect options** (2 to 4 realistic variants):
   - Direct or via a hub with a QP airline (LH via FRA/MUC, LX via ZRH, OS via VIE, LO via WAW, SN via BRU, AZ via FCO)
   - Eurowings direct from the home airport (factor 5, QP yes, PlanetBlu possible)
   - Star Alliance partners (Points only, no QP)
   - Train with a flight number as feeder (Lufthansa Express Rail to FRA or MUC, only if on the flight ticket with an LH flight number)
   Fetch cash prices live, in the order from `references/output.md`: Expedia connector, if connected, for connections, fare and taxes, lufthansa.com in the browser for the binding breakdown. Without either, use the price the user names. With Expedia check the operating airline per segment. Mark estimated values as assumptions.

2. **Calculate per option:**
   - Count segments, each continental or intercontinental. A connection doubles the segments and with them Points and QP.
   - Points/QP by table (continental 20/20/40/40, intercontinental 60/80/200/400 for Y/W/J/F). QP only on QP airlines.
   - Miles = fare excl. taxes × 6 (LH, LX, OS, SN, EN, OU, LO, UA, AC, NH) or × 5 (Eurowings, Discover, Luxair, others), for a ticket from a Miles & More airline.
   - Choose a bonus, **only one per flight**:
     - CO₂ package: up to +80% Points/QP, up to +20% HCP. Can also be bought retroactively in the current year. Not for flights with an existing Lufthansa Group CO₂ contribution.
     - Green Fare: +20% Europe, +10% long-haul. At booking only. Cannot be combined with the CO₂ package.
     - PlanetBlu (Eurowings only): +5 / +10 / +50%. Sweet spot Eurowings BIZclass.
   - Cost per status point = surcharge in € / additional QP (or Points). Benchmarks: CO₂ package often under €0.50, PlanetBlu often under €1, Uptrip about €0.80.

3. **Evaluate:**
   - If the user lacks QP for their target, QP count most.
   - If status is safe, miles and travel time count more.
   - Only recommend more connections if the extra benefit clearly justifies the travel time. On business trips respect the travel policy.

### Output format

A short table, then a recommendation in one or two sentences:

| Option | Price | Segments | Points | QP | Miles | Bonus | Cost per QP |
|---|---|---|---|---|---|---|---|

Then:
- **Recommendation:** which option, which bonus.
- **Assumptions:** prices, taxes, package prices.
- **After booking:** buy the CO₂ package straight away or later, check the Miles & More number in the booking, enter the flight in the cockpit under “Trips” → “My flights” as “planned” (find the user's own Miles & More cockpit with `list_artifacts`, query “Miles & More Cockpit”, otherwise offer `mm-setup`).

### Example

Hamburg–Milan, Economy, company pays, the user lacks 120 QP (connections hypothetical, check the schedule before use):
- LH HAM–FRA–MXP: 2 segments = 40 QP, with CO₂ +80% = 72 QP
- Eurowings HAM–MXP direct: 1 segment = 20 QP, with PlanetBlu Pro = 30 QP
- Result: LH via FRA earns 2.4× as many QP. With a short connection time and the same company cost position recommend LH and add the CO₂ package privately.

### Limits
- **Scope of the CO₂ package:** Whether a package covers all segments of a ticket including feeders or is bought per flight is not documented (CHECK). Calculations such as 864 for HAM–FRA–JFK–FRA–HAM assume all segments. Always name this assumption.

- Package prices vary by route and fare. They only show in the booking dialog, so always label them as an estimate.
- On Eurowings BIZclass the cabin was sometimes wrongly shown as Economy when buying the CO₂ package. Check before buying.
- Do not execute a booking. Only recommend.

## Earn miles

### Calculate miles for a flight

**Ticket issued by a Miles & More airline** (LH, LX, OS, SN, EN, 4Y, EW, AZ, LO, OU, LG):

```
Miles = (fare + airline surcharges, excl. taxes/fees) × factor
```

| Status | LH, LH City, LX, OS, SN, EN, OU, LO, UA, AC, NH | Discover, Eurowings, Luxair, others |
|---|---|---|
| no status | 4 | 4 |
| Frequent Traveller and higher | 6 | 5 |

Example with status: €1,000 fare base on LH = 6,000 miles, without status 4,000.

The Expedia connector, if connected, shows fare and taxes separately (limits in `${CLAUDE_SKILL_DIR}/references/output.md`). If only the total price is known, subtract taxes roughly and mark it as an assumption (Europe often €50 to €120, long-haul €150 to €400).

**Ticket issued by a partner airline** (e.g. united.com): distance-based, a percentage of the flight distance per booking class. Point to the Miles & More mileage calculator on miles-and-more.com and do not invent percentages.

### Status on the flight date

The miles factor depends on the status on the flight date (see `${CLAUDE_SKILL_DIR}/references/profile.md`). Without status factor 4. If the status on the flight date is unclear, name both variants.

### Earn miles efficiently

1. **Fly with status factor 6:** book business trips on LH, LX, OS, SN, LO, United, Air Canada, ANA with a Miles & More number. Partner tickets often earn less.
2. **Miles & More credit card:** 1 mile per €2 (Gold personal), business card 1 per €1. Card spend miles also count for the Points exchange (per 5,000 miles 20 Points + 20 QP, max. 25,000 miles per year, Gold, Gold Business, status card only). Double effect. Gold welcome bonus until 30/11/2026: 20,000 miles + 40 Points (personal), 50,000 + 40 (business). According to a reader comment, Revolut spend counts up to €5,000 a month towards card miles (CHECK).
3. **Shopping portal and promotions:** regularly 2 to 4 miles per euro at partners (Booking, car rental). Check before big online purchases.
4. **Hotels and car rental:** choose partners with miles credit if the price is the same.
5. **Buying miles:** Bundle&Go from about 1.18 cents per mile, packages L/XL also earn 100/150 Points. Magazine subscriptions from about 1.06 cents per mile. Only with a specific redemption goal worth over 1.5 cents.
6. **Do not hoard miles without a goal:** dynamic prices and devaluations (Business awards in 2026 on average +6.8% miles and much higher surcharges) erode the value of stored miles.

### Miles expiry

With status miles do not expire, after losing status they stay valid for 36 months. A Miles & More credit card protects them as well.

### Output format

For a flight calculation: table with route, airline, fare base, factor, miles, Points, QP. For an earning strategy: three to five concrete actions with estimated yearly yield and effort.

## Miles or cash

### Formula

```
Value per mile (cents) = (cash price − award surcharges − forgone miles × 1.0 ct) / miles price × 100
```

- **Cash price:** same flight, same cabin, same day. Name the source (miles-and-more.com cash price, Google Flights, airline website).
- **Surcharges:** taxes, fees and surcharges of the award in euros. On LH long-haul in Business often several hundred euros.
- **Forgone miles:** whoever pays cash earns miles. With status factor 6 (LH, LX, OS, SN, EN, OU, LO, United, Air Canada, ANA) or 5 (Discover, Eurowings, Luxair, others) on fare + airline surcharges excl. taxes. Value at 1.0 cent per mile.
- **Forgone status points:** award flights earn no Points and no QP. If the user needs points for their status, show this separately. Use the `mm-status` skill for that.

### Rating

| Cents per mile | Verdict |
|---|---|
| under 1.0 | Weak. Pay cash and earn miles |
| 1.0 to 1.5 | Okay if the miles were saved for this purpose anyway |
| 1.5 to 2.0 | Good |
| over 2.0 | Very good. Book it |

Reference per reisetopia: Economy on average 0.7 cents, Business 1.7 cents, First 2.3 cents.

### Typical patterns

- **European Economy with LH/LX/OS:** dynamic price plus surcharges, mostly under 1 cent. Almost always pay cash.
- **Miles bargains at partners** (Brussels, ITA, LOT): from 12,000 miles Europe return in Economy. Can be worth it, check the surcharges.
- **Long-haul Business/First:** this is where the value is. Partners with a fixed chart (United, ANA, Singapore, Air Canada) often have lower surcharges than LH.
- **Departure abroad** (CPH, AMS, ZRH): compare cash and award prices from there, include the positioning flight from the home airport.

### Output format

Short table with cash price, miles + surcharges, forgone miles, value per mile, verdict. Below it one sentence of recommendation. Clearly mark assumptions (e.g. estimated surcharges) as assumptions.

```python
def cents_per_mile(cash_eur, award_miles, award_cash_eur, fare_base_eur, factor=6, mile_value_ct=1.0):
    forgone = fare_base_eur * factor * mile_value_ct / 100
    return round((cash_eur - award_cash_eur - forgone) / award_miles * 100, 2)
```

## Award rules

### Which airlines can be booked with miles?

- **Miles & More airlines:** Lufthansa, Lufthansa City, SWISS, Austrian, Brussels, Air Dolomiti, Discover, Eurowings, ITA, LOT, Croatia, Luxair.
- **Star Alliance:** all members, including United, Air Canada, ANA, Singapore, Turkish, Thai, TAP, EVA, Air India, Air New Zealand, Asiana, Avianca, Copa, EgyptAir, Ethiopian, Shenzhen, South African.
- **Bilateral partners:** e.g. Cathay Pacific, Air Astana, LATAM. Check availability case by case.

### Pricing logic

| Airline group | Price | Consequence |
|---|---|---|
| LH, LH City, LX, OS, Discover, Air Dolomiti | dynamic, follows the cash price | Cheap cash days = cheap award days. Google Flights as an indicator |
| All other partners | fixed award chart | Only availability in X/I/O counts. This is where the award search helps most |

Taxes, fees and surcharges always have to be paid in cash. Miles no longer cover them.

### Award classes for partners

Partner flights can reliably be booked only in **X (Economy), I (Business), O (First)**. On united.com (without login) the class can be read in the flight details.

### Hold

Up to **5 days** free of charge by phone via the Miles & More Service Center. Applies to LH, LX, OS, SN and selected Star Alliance partners. For scarce Business/First seats hold first, then sort out surcharges and leave in peace.

### Feeder from the home airport

Long-haul awards mostly start from FRA, MUC, ZRH or VIE. Some awards can no longer be booked with a feeder. Always test the complete route from the home airport to the destination on miles-and-more.com. Alternative: book the feeder in cash, plan the minimum connection time generously.

### Other products

- **Stopover:** up to 2 stopovers or open jaws per outbound and return on 3-region awards (LIKELY).
- **Round the World:** 195,000 (Y) / 400,000 (J) / 540,000 (F) miles, cross the Atlantic and Pacific, max. 7 stopovers, 10 segments, by phone only.
- **Miles bargains:** only at partners now, changing monthly. European Economy from 12,000 miles return.
- **LH First:** no longer released to partner programmes. Miles & More is the only miles route.
- **SWISS First as an award:** only for Senator and HON Circle.

### Upgrades

Since 17 February 2026 via the online waiting list under “Current bookings”. Frequent Travellers have no upgrade priority and no eVouchers (exception: 1 eVoucher as Extra Benefit from 700 QP). The award search shows no LH upgrade availability.

### Cancellation

Flex awards in Economy, Premium Economy and Business have been cancellable free of charge again since June 2026. For other fares check the fee in the fare.
