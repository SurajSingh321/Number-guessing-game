import random

number = random.randint(1, 50)
trial = 6

while trial > 0:
    user_number = int(input("Guess the number: "))
    
    if number == user_number:
        print(f"You guessed the correct number! That is {number}")
        break
    elif user_number > number:
        print("Wrong, TOO HIGH")
    else:
        print("Wrong, TOO LOW")
    
    trial -= 1
    print(f"Remaining attempts: {trial}")

if trial == 0:
    print(f"Sorry, you have no more chances. The number was {number}")
