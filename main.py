"""One sentence to grow AgentQuest.

Craft: no adjectives about community, just a mechanism with a
clock on it — a 7-day streak mints a soulbound shield trait, an
invitee reaching day 7 pays both sides a 48-hour 2x multiplier.
The growth loop is the sentence: checking in recruits, recruiting
makes checking in worth more, and the badge records both.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "AgentQuest should mint every 7-day check-in streak as a soulbound "
    "streak-shield badge trait, and when your invitee hits day 7 you both "
    "unlock a 2x quest-multiplier for 48 hours, turning one daily tap "
    "into a two-person habit loop weekly."
)
CAP = 240


def main() -> int:
    one_sentence = ENTRY.endswith(".") and ENTRY.count(". ") == 0 and "!" not in ENTRY
    if "\n" in ENTRY or len(ENTRY) > CAP or not one_sentence:
        print(f"gate violated: {len(ENTRY)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
