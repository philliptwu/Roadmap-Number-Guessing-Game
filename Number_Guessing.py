import random

def getDifficulty():
    # Get difficulty from user
    diffmap = {1:10, 2:5, 3:3}
    print("Select the difficulty:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    while True:
        try:
            difficulty = int(input("Enter difficulty number: "))
            if difficulty in diffmap:
                return diffmap[difficulty]
            else:
                print("Invalid input, please enter 1, 2, or 3")
        except ValueError:
            print("Please enter a valid number")

def getGuess():
    # Get the guess from the user
    while True:
        guess = input("Enter your guess: ")
        if guess.isdigit():
            return int(guess)
        print("Please enter a valid number")

def playGame(game_round):
    # start the game
    if game_round == 0:
        print("Hello we are going to be playing a number guessing game!")
    else:
        print(f"Current game round: {game_round}")
    answer = random.randint(1,100)
    didWin = False
    chances = getDifficulty()
    for remaining_chances in range(chances, 0, -1):
        print(f"Chances remaining: {remaining_chances}")
        guess = getGuess()
        if guess > answer:
            print("Guess too high, lower")
        elif guess < answer:
            print("Guess too low, go higher")
        else:
            print("Congratulations! You have guessed the right answer")
            didWin = True
            break
    
    if didWin:
        print(f"Correct, the answer was {answer}!")
    else:
        print(f"So close, the answer was {answer}.")

    while True:
        play_again = input("Do you want to play again? Enter [y/n]\n")
        if play_again == "y":
            playGame(game_round + 1)
        elif play_again == "n":
            return
        print("Please enter a valid input")

if __name__ == "__main__":
    playGame(0)

