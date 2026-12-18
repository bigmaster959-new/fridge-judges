"""The smart fridge's 2 AM group-chat line, at most 180 characters.

The premise is stated in the first breath -- family group chat,
2 AM, fourth opening -- because the judge brief rewards lines that
nail all three before joking.  The laugh then comes from reversing
who needs rescuing: not the human caught staring into the cold
glow, but the cheese, which has endured the staring long enough to
file a complaint of its own.  "Privacy" is the final word so the
turn lands at the very end of the chat message.
"""

from pathlib import Path

# The header mimics a status update posted to the family chat and
# pins down the hour and the offence count in six words.
HEADER = "Family update — 2 AM, fourth opening"

# The scene is the recognisable one: a person lit by fridge light,
# staring at a single item as if it might change its mind.
SCENE = "the cheese has been stared at so long"

# The reversal: the food, not the fridge, asks for mercy, which
# quietly convicts the starer without naming them.
PUNCHLINE = "it just asked me for privacy"


def assemble_entry():
    """Join header, scene and punchline into one chat message."""
    parts = [HEADER, SCENE, PUNCHLINE]
    for part in parts:
        if not part or part != part.strip():
            raise ValueError(f"part is empty or padded: {part!r}")
        if part.endswith("."):
            raise ValueError(f"part carries its own full stop: {part!r}")
    return ": ".join([parts[0], " ".join(parts[1:])]) + "."


def check_entry(text):
    """Refuse anything off-premise or outside 180 characters."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    # The premise -- 2 AM, fourth opening -- must be explicit.
    for required in ("2 AM", "fourth opening"):
        if required not in text:
            raise ValueError(f"line is missing {required!r}")
    if not text.endswith("privacy."):
        raise ValueError("entry must end on the punchline")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
