
import random

print("🎲 Welcome to Dice Rolling Game!")

while True:
    choice = input("\nDo you want to roll the dice? (yes/no): ")

    if choice.lower() == "yes":
        dice = random.randint(1, 6)

        print("🎲 You rolled:", dice)

        if dice == 6:
            print("Congratulations! You got the highest number!")

    elif choice.lower() == "no":
        print("Thanks for playing! Goodbye.")
        break

    else:
        print("Invalid choice! Please enter yes or no.")
