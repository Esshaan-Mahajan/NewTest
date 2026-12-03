import random
def play_game():
    number = random.randint(1,20)
    attempts = 0

    print("Welcome to the Guessing Game!")
    
    

    while True:

        try:
            guess = int(input("I'm thinking of a number between 1 and 20. Press Enter to start guessing..."))
        except ValueError:
                print("Please enter a valid number.")
                continue
        attempts+=1
        if guess == number:
            print("Congratulations! You guessed the number correctly!")
            
            break
        elif guess < number:
            print("Too low! Try again.")
            
            continue
        else:
            print("Too high! Try again.")
            
            continue
    return attempts

if __name__ == "__main__":
    total_attempts = play_game()
    print(f"You guessed the number in {total_attempts} attempts.")