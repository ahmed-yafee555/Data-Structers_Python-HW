import random


def number_guessing_game():
    print("Let's play number guessing game")
    print("I am thinking a number between 1 to 100 and you need to guess it")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    
    while True:
        guess = int(input("Take a guess :"))
        attempts += 1            
        if guess < secret_number:
            print("It's low try again")
        elif guess > secret_number:
            print("It's high try again")
        else:
            print(f"Great! You guessed the correct number in {attempts} attempts")
            break
    
number_guessing_game()