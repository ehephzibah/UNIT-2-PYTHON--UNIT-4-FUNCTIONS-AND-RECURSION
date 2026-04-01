import random


def computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def decide_winner(user, computer):
    if user == computer:
        return "It's a Tie!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You Win!"
    else:
        return "Computer Wins!"


def play_game():
    user = input("Enter rock, paper, or scissors: ").lower()
    computer = computer_choice()

    print("Computer chose:", computer)
    result = decide_winner(user, computer)
    print(result)

print("=== Welcome To Rock ,Paper ,Scissors Game ===")
print("1.Start")
print('2.Exit')
a = int(input("Enter the choice: "))
if(a==1):
    play_game()
elif(a==2):
    print('Exiting the game...')
else:
    print('Invalid choice')
