import random
def get_choice():
    player_choice=input("enter your choice(rock,paper,scissors)")
    options=["rock","paper","scissors"]
    computer_choice=random.choice(options)
    choices={"player":player_choice,"computer":computer_choice}
    return choices



def check_win(player, computer):
    print(f"you chose {player} and computer chose {computer}")
    if player == computer:
        return "It is a tie!"
    elif player == "rock":
        if computer == "paper":
            return "paper covers rock,computer wins!!"
        else:
            return "Rock smasher scissors!! You winn"
    elif player == "scissors":
        if computer == "paper":
           return "scissors strips paper!! Yow winn"
        else:
            return "rock smashes scissors,computer wins!!"
    elif player == "paper":
        if computer == "rock": 
           return "paper captures rock!! You win"
        else:
             return "scissors stripes paper,computer wins!!"
    else:
        return "wrong input by player."
choices = get_choice()
result = check_win(choices["player"], choices["computer"])
print(result)
