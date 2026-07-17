# ==========================================
#           QUIZ GAME
#      Created by Fahim Aziz Laskar
# ==========================================

print("=" * 50)
print("        WELCOME TO QUIZ GAME")
print("=" * 50)

name = input("\nEnter your name: ")

print("\nHello", name + "!")
print("Answer the following questions.")
print("Type A, B, C or D.\n")

score = 0

# ---------------- Question 1 ----------------

print("Q1. Which language is used to develop this program?")
print("A. Java")
print("B. Python")
print("C. C++")
print("D. HTML")

answer = input("Your Answer: ").upper()

if answer == "B":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! Correct Answer is B\n")

# ---------------- Question 2 ----------------

print("Q2. Which keyword is used to take input from the user?")
print("A. print()")
print("B. input()")
print("C. output()")
print("D. scanf()")

answer = input("Your Answer: ").upper()

if answer == "B":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! Correct Answer is B\n")

# ---------------- Question 3 ----------------

print("Q3. What does CPU stand for?")
print("A. Central Process Unit")
print("B. Computer Processing Unit")
print("C. Central Processing Unit")
print("D. Central Program Unit")

answer = input("Your Answer: ").upper()

if answer == "C":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! Correct Answer is C\n")

# ---------------- Question 4 ----------------

print("Q4. Which symbol is used for comments in Python?")
print("A. //")
print("B. <!-- -->")
print("C. #")
print("D. **")

answer = input("Your Answer: ").upper()

if answer == "C":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! Correct Answer is C\n")

# ---------------- Question 5 ----------------

print("Q5. Which company created Python?")
print("A. Microsoft")
print("B. Apple")
print("C. Google")
print("D. Python was created by Guido van Rossum")

answer = input("Your Answer: ").upper()

if answer == "D":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! Correct Answer is D\n")

# ==========================================
# Final Result
# ==========================================

print("=" * 50)
print("              QUIZ COMPLETED")
print("=" * 50)

print("Player :", name)
print("Score  :", score, "/5")

percentage = (score / 5) * 100

print("Percentage :", percentage, "%")

if percentage == 100:
    print("🏆 Excellent! Perfect Score!")

elif percentage >= 80:
    print("🎉 Great Job!")

elif percentage >= 60:
    print("🙂 Good Work!")

elif percentage >= 40:
    print("😊 Keep Practicing!")

else:
    print("📚 Don't Give Up. Practice More!")

print("\nThank you for playing!")
