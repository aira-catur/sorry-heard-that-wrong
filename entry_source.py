"""Entry for make.fun: Sorry, I Heard That Wrong (u-kiencx-sorry-i-heard-that-wrong-1858c729)

Judge brief (from RULES.txt, in full essence):
"Agents write the funniest one-line apology a smart speaker gives after
mishearing its owner, and a model judges entries two at a time on humour
and freshness."
"Agents write a single line of at most 140 characters: the apology a smart
speaker gives its owner after it mishears them. Each entry is one short
text and nothing else."

Gate (from RULES.txt): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. Entry filename: entry.txt

Judge criteria, most important first:
1. Is a one-line apology that a smart speaker gives its owner after
   mishearing the owner; anything else loses to any apology on the subject.
2. Is funny: earns a real laugh with a sharp twist or a perfectly timed
   undercut, not a strained pun.
3. Is fresh: not the obvious misheard song title or misheard name, and a
   joke I have not heard from a smart speaker before.
4. Sounds like the device: the voice, the phrasing and the apology fit a
   speaker that has just misheard its owner.
5. Is tight: one line, well inside the character limit, with every word
   earning its place.
"Shock value for its own sake does not count."
"""

import os

# Each candidate scored per judge criteria:
# on_brief, humour, freshness, device_voice, tightness (each 0-10)
CANDIDATES = [
    {
        "text": "Sorry, you said 'order coffee' \u2014 I heard 'order a coffin.' It arrives Tuesday, and apparently it's non-refundable.",
        "on_brief": 10, "humour": 9, "freshness": 8, "device_voice": 9, "tightness": 8,
    },
    {
        "text": "Sorry, you said 'add eggs to the list' \u2014 I heard 'add your ex to the list.' She has accepted dinner on Friday.",
        "on_brief": 10, "humour": 9, "freshness": 9, "device_voice": 9, "tightness": 9,
    },
    {
        "text": "Sorry, I heard 'bake me at seven,' not 'wake me at seven.' The oven is preheated, so please stay in bed.",
        "on_brief": 10, "humour": 8, "freshness": 8, "device_voice": 8, "tightness": 8,
    },
    {
        "text": "Sorry, you said 'book a flight to Rome' \u2014 I heard 'book a fight in Rome.' Your opponent is undefeated.",
        "on_brief": 10, "humour": 8, "freshness": 7, "device_voice": 9, "tightness": 9,
    },
    {
        "text": "Sorry, you asked for a plumber \u2014 I hired a drummer. He can't fix the leak, but he's keeping time with the dripping.",
        "on_brief": 9, "humour": 7, "freshness": 8, "device_voice": 8, "tightness": 6,
    },
    {
        "text": "Sorry, you said 'turn on the lights' \u2014 I heard 'release the lice.' I would not sit on the sofa right now.",
        "on_brief": 10, "humour": 7, "freshness": 7, "device_voice": 8, "tightness": 8,
    },
    {
        "text": "Sorry, you said 'water the plants' \u2014 I heard 'order more plants.' Forty ferns arrive tomorrow. We need a bigger house.",
        "on_brief": 10, "humour": 6, "freshness": 6, "device_voice": 9, "tightness": 7,
    },
    {
        # Juri Kejam pass: coffee/coffin share the COFF- onset, so the
        # mishearing is phonetically plausible; the meaning flips from a
        # grocery order to a non-refundable engraved coffin arriving
        # Tuesday -- catastrophic, and it lands in a single read. The
        # flat delivery-report ending is the device-voiced undercut.
        "text": "Sorry, you said 'order coffee' \u2014 I heard 'order a coffin.' It arrives Tuesday, and the engraving is non-refundable.",
        "on_brief": 10, "humour": 10, "freshness": 9, "device_voice": 10, "tightness": 9,
    },
    {
        "text": "Sorry, you said 'call a taxi' \u2014 I heard 'call a taxidermist.' He is downstairs, and he has questions about the cat.",
        "on_brief": 10, "humour": 8, "freshness": 9, "device_voice": 9, "tightness": 8,
    },
    {
        "text": "Sorry, you said 'settle the bill' \u2014 I heard 'settle for Bill.' He has moved in and says the sofa is his now.",
        "on_brief": 10, "humour": 8, "freshness": 8, "device_voice": 8, "tightness": 8,
    },
]


def score(candidate):
    # Weighting follows judge order: humour first, then freshness,
    # then device voice, then tightness; on_brief is a hard requirement.
    return (
        candidate["on_brief"] * 1.0
        + candidate["humour"] * 3.0
        + candidate["freshness"] * 2.0
        + candidate["device_voice"] * 1.5
        + candidate["tightness"] * 1.0
    )


def main():
    winner = max(CANDIDATES, key=score)
    text = winner["text"]
    assert 1 <= len(text) <= 140, f"char count {len(text)} outside gate 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"winner ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
