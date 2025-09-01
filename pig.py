import random

def diceRoll():
    minimumValue = 1
    maximumValue = 6
    roll = random.randint(minimumValue, maximumValue)
    return roll
while True:
    numberofPlayers = input("Enter the number of players playing the game (2 to 4): ")
    if numberofPlayers.isdigit():
        numberofPlayers = int(numberofPlayers)
        if 2 <= numberofPlayers <= 4:
            break
        else:
            print("Must be between 2 - 4 number of players")
    else:
        print("Invalid Input. Give a valid input")
print(numberofPlayers)

# now we simulate each player's turn

maximumScore = 50
playerScores = [0 for _ in range(numberofPlayers)]

gameOver = False
while max(playerScores) < maximumScore and not gameOver:
    for playerIndex in range(numberofPlayers):
        print("\nPlayer", playerIndex + 1, "has started playing")
        print("Your total score is: ", playerScores[playerIndex], "\n")
        currentScore = 0
        while True:                
            rollingDie = input("Do you want to roll the die (y): ")
            if rollingDie.lower() != "y":
                gameOver = True
                break

            value = diceRoll()
            if value == 1:
                print("You got a 1. You lose! Next Player's turn")
                currentScore = 0
                break
            else:
                currentScore += value
                print("You rolled a: ", value)

            print("Your updated score is: ", currentScore)

        playerScores[playerIndex] += currentScore
        print("Your total score is: ", playerScores[playerIndex])
        if gameOver:
            break

maximumScore = max(playerScores)
winnerIndex = playerScores.index(maximumScore)
print("Player number", winnerIndex + 1, 
      " is the winner with final score of ", maximumScore)
