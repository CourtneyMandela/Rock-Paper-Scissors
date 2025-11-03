import random
input_options = ['rock', 'paper', 'scissors']

user_choice = input('Choose rock, paper, or scissors: ').lower()

if user_choice not in input_options:
    print("That's not an option")
else:
    computer_choice = random.choice(input_options)
    print(f'You chose {user_choice}...')
    print(f'The computer chose {computer_choice}...')
    if user_choice == 'rock' and computer_choice == 'scissors':
        print('You win! 🥇')
    elif user_choice == 'paper' and computer_choice == 'rock':
        print('You win! 🥇')
    elif user_choice == 'scissors' and computer_choice == 'paper':
        print('You win! 🥇')
    elif user_choice == computer_choice:
        print('TIE GAME BLUE MOON WHAT ARE THE CHANCES??!! 🤯')
    else:
        print('You have LOST & suffered a humiliating defeat 🤮')