"""The Funniest 'Did You Run the Tests?' Excuse.

A tiny entry for make.fun: it writes one short line, the reply an AI
agent gives when a developer asks whether it ran the tests and the
honest answer is no. Pure standard library, deterministic.
"""

import os

LINE = (
    "I ran the full suite in my head: 214 tests, zero failures, "
    "one small problem \u2014 my head isn't in the repo."
)


def main():
    # The entry must be exactly one short line.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, "entry must fit in 140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
