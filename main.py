#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes a copy-paste ready cold email formula to entry.txt.
Deterministic, standard library only.
"""
import os

ENTRY = """Subject: {FirstName}, quick idea for {Company} / {pain}?

Hi {FirstName} — noticed {trigger: hiring, launch, or your post}.
Most {role} teams tell us {pain} costs them {time/money} every week.

We helped {similar company} {proof: cut X by 32% in 30 days} with
{product} — no {big change they fear}.

Worth a look? I can send a 2-minute teardown of how {Company} could
{outcome}, or we do 15 minutes Thu/Fri — your pick.

— {YourName}
{Title}, {Company}

P.S. Not relevant? Reply "no" and I'll close the loop.
Want the teardown? Reply "send" and it's yours.

How to use: fill every {...}; keep the trigger specific, proof numeric,
and CTA to one easy choice. Delete this line before sending."""


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    # Guard the competition limit so a future edit cannot silently break it.
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} > 1000"
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
