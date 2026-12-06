secret = 19
guess = int(input("Enter a guess: "))
attemps = 5
while guess != secret:
    if guess < secret:
        print("Higher")
        attemps = attemps-1
        print("You have", attemps,"left")
        