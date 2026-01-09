# Rock Paper Scissors
import random

options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)

while player not in options:
    player = input("----Enter A Choice (Rock, Paper, Scissors)----")
print("------------")
print(f"Player: {player:10}")
print("------------")
print(f"Computer: {computer:10}")
print("------------")

if player == computer:
    print ("---DRAW---")
elif player == "rock" and computer == "scissors":
    print("---PLAYER WINS---")
elif player == "paper" and computer == "rock":
    print("---PLAYER WINS---")
elif player == "scissors" and computer == "paper":
    print("---PLAYER WINS---")
else:
    print("---COMPUTER WIN---")
