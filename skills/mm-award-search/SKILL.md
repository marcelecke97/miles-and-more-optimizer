---
name: mm-award-search
description: Finds award flight availability for Miles & More (Lufthansa, SWISS, Austrian and Star Alliance partners) via the official Seats.aero MCP server. Use for questions about free award seats, cheap award days or Business/First with miles ("Prämienflug", "Prämienplätze").
---

# Miles & More award search

**Output:** Before answering, read and apply `${CLAUDE_SKILL_DIR}/references/output.md`: amounts in euros first, one small chart with the key numbers, cash prices from the sources named there. Get status, home airport and credit card as per `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Files:** All paths in this skill are relative to its own folder (`${CLAUDE_SKILL_DIR}`). In the Claude chat this folder lives in the sandbox, so the files are there even without the plugin's main folder.

Searches award seats that can be booked with Miles & More miles. The basis is the Seats.aero MCP server (`seats-aero`) that this plugin brings along. Rules and values are in `${CLAUDE_SKILL_DIR}/data/mm-rules.json`.

## Access

| Situation | Route |
|---|---|
| Default (no subscription) | MCP anonymous. Cached data, departure max. 60 days ahead, 50 hits per query, 1,000 requests per day and IP |
| Specific long-haul more than 60 days ahead | Ask the user whether they want to activate Seats.aero Pro for a month. Then `/mcp` → `seats-aero` → Authenticate |
| `SEATS_AERO_API_KEY` set | Partner API via curl (see below) |

Always call `get_capabilities` first. It shows whether the user is signed in and which time window applies. Never ask for a password or token. Live searches and alerts use up their quota, so ask first.

## Trip goal

If the user names no route, start from `wish` in the tracker state (fields in `references/profile.md`): destination, cabin, period and people. Guide price: `${CLAUDE_SKILL_DIR}/data/mm-awards.json`, `regions` via `airports`, round trip per person from Europe, one way is half. Call it a guide: Lufthansa, SWISS and Austrian use dynamic prices. Compare hits with `wish.miles` or the guide and with the user's miles. Change `wish` only if the user asks for it.

## Search strategy for Miles & More

1. **Filter the programme:** `programs: ["lufthansa"]` for the Miles & More source. For partners with a fixed award chart also query `united` and `aeroplan` as a signal. What shows up there as a saver seat on a Star Alliance airline can often also be booked through Miles & More in class X/I/O.
2. **Departure airports:** Seats.aero covers Miles & More mainly from FRA, MUC, ZRH and VIE. Regional airports (e.g. HAM, DUS, BER) are barely covered. So search from the hubs and plan the feeder from the home airport (`profile.home`) separately.
3. **Set `max_stops`:** The default is 0 (nonstop only). Raise it explicitly for connections.
4. **Cabin:** `business` or `first` for high miles value. Economy awards are rarely worth it (avg. 0.7 cents per mile).
5. **Dynamic prices:** LH, LX, OS, Discover and Air Dolomiti are priced dynamically. Seats.aero filters expensive dynamic awards by default. With Pro set `include_filtered=true` (Partner API) or `show_dynamic_pricing=true` (live), otherwise hits are missing.
6. **Freshness:** Check `minutes_old`. Mark values older than 24 hours as uncertain.

## Check the result before the user acts

- `get_flights` returns no direct search link. Do not invent a link. Name the cross-check route instead: seats.aero with programme “Lufthansa Miles & More” and the route, plus the calendar search on miles-and-more.com. If a tool does return a URL, pass it on.
- Search the whole route including the feeder on miles-and-more.com. Some long-haul awards disappear as soon as a feeder is added.
- Taxes and surcharges are paid in cash. Seats.aero returns them in USD (CAD for Aeroplan). Convert to euros at the ECB rate (see `references/output.md`) and state “X miles + approx. €Z”, USD amount and rate date in small print behind it. The binding euro amount is shown by miles-and-more.com.
- Regional airports often return `ERROR_INDIRECT_ROUTE` on Seats.aero. Do not search from there, search from FRA, MUC, ZRH, VIE.
- For questions on SWISS First remember: as an award it can only be booked by Senator and HON Circle.
- Afterwards use the “Miles or cash” part of the `mm-flight` skill for the cents-per-mile value.
- Mention the hold option: Miles & More holds awards for up to 5 days by phone.

## Source status

The Miles & More source on Seats.aero is marked beta and drops out from time to time. If `get_flights` stays empty for `lufthansa`, point to https://seats.aero/status and fall back to United/Aeroplan signals plus the calendar search on miles-and-more.com. Google Flights serves as a price indicator: cheap cash days on LH/LX/OS are usually cheap award days too.

## Partner API (Pro key only)

```bash
curl -s -H "Partner-Authorization: $SEATS_AERO_API_KEY" \
  "https://seats.aero/partnerapi/search?origin_airport=FRA,MUC,ZRH,VIE&destination_airport=HND,NRT&start_date=2027-05-01&end_date=2027-05-31&cabins=business&sources=lufthansa&include_filtered=true&order_by=lowest_mileage" \
  | jq '.data[] | {date: .Date, route: "\(.Route.OriginAirport)-\(.Route.DestinationAirport)", miles: .JMileageCost, seats: .JRemainingSeats, carriers: .JAirlines, direct: .JDirect}'
```

Routes that Seats.aero tracks for Miles & More: `GET /partnerapi/routes?source=lufthansa`.

The Pro API is for non-commercial use only. Do not use it for travel planning on behalf of a company.

## Limits

- No upgrade availability for Lufthansa. Upgrades run through the online waiting list in the Miles & More account.
- No direct access to the Miles & More account. The tracker provides the miles balance (see `references/profile.md`).
