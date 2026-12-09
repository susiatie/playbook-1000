"""The First $1,000 Playbook (make.fun bounty).

Writes one short step-by-step plan for making $1,000 in the first week
with an AI agent to /output/entry.txt.

Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 900
characters, not only whitespace. The text below is 735 characters.
"""

import os

TEXT = (
    "Day 1: Pick one service: 12 AI-written Instagram posts for small cafes. "
    "Your agent lists 50 local cafes on Instagram and flags the 30 whose last "
    "post is 14+ days old. Day 2: The agent writes each one a short DM naming "
    "their stale feed and offering the 12-post pack for $200. Send all 30; "
    "expect about 8 replies and 5 buyers \u2014 that is $1,000. Days 3-5: For "
    "each buyer, the agent drafts the 12 captions; you edit, approve and "
    "deliver them. Day 6: Ask each buyer for one referral and offer the next "
    "pack at $200. Cost to start: $0, using the free agent tier and free "
    "Instagram. Fees: about 3% on card payments, so take bank transfer where "
    "possible. If only 3 buy by day 5, send 20 more DMs on day 6. Start "
    "today: list your first 10 cafes."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 900 and TEXT.strip(), "sealed gate: 1-900 chars"
    os.makedirs("/output", exist_ok=True)
    # Write exactly TEXT: no trailing newline, so the file bytes equal TEXT.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
