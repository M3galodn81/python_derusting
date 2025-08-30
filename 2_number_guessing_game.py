import random
import math

# RNG
def generate_number(maximum):
    return random.randint(1, maximum)

# Difficulty
def set_difficulty():
    while True:
        print("Select a difficulty: ")    
        print("1) Easy      [1-10]")    
        print("2) Normal    [1-25]")    
        print("3) Hard      [1-50]")

        try:
            user_option = int(input("> "))
            if user_option > 3 or user_option < 1:
                raise ValueError
            break
        except:
            print("!!!   Please enter a valid number   !!!")
    
    match user_option:
        case 1:
            return 10 
        case 2:
            return 25
        case 3:
            return 50
    

def main():
    print("Welcome to Number Guessing Game")
    difficulty = set_difficulty()

    while True:
        print("Computer will generate a number.")
        number_to_be_guessed = generate_number(difficulty)
        while True:
            try:
                user_option = int(input("Guess the number: "))
                if user_option < 1  or user_option > difficulty:
                    raise ValueError
                break
            except:
                print(f"!!!   Please enter a valid number within 1 - {difficulty}   !!!")
                

        difference = user_option-number_to_be_guessed
        if difference == 0:
            print(f"The user guess the number {number_to_be_guessed}")
        else: 
            print(f"The number is {number_to_be_guessed}. You are off by {abs(difference)}")

        user_retry = input("Do you want to try again? [Y/N]: ")
        if user_retry.strip().lower() == "y":
            continue
        else:
            break
    
    print("Thank you for playing")



if __name__ == "__main__":
    main()