# Design guide

**One statement, one action, the rest as rows.** Every change to the cockpit is checked against this page. Priorities, in this order: user experience, minimalism, function first.

## Do

1. **Open with the answer.** The first line of the overview is a sentence with the figure that counts, not a greeting or a logo.
2. **Show one next action.** It gets the only filled surface of the view (`.nextcard`).
3. **Use one line per item.** Date, what, value. Flights, steps, lounges and tools all follow this pattern.
4. **Open details on tap.** The row states what is inside. Aim for one level, two at most.
5. **Make frequent actions one tap.** Tick off a step without opening it. Offer Undo instead of asking first.
6. **Put figures in context.** Every balance shows its target, its date or its value.
7. **Use colour for meaning.** Blue can be tapped or is progress. Green is reached or gained. Amber is due soon. Red is expired or urgent.
8. **Separate with space and one line.**
9. **Design for 390 px first.** Tap targets are 44 px high (chips 40), inputs use 16 px text so iPhones do not zoom.
10. **Group what opens at the end of a page.** Use `.rows` with `.row`: icon, name of one to three words, one line of up to 30 characters. Live information beats a description. The rows of a group share a `name`, so only one is open.
11. **Check the special cases.** Target reached, nothing to do, empty cockpit, German, dark mode.

## Don't

1. No boxes inside boxes (`.rows` is the only frame), no shadows, no coloured edges on cards.
2. No figure twice in one view.
3. No row of equal buttons. One primary, the rest quiet.
4. No legend a reader has to decode. Label the bar itself.
5. No badge for things that can wait. The number in the tab bar only counts steps due within 14 days.
6. No settings in the header. Language, appearance and help are in the profile.
7. No hidden key figures. Minimal means fewer elements, not less information.
8. No text below 12 px, no capitals as labels, no second typeface.
9. No questions as names of rows, no counts in brackets. A count stands at the right.
10. No decorative motion or pictures.

## Tokens

All values are CSS variables at the top of `tracker/index.html`, each colour with a light and a dark value.

| What | Values |
|---|---|
| Type | Inter. 13 secondary, 15 text, 17 section, 22 title, 26 to 34 statement |
| Spacing | 4, 8, 12, 16, 24, 40 |
| Radius | 12 for controls, 16 for the action card, 20 for dialogs |
| Colour | ink, muted, line, fill, accent, good, warn, bad |
