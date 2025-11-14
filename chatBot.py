print("Welcome to your Banking Chatbot!")
print("Please create a new account")
name = input("What do you want your username to be? ")
password = input("What do you want your password to be? ")
SystemBalance = 1000
print("How can I help you today?")
choice = input("1. Check balance\n2. Withdraw from balance\n3. add to balance\n4. Sign out\n5. Find more details on account types\n")
if choice == "1":
    print("------------------------------------------------")
    print(f"You currently have {SystemBalance}")
    print("------------------------------------------------")
    choice = input("1. Check balance\n2. Withdraw from balance\n3. add to balance\n4. Sign out\n5. Find more details on account types\n")
elif choice == "2":
    withdraw = int(input("How much are you taking out?"))
    if withdraw < SystemBalance:
        SystemBalance -= withdraw
        print("------------------------------------------------")
        print(f"Your account balance is now {SystemBalance}")
        print("------------------------------------------------")
        choice
    else:
        print("------------------------------------------------")
        print("you do not have enough funds in your account.")
        print("------------------------------------------------")
        choice
elif choice == "3":
    add = int(input("How much are you inserting?"))
    SystemBalance += add
    print("------------------------------------------------")
    print(f"Your account balance is now {SystemBalance}")
    print("------------------------------------------------")
    choice
elif choice == "4":
    print("Signing user out")
    userPass = ""
    while userPass != password:
        userSign = input("What is your username ?")
        if userSign == name:
            userPass = input("What is your password? ")
            if userPass == password:
                choice
            else:
                print("That password is incorrect")
        else:
            print("That username doesn't belong to an account.")
elif choice =="5":
    print("------------------------------------------------")
    print("Retail banks: These are the most common type, focusing on individual consumers. " \
    "They offer services like checking and savings accounts, mortgages, credit cards, "
    "and personal loans. ")
    print("------------------------------------------------")
    print("Commercial banks: These banks cater to businesses and corporations, offering services like business loans, " \
    "cash management, and trade finance. ")
    print("------------------------------------------------")
    print("Investment banks: These institutions operate in capital markets, assisting large corporations "
    "and institutional investors with activities like issuing securities and mergers and acquisitions. ")
    print("------------------------------------------------")
    choice