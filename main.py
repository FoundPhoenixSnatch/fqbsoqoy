"""Print a cat and a random thought. Run with: python main.py"""

import random

THOUGHTS = [
    "One small commit is better than a hundred big plans.",
    "Make it work, make it readable, then make it fancy.",
    "A little curiosity can start a very interesting project.",
    "If the code works, perhaps leave it alone for now.",
    "Good ideas often arrive during a coffee break.",
]

CAT = r"""
 /\_/\
( o.o )
 > ^ <
"""


def main() -> None:
    print(CAT)
    print(random.choice(THOUGHTS))


if __name__ == "__main__":
    main()
