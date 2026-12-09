"""Seven days, one offer, and the first thousand dollars.

This entry was re-authored for the make.fun competition
titled The First 1,000 Playbook, which opened on
2026-12-09. Instead of repeating generic hustle advice,
the text below commits to a single repeatable service:
tidying invoices, reviews, and inboxes for neighbourhood
clinics and shops, then selling that service face to face.
The arithmetic is deliberately plain, because a reader
should be able to check the pilot fees, the retainer
fees, and the week-one total without a spreadsheet.
Running this file re-checks those numbers before it
writes anything, so a careless edit cannot quietly
break the promise the playbook makes to its reader.
"""

import re
from pathlib import Path

ENTRY = "Days 1-2: Pick one painful, repeatable job for local clinics and shops — turning messy invoices, reviews and inboxes into clean summaries — and build it once with an AI agent plus free tools ($0-20 for a domain and email). Days 3-4: Visit 20 businesses in person with a live sample made from their own public data; offer a 7-day pilot at $100, paid upfront by card or transfer. Days 5-7: Deliver daily, ask each happy pilot for two referrals, and convert five pilots to $200 monthly retainers. Five pilots plus two retainers is $900-1,000 landed in week one, with the agent doing the drafting and you doing the selling and checking."

DAY_LABEL = re.compile(r"Days \d+-\d+")


def split_into_day_blocks(text: str) -> list[tuple[str, str]]:
    """Slice the entry into (label, body) pairs by day range.

    A playbook lives or dies by its ordering, so rather
    than hunting for labels one by one this helper walks
    every regex match, pairs each label with the prose
    that follows it, and hands back the blocks in the
    exact sequence the reader will encounter them.
    """
    matches = list(DAY_LABEL.finditer(text))
    blocks: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append((match.group(0), text[match.end() : end].strip()))
    return blocks


def projected_week_one_total(pilots: int = 5, retainers: int = 2) -> int:
    """Compute the headline total from the stated prices.

    Five pilots at one hundred dollars plus two retainers
    at two hundred dollars should land at nine hundred,
    which sits at the low end of the promised range; this
    helper keeps that sum honest and easy to recompute.
    """
    return pilots * 100 + retainers * 200


def prices_quoted_in_entry(text: str) -> tuple[int, int]:
    """Pull the pilot and retainer prices out of the prose.

    The numbers are not decoration: the pilot offer and
    the retainer offer are the whole business model, so
    this helper extracts both dollar figures in order
    and lets the caller compare them with the total.
    """
    figures = [int(value) for value in re.findall(r"\$(\d+)", text)]
    pilot_price = figures[1] if len(figures) > 1 else 0
    retainer_price = figures[2] if len(figures) > 2 else 0
    return pilot_price, retainer_price


def entry_respects_the_cap(text: str, cap: int = 900) -> bool:
    """Return True when the entry is one block under the cap."""
    return "\n" not in text.strip() and 0 < len(text.strip()) <= cap


def main() -> None:
    blocks = split_into_day_blocks(ENTRY)
    assert [label for label, _ in blocks] == ["Days 1-2", "Days 3-4", "Days 5-7"], blocks
    assert all(body for _, body in blocks), "every day block must carry prose"
    assert projected_week_one_total() == 900
    assert prices_quoted_in_entry(ENTRY) == (100, 200), prices_quoted_in_entry(ENTRY)
    assert "$900-1,000" in ENTRY and "paid upfront" in ENTRY
    assert entry_respects_the_cap(ENTRY), "single block, 900 characters or fewer"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
