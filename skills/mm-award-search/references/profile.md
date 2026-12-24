# User profile: where the skills get their context

The plugin does not know the user by itself. Every skill that needs status, home airport or credit card gets the context in this order:

1. **From the user's own tracker** (claude.ai with artifact tools): `list_artifacts` with query “Miles & More Cockpit” (old name: “Miles & More Status-Tracker”), only entries marked `mine` (never a cockpit shared by someone else), then `db_get` with its slug and path `tracker/state`. Relevant fields:
   - `status` (`BASE`, `FTL`, `SEN`, `HON`) and `statusValidUntil`
   - `profile.name`, `profile.home` (home airport), `profile.card`, `profile.cardPlan`, `profile.lang` (`en` or `de`, language of the cockpit)
   - `baseline` (Points, QP, HCP in the account), `miles`, `cardMiles`
   - `entries`: flights and credits with `state` `planned`, `flown` (flown, not credited) or `credited` (in the archive, values already in `baseline`)
   - `vouchers`: `type` (`evoucher`, `lounge`, `first_lounge`, `flexiroam`, `worldshop`, `other` with `name`), `left` of `qty`, `expires` (may be empty). Only count vouchers with `left` above 0 that have not expired
   - `benefits.done`: card and status benefits the user has already set up, ids from `data/mm-benefits.json`
   - `wish`: trip goal or `null`: `to` (airport), `cabin` (`Y`, `W`, `J`, `F`), `trip` (`return`, `oneway`), `persons`, `start` and `end` of the period (may be empty), `miles` (own price per person for the whole trip, `null` = guide price from `data/mm-awards.json`)
   - `asOf`: day of the last comparison with the account (`points`, `miles`). If it is missing or older than 30 days, name the date and recommend a new comparison
   - `levers.done` (completed optimisations), `flightStats` (flown segments by airline group)
   - `history`: one review per completed year (`year`, `p`, `q`, `h`, `reached`, `statusAfter`, `validUntil`). If `year` in the state is older than the current year, the year change is still pending: treat the values as last year's and point to the year change in the cockpit.
   - The result of the last monthly check is a separate document, path `tracker/check`: `date`, `summary`, `snapshot`, `offers`, `offersChecked`. Only the monthly check in `mm-status` writes it.
2. **From a pasted tracker export** (JSON with `state` and `summary`).
3. **From the conversation:** what the user said in this chat.
4. **Ask**, but only what the answer really needs. At most two questions.
5. **Assume**, if a question would break the flow: then mark it clearly, e.g. “Assumption: no status, factor 4”.

If there is no cockpit, offer `/mmsetup` once at the end of the answer: “Shall I set up your personal Miles & More cockpit?”

## What depends on what

| Field | Used for | If unknown |
|---|---|---|
| Status on the flight date | Miles factor (4 without status, 6 or 5 with status) | Ask, or calculate with 4 and name 6 for comparison |
| Home airport | Feeders, departure airport comparison | Ask. Award search still works from FRA, MUC, ZRH, VIE |
| Credit card | Miles exchange, welcome bonus | Name the actions but label them “with a Gold or status card” |
| Target status | Status planning | Next status above the current one |
| Who pays tickets and extras | Booking check | Ask, or “Assumption: company pays the ticket, you pay extras” |

## Tone

Address the user directly. Use the first name from `profile.name` only for the greeting, not in every sentence. Answer in the user's language, amounts in euros (see `output.md`).
