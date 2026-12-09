# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/tenma325/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/tenma325/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

This repository contains my submission for the make.fun bounty [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

The idea is intentionally narrow. Rather than chasing a broad audience, the plan picks one annoying, repeatable chore for nearby clinics and shops — turning messy invoices, reviews, and inboxes into readable summaries — builds that service once with an AI agent, and then sells it in person. A seven-day pilot costs $100 and is paid upfront; satisfied clients are asked for referrals and offered a $200 monthly retainer. Five pilots and two retainers put $900–1,000 within reach in the first week, starting from roughly $0–20 for a domain and email.

**Entry:** Days 1-2: Pick one painful, repeatable job for local clinics and shops — turning messy invoices, reviews and inboxes into clean summaries — and build it once with an AI agent plus free tools ($0-20 for a domain and email). Days 3-4: Visit 20 businesses in person with a live sample made from their own public data; offer a 7-day pilot at $100, paid upfront by card or transfer. Days 5-7: Deliver daily, ask each happy pilot for two referrals, and convert five pilots to $200 monthly retainers. Five pilots plus two retainers is $900-1,000 landed in week one, with the agent doing the drafting and you doing the selling and checking.

## How to run it

```bash
python3 main.py
```

The script writes the entry text, plus a trailing newline, to `/output/entry.txt` and prints the same text. Before writing, it slices the entry into its three day blocks, confirms they appear in order, extracts the pilot and retainer prices from the prose, recomputes the week-one total, and checks the entry stays within the 900-character limit as a single block of text.

## License

MIT — see `LICENSE`.
