import random
lucky_number = random.randint(1,50)
# print(lucky_number)

while True:
    user_input = int (input('ENTER YOUR GUESS: '))

    if user_input== lucky_number: 
        print('RIGHT GUESS: ',user_input) 
        break
    elif user_input>lucky_number:
        print("GUESS IS TOO HIGH, TRY LOW VALUE ")
    elif user_input<lucky_number:
        print('GUESS IS TOO LOW, TRY HIGH VALUE ')

print('THANKS FOR PLAYING THIS GAME')