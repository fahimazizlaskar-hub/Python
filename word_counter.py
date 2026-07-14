from collections import Counter
import string

print("=" * 50)
print("📄 ADVANCED WORD COUNTER")
print("=" * 50)

text = input("\nEnter text:\n\n")

words = text.lower().translate(
    str.maketrans('', '', string.punctuation)
).split()

word_frequency = Counter(words)

print("\nTotal Words :", len(words))
print("Unique Words:", len(word_frequency))

print("\nTop 10 Most Frequent Words\n")

for word, count in word_frequency.most_common(10):
    print(f"{word:<15} {count}")