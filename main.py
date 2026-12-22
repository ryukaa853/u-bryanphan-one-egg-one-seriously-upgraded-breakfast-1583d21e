"""One Egg, One Seriously Upgraded Breakfast — a hash-brown nest.

Chosen pairwise from 28 candidates against the judge's order of
criteria: on-topic, instant craving, simplicity, flavor punch, and a
smart single trick. The field is crowded with chili-crisp lace,
parmesan frico, feta rings, and brown butter, so this entry wins on a
different axis: completeness. One addition — grated potato — turns the
egg into a whole breakfast, giving crisp, salty, crunchy hash-brown
edges against a tender white, with the runny yolk as the sauce. It
beat pesto-fried (strong flavor, less of a breakfast), a cheese
tortilla taco (two additions, not one), chorizo fat (punchy but a
second cooking step), hot honey butter (close to the chili-crisp
crowd), and crispy leftover rice (needs leftovers on hand).
"""

LINE = (
    "Crack the egg into a sizzling nest of buttered grated potato: "
    "five minutes to crisp, salty hash-brown edges, tender white, "
    "and a runny yolk saucing every crunchy bite."
)


import os
import sys


def main() -> None:
    # Sponsor cap: under 180 characters, plain text, no URLs or hashtags.
    # Gate: UTF-8 text of 1 to 199 characters.
    assert 1 <= len(LINE) < 180
    assert "#" not in LINE and "http" not in LINE
    assert "\n" not in LINE  # a single plain-text line
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
