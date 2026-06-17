import random

def get_hint(guess, secret, prev_guess=None):
    """Return higher/lower and hot/cold hints."""
    diff = abs(guess - secret)

    direction = "📈 Go HIGHER!" if guess < secret else "📉 Go LOWER!"

    if diff == 0:
        temperature = ""
    elif diff <= 5:
        temperature = "🔥 BURNING HOT!"
    elif diff <= 15:
        temperature = "♨️  Very warm..."
    elif diff <= 30:
        temperature = "🌤️  Getting warm..."
    elif diff <= 50:
        temperature = "❄️  Cold..."
    else:
        temperature = "🧊 FREEZING cold!"

    return direction, temperature


def play_game():
    print("\n" + "=" * 45)
    print("       🎯  NUMBER GUESSING GAME  🎯")
    print("=" * 45)

    while True:
        print("\nChoose a range:")
        print("  1. Easy   — 1 to 50")
        print("  2. Medium — 1 to 100")
        print("  3. Hard   — 1 to 200")
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1":
            low, high, max_attempts = 1, 50, 8
        elif choice == "2":
            low, high, max_attempts = 1, 100, 10
        elif choice == "3":
            low, high, max_attempts = 1, 200, 12
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")
            continue
        break

    secret = random.randint(low, high)
    attempts = 0
    prev_guess = None

    print(f"\n🎲 I've picked a number between {low} and {high}.")
    print(f"   You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"   Attempts remaining: {remaining}")

        try:
            guess = int(input(f"   Your guess ({low}–{high}): "))
        except ValueError:
            print("   ⚠️  Please enter a valid integer.\n")
            continue

        if guess < low or guess > high:
            print(f"   ⚠️  Out of range! Guess between {low} and {high}.\n")
            continue

        attempts += 1

        if guess == secret:
            print(f"\n🎉 CORRECT! You guessed it in {attempts} attempt(s)!")
            score = max(0, (max_attempts - attempts + 1) * 10)
            print(f"   ⭐ Your score: {score} points")
            break

        direction, temperature = get_hint(guess, secret, prev_guess)
        print(f"   {direction}  {temperature}\n")
        prev_guess = guess

    else:
        print(f"\n💀 Out of attempts! The number was {secret}.")
        print("   Better luck next time!")


def main():
    while True:
        play_game()
        again = input("\n🔄 Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n👋 Thanks for playing! Goodbye!\n")
            break


if __name__ == "__main__":
    main()