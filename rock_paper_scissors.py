import random

possible_outputs = ['rock','paper','scissor']

user = input("Please choose between Rock,Paper,Scissor: ").lower()

computer = random.choice(possible_outputs)

while user not in possible_outputs:

    user = input('Answer not in the given inputs, please choose between Rock,Paper,Scissor: ')
else:    
    if user == computer:
        print('Draw')
    elif user == 'rock' and computer == 'scissor':
        print('Player 1 won')
    elif user == 'scissor' and computer == 'paper':
        print('Player 1 won')
    elif user == 'paper' and computer == 'rock':
        print('Player 1 won')
    else:
        print('Computer won')