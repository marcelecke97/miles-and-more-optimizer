# Output rules for all mm skills

Every skill in this plugin applies these rules to its answer.

## 0. Language

Answer in the language the user writes in (English or German). If the cockpit state has `profile.lang`, use that for the first reply and for anything written into the cockpit. Use British English for English text. German text follows Duden. Short sentences, answer first, no em dashes, no semicolons, no exclamation marks.

## 1. Currency: euros first

Seats.aero returns taxes and surcharges in USD (Aeroplan in CAD). Always output euros.

1. Fetch the current ECB reference rate once per answer:
   - claude.ai: WebFetch `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` and read `currency='USD' rate='…'` (or `CAD`).
   - Claude Code: `curl -s https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml | grep -o "currency='USD' rate='[0-9.]*'"`
2. Convert: **euros = USD ÷ rate**. Example: USD 482.90 ÷ 1.08 = €447.
3. Show it as `67,000 miles + approx. €447` followed in small print by `(USD 482.90, ECB rate of DD/MM)`.
4. If no rate is available, name the rate from the last known source and mark it as an assumption. Never leave USD without a euro value.
5. The euro amount on miles-and-more.com is binding. The conversion is an approximation because Miles & More charges its own surcharges in euros.

## 2. Live cash prices

Seats.aero only returns awards. For cash prices use this order:

| Source | Use for | Watch out |
|---|---|---|
| Expedia connector (`search_flights`), optional | Fast, live, many connections. Shows stops, the operating airline per segment, and fare (`base_price`) and taxes (`total_taxes`) separately | Use `base_price` as the fare excl. taxes, converted to euros. It is not documented whether airline surcharges sit in the fare or in the taxes, so call the miles “at least about”. `total_taxes` of 0 (seen with Eurowings) means there is no breakdown: estimate the taxes as below. To see Lufthansa, set `airline_code` to `LH`, the default list is sorted by price. Check the operating airline per segment (codeshare = possibly no QP). Prices may come back in USD: convert as in section 1. If a call fails with `user_locale` or `user_location`, repeat it once without them |
| lufthansa.com via the browser (Claude in Chrome) | Final price with breakdown into fare, surcharges, taxes | Read only, never book |
| Google Flights via the browser | Price trend over many days | No breakdown |

**No connector is required.** If Expedia is not connected, go on with the next source without asking the user to connect it. If none is available, ask for the price or work with the price the user names.

A miles calculation needs the fare excl. taxes. Without a breakdown, estimate the taxes (Europe €50 to €120, long-haul €150 to €400) and say so.

## 3. Small visual

Every answer with numbers gets **one** small chart with the key values. It sits right after the first sentence with the result, the details follow below. Pure rules answers without numbers get no chart.

**Which tool**
- claude.ai with a chart tool (`chart_display_v0`): for bar and line charts. First choice because it renders instantly without code.
- claude.ai with the visualiser (`show_widget`): for progress bars, scales and mini dashboards. Call `read_me` first.
- Claude Code or no chart tool: text chart in a code block with block characters, max. 8 lines, 30 characters wide:

```
Points  ███████████████░░░░░  468 / 650
QP      ████████████████████  428 / 325 ✓
```

**What each skill shows**

| Skill | Chart |
|---|---|
| mm-award-search | Bars: miles price per date or flight, cheapest day highlighted |
| mm-status, status plan | Two progress bars Points and QP with lines at FTL and Senator, forecast lighter |
| mm-status, monthly check | No chart |
| mm-status, year-end check | Progress bars as above plus a timeline of to-dos until 31/12 |
| mm-flight, booking check | Bars: QP per option, base and with bonus side by side |
| mm-flight, earning miles | Bars: miles and Points per option or action |
| mm-flight, miles or cash | Scale of cents per mile with markers at 1.0 / 1.5 / 2.0 and the result |
| mm-flight, award rules | No chart, unless comparing options with numbers |

**Rules**
- One chart per answer, small, max. 6 categories.
- Label axes and units (miles, €, QP).
- Numbers in the chart must match text and table exactly.
- No chart for the chart's sake. If one sentence is enough, one sentence is enough.
