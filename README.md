[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd) [![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kampungamanah/mug-refill-b33/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd) [![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kampungamanah/mug-refill-b33/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

# Empty Mug, 3 PM — The Refill Text

One witty text message (under 159 characters) that an empty desk coffee mug
would send its owner at 3 PM begging for an afternoon refill.

## Winner

> 3:11pm: dry 2h. Headphones charged at lunch. I didn't. Mocha?

- **Characters:** 61 (benchmark target ≤75, brief <159)
- **Concrete specifics (4):** exact time (`3:11pm`), coffee type (`Mocha`),
  desk object (`Headphones`), refill count/duration (`dry 2h`)
- **Contrast/punchline:** "Headphones charged at lunch. I didn't." — even
  the headphones got refilled at lunch; the mug did not. Ends on the ask.
- **Voice:** first-person mug, text-message register, no greeting or sign-off.
- **Speakability:** 8/8 on the text-message check (single line, no formal
  greeting/sign-off, ends on an ask, 6–18 words, short words, no caps
  shouting, breath pauses between clauses).

## How it was picked

`main.py` holds 19 original candidates and scores each in-program on:

- **Specifics** — categories present: exact time, coffee type, desk object,
  refill count/duration (10 points each)
- **Contrast** — a charged/empty or equivalent punchline turn (8 points)
- **Voice** — first-person mug voice (5 points)
- **Speakability** — 8-point text-message/read-aloud check (0.75 each)
- **Precision** — minute-exact timestamp (+2.5) and named drink (+2.0)
  outscore a bare hour and generic "coffee"
- **Economy** — 0.3 points per char under 75; over-length and
  too-short candidates are penalised

Ranking uses a deterministic tie-break (score, specifics, contrast,
speakability, fewer chars), and the program asserts there is no tie
at the top: the winner (67.7) beats the runner-up (65.3, the printer
line) by a 2.4-point margin. It prints all candidates ranked,
asserts the winner is ≤75 chars with ≥4 specifics, a contrast
clause, mug voice, and speakability ≥7/8, then writes the winner
as a single line to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

Stdlib only. Exits 0 and prints `WINNER: ...` with char count and specifics.
