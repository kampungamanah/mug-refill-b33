[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd) [![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kampungamanah/mug-refill-b33/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd) [![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kampungamanah/mug-refill-b33/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

# Empty Mug, 3 PM — The Refill Text

One witty text message (under 159 characters) that an empty desk coffee mug
would send its owner at 3 PM begging for an afternoon refill.

## Winner

> 3:07pm: empty 2h, 0 refills. Spreadsheet's full. I'm not. Oat latte?

- **Characters:** 68 (benchmark target ≤75, brief <159)
- **Concrete specifics (4):** exact time (`3:07pm`), coffee type (`Oat latte`),
  desk object (`Spreadsheet`), refill count/duration (`empty 2h, 0 refills`)
- **Contrast/punchline:** "Spreadsheet's full. I'm not." — the work is full,
  the mug is not, ending on the refill ask.
- **Voice:** first-person mug, text-message register, no greeting or sign-off.

## How it was picked

`main.py` holds 14 original candidates and scores each in-program on:

- **Specifics** — categories present: exact time, coffee type, desk object,
  refill count/duration (10 points each)
- **Contrast** — a full/empty or equivalent punchline turn (8 points)
- **Voice** — first-person mug voice (5 points)
- **Economy** — shorter is better under 75 chars; over-length and
  too-short candidates are penalised

It prints all candidates ranked, asserts the winner is ≤75 chars with
≥3 specifics, a contrast clause, and mug voice, then writes the winner
to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

Stdlib only. Exits 0 and prints `WINNER: ...` with char count and specifics.
