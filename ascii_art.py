"""A tiny collection of terminal-friendly ASCII art."""

ART = {
    "rocket": "       ^\n      / \\\n     /___\\\n    |=   =|\n    |     |\n   /|##!##|\\\n  / |##!##| \\\n |  ^     ^  |",
    "coffee": "   ( (\n    ) )\n  ........\n  |      |]\n  \\      /\n   `----'",
    "robot": "     [_____]\n     | o o |\n     |  ^  |\n     |_____|\n   __|_____|__",
}


if __name__ == "__main__":
    for name, drawing in ART.items():
        print(f"\n{name.title()}:\n{drawing}")
