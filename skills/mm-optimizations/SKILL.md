---
name: mm-optimizations
description: Shows all Miles & More optimisation options as a rated catalogue (status Points and QP, earning miles, redeeming miles, credit card), filtered by the user's profile, with done status from the tracker. Use for "What else can I optimise?", "Show me all options", "Which actions have I not used yet?", "What is worth it for me?" ("Was kann ich noch optimieren?") to tick actions off as done, or for benefits and vouchers: "What does my status give me?", "Which benefits does my card have?", "Which vouchers expire soon?" ("Was bringt mir mein Status?", "Welche Gutscheine laufen ab?"), or before a purchase: "How do I earn the most miles on this hotel?" ("Wie sammle ich beim Einkauf die meisten Meilen?").
---

# All optimisations

**Output:** Before answering, read and apply `${CLAUDE_SKILL_DIR}/references/output.md`. Context as per `${CLAUDE_SKILL_DIR}/references/profile.md`.

**Files:** All paths in this skill are relative to its own folder (`${CLAUDE_SKILL_DIR}`). In the Claude chat this folder lives in the sandbox, so the files are there even without the plugin's main folder.

Catalogue: `${CLAUDE_SKILL_DIR}/data/mm-levers.json` (57 actions, date in `_meta.last_verified`). Every action has `id`, `cat` (`status`, `earn`, `redeem`, `card`), `title`, `what`, `gain`, `cost` (English), `de` (the same four texts in German), `rating` (1 to 5), `effort` (`low`, `medium`, `high`), `freq`, `requires`, optional `until`, `source`, `confidence`. Use the `de` texts if the user writes German or `profile.lang` is `de`.

## Benefits and vouchers

For questions about what a status or card includes, use `${CLAUDE_SKILL_DIR}/data/mm-benefits.json`: `benefits` (filter by `status` or `card`, status cards are `FTL` and `SEN`) and `extra_benefits` (thresholds per calendar year). Texts in German under `de`. Vouchers are in the tracker state under `vouchers`.
- Name only the benefits that apply to the user, the condition that matters and the source. Check entries with `confidence: LIKELY` in the official terms before a binding statement.
- With `activate`, say whether it is already set up (`benefits.done`).
- Lounges per airport: `${CLAUDE_SKILL_DIR}/data/mm-lounges.json` (`_meta.note` explains the fields). Name location, services and link, and say that opening hours can change. Airports not in the list: check the official lounge finder. Check `partner`, `no_ftl`, `ftl_airlines`, `only_airlines` and `not_airlines` before you say a lounge is included. For a quick look the user can open "Lounge search" under "Book a flight" in the cockpit.
- Vouchers: sort by expiry date and suggest a concrete use, for example on a planned flight. Do not redeem anything yourself.

## Procedure

1. **Get profile and done items** (see `references/profile.md`). In the tracker state, done actions sit under `levers.done` as `{ "<id>": "<date>" }`. Yearly actions (`freq` = “yearly”) only count as done in the year of the date.
2. **Determine fit per action** from `requires`:
   - `flight`: only relevant if the user flies or plans flights.
   - `card`: only with one of the named card types (`profile.card`).
   - `cardNone`: only without a Deutsche Bank Miles & More card in the last 12 months.
   - `status`: only with one of the named statuses.
   - `minQP`: only from this many QP in the year (forecast counts).
   - `statusOrPlanned`: status held or `profile.cardPlan` set.
   - `until`: expired after this date. Then show the action as “expired, watch for a new promotion”.
3. **Filter** by what the user asks: category, minimum rating, “only matching”, “only open”. Without input: open and matching actions, sorted by rating, then effort.
4. **Weight personally:** if QP are missing for the target status, move actions tagged `qp` up. If status is safe, move earning and redeeming actions up.

## Before a purchase

Use `${CLAUDE_SKILL_DIR}/data/mm-shopping.json`: find the category, take its `ways`, put those the user has set up first (`levers.done` or `benefits.done`), then sort by miles. Add the miles from the user's card (`card_rate`). `promo_max` applies only in promotions, so say that and check the current promotion with the partner before naming a rate.

## Output

- One sentence on the position: “Of 57 actions, X fit you and you have done Y.”
- Small chart: bars of open vs. done actions per category.
- Table of the top actions (max. 10): rating as ★, title, gain, cost, effort, frequency.
- Below, grouped: “Does not fit right now” with the reason (e.g. “needs a Gold card”) and “Expired”. In full only on request.
- Mark actions with `confidence` LIKELY or CHECK as “please check”. Link the source.

## Ticking off

If the user says they already do something or have done it:
1. Name the matching `id` from the catalogue and let them confirm.
2. claude.ai: `db_get` on `tracker/state`, then `db_write` with `levers.done.<id> = "<today's date>"`, everything else unchanged. Mind the version.
3. Without artifact tools: point out that the tick can be set in the cockpit under “Do now” → “Look up all actions”.

Tick nothing the user has not confirmed.

## Maintenance

Only for maintenance in the repo, not in the chat: the catalogue is generated from `tools/levers_src.py` (German) and `tools/levers_en.py` (English) in the plugin's main folder. Add new actions there, then run `python3 tools/levers_src.py`, `python3 tools/build_tracker.py` and `python3 tools/sync_skills.py` so tracker, data and the copies in the skill folders stay identical.
