"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Writes a single line - the excuse the router gives at the exact moment
a download hits 99% and the connection drops - to /output/entry.txt.

Stdlib only, no network, deterministic: every run writes the same bytes.

Why this line works: the router is not failing, it is negotiating. The
last 1% is a hostage, and the ransom terms are a neglect ledger the
owner cannot argue with - a factory-default name, three years without
one dusting - escalating to the one term that actually hurts: admitting
to the wedding guests that the stream died by the owner's own foot, not
by the router. The betrayal lands in the final clause, where the
punchline belongs.
"""

import os

ENTRY = (
    "I'm holding the last 1% hostage until you rename me from NETGEAR-5G, "
    "dust me once in 3 years, and tell your wedding guests whose foot "
    "actually killed the stream."
)


def main() -> None:
    # Gate self-check: one line, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
