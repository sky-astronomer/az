import random
print("Welcome to my rock, paper, scissors program")
choices=["rock","paper","scissors"]
while True:
    computer_choice=random.choice(choices)
    player_choice=input("Choose between rock, paper or scissors: ").lower()
    print(computer_choice)
    print(player_choice)
    if computer_choice==player_choice:
     print("This match is a tie")
    elif computer_choice=="rock" and player_choice=="scissors":
     print("The computer wins this round")
    elif computer_choice=="paper" and player_choice=="scissors":
        print("The player wins this round")
    elif computer_choice=="scissors" and player_choice=="rock":
        print("The player wins this round")
    elif computer_choice=="scissors" and player_choice=="paper":
        print("The computer wins this round")
    elif computer_choice=="paper" and player_choice=="rock":
        print("The computer wins this round")
    elif computer_choice=="rock" and player_choice=="paper":
        print("The player wins this round")
    else:
       print("You have not selected rock, paper or scissors, hence we are closing the game")
       break