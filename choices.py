import random

def change_choices():
    player_choice = input("Enter rock, paper, or scissors: ").lower()
    while player_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        player_choice = input("Enter rock, paper, or scissors: ").lower()
    return player_choice

def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    print("Welcome to Rock, Paper, Scissors!",computer_choice)
    player_choice = change_choices()
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(player_choice, computer_choice)
    print(result)

if __name__ == "__main__":
    play_game()
