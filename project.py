import random

lastvalue = random.randint(1, 100)

while True:
    userchoice = input("Guess a number between 1 to 100 (or type quit): ")

    if userchoice == "quit" or userchoice == "q":
        print("You quit the game 😢")
        break

    if not userchoice.isdigit():
        print("Please enter a valid number!")
        continue

    userchoice = int(userchoice)

    if userchoice == lastvalue:
        print("Yeeee you are success!!!!! Correct Guess 🥳")
        break
    elif userchoice < lastvalue:
        print("Number is too small!!! TRY AGAIN 😬")
    else:
        print("Your number is too big!!! TRY AGAIN 😬")

print("_____ GAME OVER _____")
