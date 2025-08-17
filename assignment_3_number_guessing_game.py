import random #imports always go on top of py file, can have multiple.

#Computer picks a secret number
# Computer picks a random number between 1-100 /
secret_number = random.randint(1, 100) #(min, max)

attempts = 0

print("I'm thinking of a number between 1 and 100!")
print("Can you guess it?")

game_continue = True

# - A way to keep asking for guesses
# User guesses, program gives hints (higher/lower) /
while game_continue:
    # print(secret_number) 

# Handle invalid inputs with try/except /
    try:
        choice = int(input("Please give me your guess: "))
        if choice <= 0 or choice > 100:
            print("Please select a number within the correct range(1-100)")
            attempts = attempts + 1 # Count the number of attempts /
        elif choice == secret_number: # Celebrate when the user wins! /
            print("Congratulations on guessing correctly! You win!")
            print(f"You won in {attempts} attempts")
            game_continue = False #this will end the game
        elif choice < secret_number:
            print("Try a greater number")
            attempts = attempts + 1
        else:
             print("Try a lower number")
             attempts = attempts + 1   
    except ValueError:
        print("Please enter a valid number")