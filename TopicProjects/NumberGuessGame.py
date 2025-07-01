import random

def guessGame():
    targetNumber = random.randint(1, 100)
    attempts = 0

    while True :
        userGuess = input("Guess a number between 1 and 100: ")
        attempts+=1
        try:
            userGuess = int(userGuess)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if userGuess==targetNumber :
            print(f"Congratulations! You guessed the number correctly in {attempts} attempts")
            break
        elif userGuess>targetNumber :
            print("Too high! Try again.")
        else :
            print("Too low! Try again.")

guessGame()

