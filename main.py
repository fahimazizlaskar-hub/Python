import random

print("=" * 45)
print("🎲 Welcome to the Dice Roller")
print("=" * 45)

while True:

    input("\nPress Enter to roll the dice...")

    dice = random.randint(1, 6)

    print("\n🎲 You rolled:", dice)

    if dice == 1:
        print("""
+-------+
|       |
|   ●   |
|       |
+-------+
""")

    elif dice == 2:
        print("""
+-------+
| ●     |
|       |
|     ● |
+-------+
""")

    elif dice == 3:
        print("""
+-------+
| ●     |
|   ●   |
|     ● |
+-------+
""")

    elif dice == 4:
        print("""
+-------+
| ●   ● |
|       |
| ●   ● |
+-------+
""")

    elif dice == 5:
        print("""
+-------+
| ●   ● |
|   ●   |
| ●   ● |
+-------+
""")

    elif dice == 6:
        print("""
+-------+
| ●   ● |
| ●   ● |
| ●   ● |
+-------+
""")

    again = input("\nRoll Again? (yes/no): ").lower()

    if again != "yes":
        print("\n👋 Thanks for playing!")
        break