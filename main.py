#!/usr/bin/env python3
"""Empty mug at 3 PM: pick the best refill text by scoring candidates.

Benchmark: winner <=75 chars (brief <159), >=4 concrete specifics
(exact time, coffee type/size, desk object, refill count/duration),
reads like a text message, punchline/contrast in the final clause,
and wins by a clear margin (>=1.5 points, no tie at the top).
Pass 2 refinement: precise specifics (a minute-exact timestamp, a
named drink) outscore vague ones (bare "3pm", generic "coffee"),
because checkable detail is what separates paid text winners.
"""
import os
import re

CANDIDATES = [
    "3:07pm: empty 2h, 0 refills. Spreadsheet's full. I'm not. Oat latte?",
    "hey it's me your mug, it's 3pm and i'm empty, please refill me with coffee soon",
    "3pm. Empty. Please help.",
    "It's 3:15pm and I have been empty since lunch, a cappuccino would save us both from this meeting",
    "3:04pm: 1 refill today. Keyboard got the last sip. Espresso. Now.",
    "Dear owner, at 3pm I remain empty while your calendar is full. Refill?",
    "3:09pm. Bone dry. Your mouse moved more than me today. Flat white?",
    "u up? - your mug, 3pm, empty, dreaming of a second latte",
    "3:01pm: third hour empty. Sticky notes got attention. I got dust. Americano?",
    "SOS 3pm: no coffee, no mercy for your 4pm deadline. Refill the mug.",
    "3:12pm. Empty mug, full inbox. One of us can be fixed with a latte.",
    "It's 3pm, I'm empty, the desk plant got watered twice. Twice. Coffee?",
    "3:06pm: 0 refills since 9. Even your chair got a break. Cappuccino?",
    "Refill me at 3pm or I tell the stapler what you said about Mondays.",
    # Pass-1 additions: fresh angles (charged headphones, water bottle
    # envy, Slack noise, printer drama, glowing lamp) scored on the
    # same rubric as the originals, plus the speakability check below.
    # Pass-2 tightening of the pass-1 winner: "dry 2h" + "charged at
    # lunch" packs two time anchors into 61 chars instead of 66.
    "3:11pm: dry 2h. Headphones charged at lunch. I didn't. Mocha?",
    "3:02pm. 0 refills. Your water bottle's on its 3rd refill. Cortado? -mug",
    "3:14pm: empty 90 min. Slack's pinging, I'm just sitting here. Flat white?",
    "3:08pm. Last sip 12:40. Printer jammed twice, I dried once. Espresso?",
    "3:05pm: 2 refills for you, 0 for me. Desk lamp's glowing. I'm fading. Latte?",
]

SPECIFIC_PATTERNS = {
    "exact time": r"\b\d{1,2}:\d{2}\s*pm\b|\b3pm\b",
    "coffee type": r"\b(oat latte|latte|espresso|cappuccino|americano|flat white|coffee|mocha|cortado)\b",
    "desk object": r"\b(spreadsheet|inbox|keyboard|mouse|sticky notes|stapler|calendar|chair|desk plant|deadline|meeting|headphones|water bottle|slack|printer|desk lamp)\b",
    "refill count/duration": r"\b\d+\s*(h|hrs|min|refills?)\b|\b(second|third|twice|once|1 refill|3rd refill)\b|\bsince (9|lunch|1)\b|\blast sip\b",
}

CONTRAST_PATTERNS = [
    r"full\.\s*i'?m not",
    r"empty.*full|full.*empty",
    r"\bwhile\b",
    r"\beven\b",
    r"got attention.*got dust",
    r"got watered twice",
    r"\bor i tell\b",
    r"no coffee, no mercy",
    r"charged( at lunch)?\. i didn'?t",
    r"on its 3rd refill",
    r"pinging, i'?m just sitting",
    r"jammed twice, i dried once",
    r"glowing\. i'?m fading",
    r"2 refills for you, 0 for me",
]


def specifics(text):
    low = text.lower()
    return [name for name, pat in SPECIFIC_PATTERNS.items() if re.search(pat, low)]


def has_contrast(text):
    low = text.lower()
    return any(re.search(pat, low) for pat in CONTRAST_PATTERNS)


def speakability(text):
    """Text-message / read-aloud check: could a person actually text
    this in one breath, and does it sound like a text, not a memo?

    Returns (points, checks). One point per passed check, 8 max:
    single line, no link/hashtag, no formal greeting or sign-off,
    ends on an ask or full stop, 6-18 words, short average word
    length, no over-long word, no shouting in caps, and enough
    punctuation pauses to breathe between clauses.
    """
    words = re.findall(r"[A-Za-z']+", text)
    low = text.lower()
    pauses = len(re.findall(r"[.?!:]", text))
    checks = {
        "single line, no link/hashtag": (
            "\n" not in text and "http" not in low and "#" not in text
        ),
        "no formal greeting/sign-off": not re.search(
            r"\b(dear|sincerely|regards|to whom)\b", low
        ),
        "ends on ask/full stop": text.rstrip().endswith(("?", ".")),
        "6-18 words": 6 <= len(words) <= 18,
        "avg word <=6 chars": bool(words)
        and sum(len(w) for w in words) / len(words) <= 6,
        "no word over 12 chars": all(len(w) <= 12 for w in words),
        "no caps shouting": not re.search(r"\b[A-Z]{4,}\b", text),
        "2-6 breath pauses": 2 <= pauses <= 6,
    }
    return sum(checks.values()), checks


def precision_bonus(text):
    """Pass-2 weights: reward checkable precision over vagueness.

    A minute-exact timestamp ("3:11pm") beats a bare hour ("3pm"),
    and a named drink ("mocha") beats generic "coffee" — the same
    dated/specific detail that separates paid text winners.
    """
    low = text.lower()
    bonus = 0.0
    detail = []
    if re.search(r"\b\d{1,2}:\d{2}\s*pm\b", low):
        bonus += 2.5
        detail.append("minute-exact time +2.5")
    if re.search(
        r"\b(oat latte|latte|espresso|cappuccino|americano|flat white|mocha|cortado)\b",
        low,
    ):
        bonus += 2.0
        detail.append("named drink +2.0")
    return bonus, detail


def score(text):
    specs = specifics(text)
    contrast = has_contrast(text)
    voice = bool(re.search(r"\b(i|i'm|me|my)\b", text.lower()))
    speak_points, speak_checks = speakability(text)
    precision, precision_detail = precision_bonus(text)
    # Pass 2: economy 0.2 -> 0.3/char; a text that lands in fewer
    # characters reads punchier, so brevity is worth more.
    economy = max(0, 75 - len(text)) * 0.3
    penalty = max(0, len(text) - 75) * 2.0
    if len(text) < 30:
        penalty += (30 - len(text)) * 0.5
    total = (
        len(specs) * 10
        + (8 if contrast else 0)
        + (5 if voice else 0)
        + speak_points * 0.75
        + precision
        + economy
        - penalty
    )
    return {
        "text": text,
        "chars": len(text),
        "specifics": specs,
        "contrast": contrast,
        "voice": voice,
        "speakability": speak_points,
        "speak_checks": speak_checks,
        "precision": precision,
        "precision_detail": precision_detail,
        "score": round(total, 2),
    }


def tiebreak_key(r):
    """Deterministic ordering if raw scores ever tie: more specifics,
    then contrast, then speakability, then fewer chars, then text.
    Higher tuple wins, so char count is negated."""
    return (
        r["score"],
        len(r["specifics"]),
        r["contrast"],
        r["speakability"],
        -r["chars"],
        r["text"],
    )


def main():
    assert len(CANDIDATES) >= 18, "need at least 18 candidates"
    assert len(set(CANDIDATES)) == len(CANDIDATES), "duplicate candidates"
    ranked = sorted((score(c) for c in CANDIDATES), key=tiebreak_key, reverse=True)

    print(f"{'rank':<5}{'score':<8}{'chars':<7}{'specs':<7}{'speak':<7}candidate")
    for i, r in enumerate(ranked, 1):
        print(
            f"{i:<5}{r['score']:<8}{r['chars']:<7}{len(r['specifics']):<7}"
            f"{r['speakability']:<7}{r['text']}"
        )

    winner, runner_up = ranked[0], ranked[1]
    margin = round(winner["score"] - runner_up["score"], 2)
    # No-tie gate: the winner must win on raw score alone, not only on
    # the tie-break tuple, so the pick is unambiguous.
    assert winner["score"] > runner_up["score"], (
        f"tie at the top: {winner['score']} vs {runner_up['score']}"
    )
    assert tiebreak_key(winner) > tiebreak_key(runner_up), "tie-break not unique"
    # Benchmark gates
    assert winner["chars"] <= 75, f"winner too long: {winner['chars']}"
    assert winner["chars"] < 159, "brief limit"
    assert margin >= 1.5, f"winner margin too thin: {margin}"
    assert len(winner["specifics"]) >= 4, f"too few specifics: {winner['specifics']}"
    assert winner["contrast"], "winner needs a contrast/punchline clause"
    assert winner["voice"], "winner needs first-person mug voice"
    assert winner["speakability"] >= 7, (
        f"winner fails speakability/text-message check: {winner['speak_checks']}"
    )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner["text"] + "\n")

    print()
    print(f"WINNER: {winner['text']}")
    print(f"chars: {winner['chars']}")
    print(f"specifics ({len(winner['specifics'])}): {', '.join(winner['specifics'])}")
    print(f"contrast: {winner['contrast']}  voice: {winner['voice']}  score: {winner['score']}")
    print(f"speakability: {winner['speakability']}/8 {winner['speak_checks']}")
    print(f"precision: {winner['precision']} ({', '.join(winner['precision_detail'])})")
    print(f"runner-up: {runner_up['text']} (score {runner_up['score']})")
    print(f"margin over runner-up: {margin}")
    print(f"candidates scored: {len(ranked)}")


if __name__ == "__main__":
    main()
