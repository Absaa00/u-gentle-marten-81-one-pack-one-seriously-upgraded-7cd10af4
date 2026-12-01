#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe (one pack, 12 minutes)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.
Python standard library only. No network, no randomness, no clock: the
same bytes on every run. The gate requires 1-1000 UTF-8 characters, so the
recipe is written dense and checked here before writing.
"""

import os
import sys

ENTRY = """MISO-BUTTER 12-MINUTE BOWL: one pack chicken ramen, rich and glossy.
BROTH: 500ml water, 1 tbsp miso, 1 tsp soy, 1 tsp sesame oil, 1 tsp chilli crisp, 15g butter, 1 garlic clove.
PROTEIN: 120g thin pork belly, seared 90s a side.
VEG: 60g baby spinach, 40g spring onion.
EGG: 1 egg, boiled 6 min 30 sec, iced 2 min, halved.
TOPPING: 1 tsp sesame seeds, extra chilli crisp.
STEPS: 1) Boil egg 6:30, ice it. 2) Sear pork 90s a side, rest 2 min, slice thin. 3) Boil 500ml water, noodles 2:30, drain, keep 100ml. 4) Off heat, whisk miso, soy, oil, chilli crisp, garlic into the 100ml. 5) Toss noodles in, wilt spinach 30 sec, melt in butter. 6) Top with pork, egg, spring onion, sesame.
VARIATIONS: Dan-dan: swap butter for 1 tbsp peanut butter plus Sichuan pepper. Carbonara: no soup, toss hot noodles with 1 yolk and 20g parmesan.
TIPS: Undercook noodles 30 sec; they finish in the hot broth. Never boil miso; it turns grainy. Eat in 5 minutes, before noodles drink the broth."""

MAX_CHARS = 1000


def main() -> int:
    text = ENTRY.strip() + "\n"
    chars = len(text.rstrip("\n"))
    if not 1 <= chars <= MAX_CHARS:
        print(f"entry is {chars} chars, gate needs 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        print(f"cannot write entry: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
