"""
This code contains:
- functions with parameters and return values
- conditionals 
- oops 
- random library
- arithmetic operators
- lists to store guessed letters
"""
import random


def menu():
    # displays the menu and returns the option selected by the user
    print("\n===== BLUEMAN =====")
    print("1. Play")
    print("2. Exit")

    option = input("Choose an option: ")
    return option


def select_word():
    # selects a random word from the list and returns it
    words = ["python", "computer", "school"]
    word = random.choice(words)
    return word


def play(word, max_attempts):
    # receives the mystery word and the maximum of attempts, also checks the guesses, counts correct letters, and returns the score.
    guessed_letters = []
    attempts = 0
    correct_guesses = 0

    print("\nLet's play BLUEMAN!")
    print("The mystery word has", len(word), "letters.")
    print("You have", max_attempts, "attempts.")

    while (attempts < max_attempts):
        letter = input("\nGuess a letter: ").lower()

        if (len(letter) != 1):
            print("Please enter only one letter.")
            continue

        if (letter < "a" or letter > "z"):
            print("Please enter a letter from a to z.")
            continue

        if (letter in guessed_letters):
            print("You already guessed that letter.")
            continue

        guessed_letters.append(letter)
        attempts = attempts + 1

        if letter in word:
            print("Correct!")
            correct_guesses = correct_guesses + 1
        else:
            print("Wrong!")

        print("Letters guessed:", guessed_letters)
        print("Attempts remaining:", max_attempts - attempts)
        
        #this condition help us to verify if all the letters had been guessed
        if all(char in guessed_letters for char in word):
            print("\nCongratulations! You guessed the word:", word)
            return correct_guesses

    print("\nGame over! The word was:", word)
    return correct_guesses


def main():
    # repeats the menu until the user chooses to exit and also keeps track of the games played and total correct guesses.
    games_played = 0
    total_correct_guesses = 0

    while True:
        option = menu()

        if (option == "1"):
            word = select_word()
            max_attempts = len(word) + 2

            score = play(word, max_attempts)

            games_played = games_played + 1
            total_correct_guesses = total_correct_guesses + score

            print("\n===== STATISTICS =====")
            print("Games played:", games_played)
            print("Total correct guesses:", total_correct_guesses)

        elif (option == "2"):
            print("\nThanks for playing BLUEMAN!")
            print("Total games played:", games_played)
            print("Total correct guesses:", total_correct_guesses)
            break

        else:
            print("Invalid option. Please choose 1 or 2.")


main()
