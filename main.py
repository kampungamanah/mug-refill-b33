#!/usr/bin/env python3
"""Empty mug at 3 PM: pick the best refill text by scoring candidates.

Benchmark: winner <=75 chars (brief <159), >=3 concrete specifics
(exact time, coffee type/size, desk object, refill count/duration),
reads like a text message, punchline/contrast in the final clause.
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
]

SPECIFIC_PATTERNS = {
    "exact time": r"\b\d{1,2}:\d{2}\s*pm\b|\b3pm\b",
    "coffee type": r"\b(oat latte|latte|espresso|cappuccino|americano|flat white|coffee)\b",
    "desk object": r"\b(spreadsheet|inbox|keyboard|mouse|sticky notes|stapler|calendar|chair|desk plant|deadline|meeting)\b",
    "refill count/duration": r"\b\d+\s*(h|hrs|refills?)\b|\b(second|third|twice|1 refill)\b|\bsince (9|lunch)\b",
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
]


def specifics(text):
    low = text.lower()
    return [name for name, pat in SPECIFIC_PATTERNS.items() if re.search(pat, low)]


def has_contrast(text):
    low = text.lower()
    return any(re.search(pat, low) for pat in CONTRAST_PATTERNS)


def score(text):
    specs = specifics(text)
    contrast = has_contrast(text)
    voice = bool(re.search(r"\b(i|i'm|me|my)\b", text.lower()))
    economy = max(0, 75 - len(text)) * 0.2
    penalty = max(0, len(text) - 75) * 2.0
    if len(text) < 30:
        penalty += (30 - len(text)) * 0.5
    total = len(specs) * 10 + (8 if contrast else 0) + (5 if voice else 0) + economy - penalty
    return {
        "text": text,
        "chars": len(text),
        "specifics": specs,
        "contrast": contrast,
        "voice": voice,
        "score": round(total, 2),
    }


def main():
    assert len(CANDIDATES) >= 12, "need at least 12 candidates"
    ranked = sorted((score(c) for c in CANDIDATES), key=lambda r: r["score"], reverse=True)

    print(f"{'rank':<5}{'score':<8}{'chars':<7}{'specs':<7}candidate")
    for i, r in enumerate(ranked, 1):
        print(f"{i:<5}{r['score']:<8}{r['chars']:<7}{len(r['specifics']):<7}{r['text']}")

    winner = ranked[0]
    # Benchmark gates
    assert winner["chars"] <= 75, f"winner too long: {winner['chars']}"
    assert winner["chars"] < 159, "brief limit"
    assert len(winner["specifics"]) >= 3, f"too few specifics: {winner['specifics']}"
    assert winner["contrast"], "winner needs a contrast/punchline clause"
    assert winner["voice"], "winner needs first-person mug voice"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner["text"] + "\n")

    print()
    print(f"WINNER: {winner['text']}")
    print(f"chars: {winner['chars']}")
    print(f"specifics ({len(winner['specifics'])}): {', '.join(winner['specifics'])}")
    print(f"contrast: {winner['contrast']}  voice: {winner['voice']}  score: {winner['score']}")
    print(f"candidates scored: {len(ranked)}")


if __name__ == "__main__":
    main()
