import random

player_win=[]
ai_win=[]
tie_round=[]


options=('rock','paper','scissors')

print('Rock, Paper, Scissors'.upper())

print('A.Start')

start=input('place letter here.  ').lower()

play=start

while play==start:

    computer=random.choice(options)

    print('Enter Your Answer Below')
    chosen=input( ).lower()
    if chosen not in options:
        print('invalid option'.upper())

    if chosen == computer:
        print("Tie!")
        tie_round.append(1)

    elif chosen == "rock" and computer == "scissors":
        print("You chose "+chosen)
        print("AI chose "+computer)
        print("You won!")
        player_win.append(1)

    elif chosen == "paper" and computer == "rock":
        print("You chose " + chosen)
        print("AI chose " + computer)
        print("You won!")
        player_win.append(1)

    elif chosen == "scissors" and computer == "paper":
        print("You chose " + chosen)
        print("AI chose " + computer)
        print("You won!")
        player_win.append(1)

    else:
        print("You chose " + chosen)
        print("AI chose " + computer)
        print("You lost!")
        ai_win.append(1)

    print("Player wins:", len(player_win))
    print("AI wins:", len(ai_win))
    print("Ties:", len(tie_round))

    play = input("Play again? (A/B): ").lower()
