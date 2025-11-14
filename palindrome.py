word = input("give me a word ")
reverse = word[::-1]
print(reverse)

if word == " ":
    print("You havent given me a character")
if word == "":
    print("You havent given me a character")
elif reverse == word:
    print("That is a palindrome")
elif reverse != word:
    print("That is not a palindrome")
