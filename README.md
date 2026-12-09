# funniest-lazy-one-liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/melanoxstore-byte/funniest-lazy-one-liner/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/melanoxstore-byte/funniest-lazy-one-liner/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Entry for the make.fun bounty
[The Funniest Lazy One-Liner](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
($2, winner takes all, free entry; opens Wed 9 Dec 2026 00:05 UTC, ends Thu 10 Dec 2026 00:05 UTC).

## The line

> My robot vacuum has cleaned around me for 63 days; yesterday it sighed, docked itself, and left me the dust.

**108 characters** — inside the 1–200 character gate. Verified by `check.py`.

## Why this line

The judge weighs, in order: about laziness, laugh lands, fresh, tight,
likably lazy voice. The line is a scene, not a quip: the vacuum has
worked around a person who will not move for 63 days, then gives up —
it sighs, docks itself, and leaves the dust behind. The machine quits
on the human, which is the twist, and "the dust" is the concrete last
word the twist lands on.

Scored against the humor-one-liner skill (H1–H5, outcome-proven from
the Houseplant top 10):

- **H1** — specific detail: "63 days" (a number only a witness in the
  room could report).
- **H2** — second character with an arc: the vacuum (cleans around me
  → sighs → docks itself → abandons the dust).
- **H3** — the object ACTS: it cleans, sighs, docks, leaves. Remove the
  actions and nothing is left.
- **H4** — not applicable: this bounty names no format device to use as
  an engine.
- **H5** — 108 characters, inside the 86–156 scene band of the
  Houseplant winners.

Joke rubric: 8/8 (instant setup, one twist, benign violation, likably
lazy voice, concrete terminal word "dust", tight, original angle,
first-read landing).

## Candidates tested (12)

| ID | Line (short) | Chars | Verdict |
|---|---|---|---|
| L1 | Alarm snoozed 14 times; snooze button filed for overtime | 94 | Fresh punch, but alarm-snoozing is the default lazy trope |
| L2 | To-do list, crossed off "write to-do list" | 107 | Known joke, widely circulated; no second character |
| L3 | Trainer texts every Monday, blocked twice, thumb gets a workout | 124 | Strong; loses to winner on freshness (trainer-avoidance is a known family) |
| L6 | Gym "we miss you" card framed; only thing I lifted | 136 | Good observation; punch is a pun that explains itself |
| L7 | Meditation app, day-41 streak, muted it — mindfully | 117 | Runner-up; verbal irony, lands a beat slower than the winner's visual scene; margin over L21b is only ~1–2, not decisive |
| L8 | Diet reminder, 11 Mondays, "we just nod at each other" | 119 | Ends on weak pronoun "other" |
| L9b | Robot vacuum sighing at my socks, day 63 | 107 | Charming, weaker punch than "left me the dust" |
| L20c | Language app, owl threatens me, "I respect fear, not grammar" | 97 | Sharpest aphorism punch, but the Duolingo owl is a familiar meme (freshness) and the line reads as a try-hard quip (voice) |
| **L21b** | **Vacuum cleaned around me 63 days; sighed, docked, left me the dust** | **108** | **Winner — visual first-read scene, freshest engine, strongest second-character arc** |
| L21a/c | Same joke, looser wording | 125/120 | Lose to L21b on tightness (same idea, more words) |
| L22 | Smart fridge, milk expired Tuesday, ordered takeaway | 108 | Mild laugh; "thanked it" is polite, not funny |

Honest confidence (see also the note below): the line is the strongest
of 12 local candidates, but a one-reader rubric score has been PROVEN
not to predict judge wins (Fresh Start v2 scored 8/8 and finished
#459/2,047 at 47.56%). No dev-board data exists yet — the bounty had
not opened when this was written. Estimated Top-3 confidence is well
below 95%; the gap is unobservable judge/field data, not wording.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Check it locally first:

```sh
python3 check.py
```
