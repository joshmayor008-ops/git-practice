
print ("hello git")
import random

choices = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scissors!")

player = input("Choose rock, paper, or scissors: ").lower()
computer = random.choice(choices)

print(f"Computer chose: {computer}")

if player not in choices:
    print("That's not a valid choice. Try rock, paper, or scissors.")
elif player == computer:
    print("It's a tie!")
elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print("You win!")
else:
    print("Computer wins!")