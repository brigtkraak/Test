import random

def roll_dice(num_dice=1, num_sides=6):
    """
    Roll one or more dice.

    Args:
        num_dice: Number of dice to roll (default: 1)
        num_sides: Number of sides on each die (default: 6)

    Returns:
        List of roll results
    """
    rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
    return rolls

def main():
    print("=== Dice Roller ===\n")

    while True:
        try:
            num_dice = int(input("How many dice? (default: 1): ") or "1")
            num_sides = int(input("How many sides? (default: 6): ") or "6")

            if num_dice <= 0 or num_sides <= 0:
                print("Please enter positive numbers.\n")
                continue

            rolls = roll_dice(num_dice, num_sides)
            total = sum(rolls)

            print(f"\nRolled {num_dice}d{num_sides}:")
            print(f"Results: {rolls}")
            print(f"Total: {total}\n")

            again = input("Roll again? (y/n): ").lower()
            if again != 'y':
                print("Thanks for playing!")
                break

        except ValueError:
            print("Invalid input. Please enter numbers.\n")

if __name__ == "__main__":
    main()
