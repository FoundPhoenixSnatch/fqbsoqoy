"""A small number-guessing game for the terminal."""

import random


def main() -> None:
    secret = random.randint(1, 20)
    print("I picked a number from 1 to 20. Can you guess it?")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < secret:
            print("A little higher.")
        elif guess > secret:
            print("A little lower.")
        else:
            print("Exactly right!")
            break


if __name__ == "__main__":
    main()
