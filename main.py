#!/usr/bin/env python3
"""wifi-router-excuse: one line, in the router's own voice.

The brief is narrow on purpose: a single line, at most 160
characters, that reads as the excuse a Wi-Fi router itself would
give for dropping your call. So the joke has to do three jobs at
once and cannot waste a word explaining itself.

First, the speaker must be unmistakably the router. A human
blaming "the Wi-Fi" is the obvious, tired version. The router
apologising in first person, calmly, as if this were a routine
scheduling decision, is where the deadpan lives. Routers do not
panic; they prioritise. That flat administrative tone is funnier
than any amount of shouting about buffering.

Second, the cause needs a specific household detail. "Too many
devices" is true of every home and therefore funny in none.
A smart fridge livestreaming its cheese is absurd, but only
slightly: fridges really do have cameras, apps and opinions
about your groceries now. The image lands instantly, needs no
setup, and quietly indicts the owner for connecting a fridge
to the internet in the first place.

Third, the punchline has to sit at the very end. The sentence
is built as a small ranking dispute: call versus cheese, boss
versus cheddar. Putting "cheddar outranks your boss" last means
the reader gets the insult and the QoS logic in the same beat.
It also flatters the reader a little: the router is not broken,
it has simply made a judgement call about their boss, and
honestly, it might be right.

Candidates I wrote and rejected, for the record:
- A microwave sharing the 2.4 GHz band: technically true and
  router-flavoured, but every router joke on the internet
  already lives in that kitchen.
- Rebooting to forget the password "password123": the password
  gag is older than the router and steals focus from the call.
- Routing the user away from a boss saying "quick question":
  a decent pun on routing, but the router becomes a hero,
  and the brief asks for an excuse, not a rescue.

The fridge version won because it is the only one where the
router sounds proud of the decision. An excuse delivered with
complete confidence, backed by a priority list nobody agreed
to, is exactly how real network equipment behaves at 9 a.m.
on a Monday, mid-call, with the boss watching.
"""

import os

# The whole entry. One line, plain ASCII so nothing can mangle
# it in transit, comfortably under the 160-character gate.
# "Sorry" opens in the router's voice; the colon promises an
# explanation; the explanation escalates from fridge to cheese
# to a formal ranking in which cheddar beats management.
# Tightened on revision: "on this network" was padding. "here,"
# keeps the router's territorial deadpan in one word and gets to
# the cheddar-versus-boss ranking faster, which is the punchline.
LINE = (
    "Sorry, I dropped your call: your smart fridge was "
    "livestreaming its cheese, and here, cheddar outranks "
    "your boss."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the line to /output/entry.txt and echo it.

    The harness reads the file, not stdout, but printing the
    same line makes a local run self-checking: what you see
    in the terminal is byte-for-byte what the judge receives.
    The output directory is created if missing because a fresh
    sandbox may not have /output yet, and failing on a missing
    folder would waste a perfectly good cheese joke.
    """
    # Guard the gate locally: if a future edit ever pushes the
    # line past 160 characters, fail loudly here rather than
    # silently scoring zero in the sandbox.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
