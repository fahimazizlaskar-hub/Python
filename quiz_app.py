# ==============================
# Python Quiz Application
# By: Fahim
# ==============================

score = 0

questions = [

    {
        "question": "1. What does CPU stand for?",
        "options": ["A. Central Process Unit",
                    "B. Central Processing Unit",
                    "C. Computer Processing Unit",
                    "D. Central Processor Unit"],
        "answer": "B"
    },

    {
        "question": "2. Which language is used to develop Python?",
        "options": ["A. Java",
                    "B. C",
                    "C. PHP",
                    "D. HTML"],
        "answer": "B"
    },

    {
        "question": "3. Which symbol is used for comments in Python?",
        "options": ["A. //",
                    "B. <!-- -->",
                    "C. #",
                    "D. **"],
        "answer": "C"
    },

    {
        "question": "4. Which keyword is used to create a function?",
        "options": ["A. function",
                    "B. define",
                    "C. fun",
                    "D. def"],
        "answer": "D"
    },

    {
        "question": "5. Which data type stores text?",
        "options": ["A. int",
                    "B. str",
                    "C. float",
                    "D. bool"],
        "answer": "B"
    }

]

print("=" * 40)
print("      PYTHON QUIZ APPLICATION")
print("=" * 40)

for q in questions:

    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user = input("Enter your answer (A/B/C/D): ").upper()

    if user == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct Answer:", q["answer"])

print("\n" + "=" * 40)
print("Quiz Finished!")
print("=" * 40)

print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")

print("=" * 40)