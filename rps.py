import random

print("File is running...")

def get_choices():
    player_choice = input("Enter a choice (Rock, Paper, Scissor): ").capitalize()
    options = ["Rock", "Paper", "Scissor"]
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choice}
    return choices


def check_win(player, computer):
    print(f"You chose {player}, computer chose {computer}")

    if player == computer:
        return "It's a Tie"

    elif player == "Rock":
        if computer == "Scissor":
            return "You Win"
        else:
            return "You Lose"

    elif player == "Paper":
        if computer == "Rock":
            return "You Win"
        else:
            return "You Lose"

    elif player == "Scissor":
        if computer == "Paper":
            return "You Win"
        else:
            return "You Lose"


choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)