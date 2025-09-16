print("Welcome to your Mail Chatbot!")
name = input("What is your name? ")
age = input("How old are you? ")
print("How can I help you today?")
choice = input("1. Send new email\n2. Swap accounts\n3. Check mail\n4. Sign out\n")
if choice == "1":
    emailReciever = input("Who is recieving this email? ")
    print(f"Good evening {emailReciever}...")
elif choice == "2":
    print("choose new user profile")
elif choice == "3":
    print("Checking mail...")
    print("No new mail found")
elif choice == "4":
    print("Signing user out")
