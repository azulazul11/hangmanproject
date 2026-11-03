"""
This code contains:
- functions with parameters and return values
- conditionals 
- loops 
- random library
- arithmetic operators
- lists to store guessed letters
- difficulty levels and configurable attempts
- game statistics and win rate tracking
- partially guessed word display
- integrated lists, matrices, and strings
- game history tracking
"""


Improved functions, parameters, and return values.
import random


def menu():
    # displays the main menu and returns the selected option
    print("\n===== BLUEMAN =====")
    print("1. Play")
    print("2. Statistics")
    print("3. Game history")
    print("4. Exit")

    option = input("Choose an option: ")
    return option


def select_word():
    # selects a random word and returns it
    words = ["python", "computer", "school", "programming"]
    word = random.choice(words)
    return word


def difficulty():
    # allows the player to select the difficulty and returns the attempts
    print("\n===== DIFFICULTY =====")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    option = input("Choose difficulty: ")

    if option == "1":
        attempts = 12
        level = "Easy"
    elif option == "2":
        attempts = 8
        level = "Medium"
    elif option == "3":
        attempts = 5
        level = "Hard"
    else:
        print("Invalid option. Medium difficulty selected.")
        attempts = 8
        level = "Medium"

    return attempts, level


def show_word(word, guessed_letters):
    # Displays the letters guessed and underscores for hidden letters
    hidden_word = ""

    for letter in word:
        if letter in guessed_letters:
            hidden_word = hidden_word + letter + " "
        else:
            hidden_word = hidden_word + "_ "

    print("Word:", hidden_word)


def play(word, max_attempts):
    # plays the game and returns the score and game result
    guessed_letters = []
    attempts = 0
    correct_guesses = 0

    print("\nLet's play BLUEMAN!")
    print("The mystery word has", len(word), "letters.")
    print("You have", max_attempts, "attempts.")

    while attempts < max_attempts:

        show_word(word, guessed_letters)

        letter = input("\nGuess a letter: ").lower()

        if len(letter) != 1:
            print("Please enter only one letter.")
            continue

        if letter < "a" or letter > "z":
            print("Please enter a letter from a to z.")
            continue

        if letter in guessed_letters:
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

        # Checks if all letters in the word have been guessed
        if all(char in guessed_letters for char in word):
            print("\nCongratulations! You guessed the word:", word)
            return correct_guesses, True, attempts

    print("\nGame over! The word was:", word)
    return correct_guesses, False, attempts


def statistics(games_played, games_won, games_lost,
                total_correct_guesses):
    # displays the player's statistics and calculates the win rate
    print("\n===== STATISTICS =====")
    print("Games played:", games_played)
    print("Games won:", games_won)
    print("Games lost:", games_lost)
    print("Total correct guesses:", total_correct_guesses)

    if games_played > 0:
        win_rate = (games_won / games_played) * 100
        print("Win rate:", round(win_rate, 2), "%")
    else:
        print("Win rate: 0%")


def show_history(history):
    # displays the game history stored in a matrix
    print("\n===== GAME HISTORY =====")

    if len(history) == 0:
        print("No games played yet.")
    else:
        print("Game | Word | Difficulty | Attempts | Result")

        for row in history:
            print(row[0], "|", row[1], "|", row[2],
                  "|", row[3], "|", row[4])


def main():
    # controls the game and stores statistics and game history
    games_played = 0
    games_won = 0
    games_lost = 0
    total_correct_guesses = 0

    # matrix that stores the information of each game
    history = []

    while True:
        option = menu()

        if option == "1":
            word = select_word()
            max_attempts, level = difficulty()

            score, won, attempts = play(word, max_attempts)

            games_played = games_played + 1
            total_correct_guesses = total_correct_guesses + score

            if won:
                games_won = games_won + 1
                result = "Won"
            else:
                games_lost = games_lost + 1
                result = "Lost"

            # adds each game as a row in the history matrix
            game = [games_played, word, level, attempts, result]
            history.append(game)

        elif option == "2":
            statistics(
                games_played,
                games_won,
                games_lost,
                total_correct_guesses
            )

        elif option == "3":
            show_history(history)

        elif option == "4":
            print("\nThanks for playing BLUEMAN!")

            statistics(
                games_played,
                games_won,
                games_lost,
                total_correct_guesses
            )

            break

        else:
            print("Invalid option. Please choose from 1 to 4.")


main()

