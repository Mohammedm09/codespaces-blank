from collections import Counter

word = input("Type in a word ")

word_length = Counter(word)

for w, a in word_length.items():
    if a > 1:
            print(f'{w} is repeating {a} times')

            