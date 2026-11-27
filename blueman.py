"""
This code contains:
- functions with parameters and return values
- conditionals and loops
- random and Colorama libraries
- arithmetic operators
- Llists, matrices, and strings
- three difficulty levels with 7 attempts
- single-player and two-player modes
- score and winner tracking
- game statistics and win rate
- game history
- file handling and input validation
"""

import random
from colorama import Fore, Style, just_fix_windows_console
just_fix_windows_console()


def menu():
    """
    ALGORITHM:
    1. Display the main menu with all available options.
    2. Ask the user to select an option.
    3. Return the selected option.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("            BLUEMAN")
    print("        Word Challenge")
    print("--------------------------------" + Style.RESET_ALL)

    print(Fore.GREEN + "\n01 - Single Player")
    print(Fore.GREEN + "02 - Two Players")
    print(Fore.YELLOW + "03 - Statistics")
    print(Fore.MAGENTA + "04 - Game History")
    print(Fore.LIGHTCYAN_EX + "05 - Add a Word")
    print(Fore.RED + "06 - Exit" + Style.RESET_ALL)

    print("--------------------------------")

    option = input("Choose an option: ")
    return option


def select_word(level):
    """
    ALGORITHM:
    1. Receive the selected difficulty level.
    2. Open the corresponding text file.
    3. Read all words from the file.
    4. Remove newline characters and empty entries.
    5. Store the cleaned words in a list.
    6. Randomly select one word.
    7. Return the selected word.
    """

    if level == "Easy":
        filename = "facil.txt"
    elif level == "Medium":
        filename = "medio.txt"
    else:
        filename = "dificil.txt"

    file = open(filename, "r")
    words = file.readlines()
    file.close()

    clean_words = []

    for word in words:
        word = word.strip().lower()

        if word != "":
            clean_words.append(word)

    if len(clean_words) == 0:
        print(Fore.RED + "There are no words in this file." + Style.RESET_ALL)
        return ""

    word = random.choice(clean_words)
    return word


def difficulty():
    """
    ALGORITHM:
    1. Display the three difficulty levels.
    2. Ask the user to select a difficulty.
    3. Validate the selected option.
    4. Assign the corresponding difficulty level.
    5. Set the maximum attempts to seven.
    6. Return the attempts and difficulty level.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("          SELECT LEVEL")
    print("--------------------------------" + Style.RESET_ALL)

    print("01 - Easy")
    print("02 - Medium")
    print("03 - Hard")

    option = input("\nChoose difficulty: ")

    while option != "1" and option != "01" and option != "2" and option != "02" and option != "3" and option != "03":
        print(Fore.RED + "Invalid option. Please choose 01, 02 or 03." + Style.RESET_ALL)
        option = input("Choose difficulty: ")

    if option == "1" or option == "01":
        level = "Easy"
    elif option == "2" or option == "02":
        level = "Medium"
    else:
        level = "Hard"

    attempts = 7

    return attempts, level


def add_word():
    """
    ALGORITHM:
    1. Display the available difficulty levels.
    2. Ask the user to select a difficulty.
    3. Identify the corresponding text file.
    4. Request a new word.
    5. Validate that the word is not empty.
    6. Check that the word contains only letters.
    7. Open the file and check for duplicate words.
    8. If the word already exists, reject the entry.
    9. Otherwise, append the word to the file.
    10. Return True if successful or False otherwise.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("           ADD A WORD")
    print("--------------------------------" + Style.RESET_ALL)

    print("01 - Easy")
    print("02 - Medium")
    print("03 - Hard")

    option = input("\nChoose difficulty: ")

    if option == "1" or option == "01":
        filename = "facil.txt"
        level = "Easy"
    elif option == "2" or option == "02":
        filename = "medio.txt"
        level = "Medium"
    elif option == "3" or option == "03":
        filename = "dificil.txt"
        level = "Hard"
    else:
        print(Fore.RED + "Invalid option." + Style.RESET_ALL)
        return False

    word = input("Enter the new word: ").lower().strip()

    if len(word) == 0:
        print(Fore.RED + "You cannot add an empty word." + Style.RESET_ALL)
        return False

    for letter in word:
        if letter < "a" or letter > "z":
            print(Fore.RED + "Please enter only letters without spaces or numbers." + Style.RESET_ALL)
            return False

    # Checks if the word already exists in the file
    file = open(filename, "r")
    words = file.readlines()
    file.close()

    for existing_word in words:
        if existing_word.strip().lower() == word:
            print(Fore.YELLOW + "This word already exists in the file." + Style.RESET_ALL)
            return False

    # Adds the word if it does not exist
    file = open(filename, "a")
    file.write(word + "\n")
    file.close()

    print(Fore.GREEN + "\nWord successfully added!" + Style.RESET_ALL)
    print("Difficulty:", level)

    return True


def show_word(word, guessed_letters):
    """
    ALGORITHM:
    1. Receive the secret word and guessed letters.
    2. Create an empty string to display the word.
    3. Iterate through every letter in the secret word.
    4. If the letter has been guessed, display it.
    5. Otherwise, display an underscore.
    6. Print the partially revealed word.
    """

    hidden_word = ""

    for letter in word:
        if letter in guessed_letters:
            hidden_word = hidden_word + letter + " "
        else:
            hidden_word = hidden_word + "_ "

    print("\nWord:", Fore.CYAN + hidden_word + Style.RESET_ALL)


def play(word, max_attempts):
    """
    ALGORITHM:
    1. Initialize the guessed letters list and counters.
    2. Display the game instructions and attempts.
    3. Repeat while the player has remaining attempts.
    4. Display the partially revealed word.
    5. Ask the player to guess a letter.
    6. Validate the input:
       - Only one character is allowed.
       - Only letters from a to z are accepted.
       - Previously guessed letters are rejected.
    7. Add the valid letter to the guessed letters list.
    8. If the letter belongs to the word, increase the score.
       Otherwise, increase the incorrect attempts counter.
    9. Display the guessed letters and remaining attempts.
    10. Check if all letters have been guessed.
    11. Return the score, result and attempts.
    """

    guessed_letters = []
    attempts = 0
    correct_guesses = 0

    print(Fore.CYAN + "\n--------------------------------")
    print("         GAME IN PROGRESS")
    print("--------------------------------" + Style.RESET_ALL)

    print("You have", max_attempts, "attempts.")

    while attempts < max_attempts:

        show_word(word, guessed_letters)

        letter = input("\nGuess a letter: ").lower()

        if len(letter) != 1:
            print(Fore.YELLOW + "Please enter only one letter." + Style.RESET_ALL)
            continue

        if letter < "a" or letter > "z":
            print(Fore.YELLOW + "Please enter a letter from a to z." + Style.RESET_ALL)
            continue

        if letter in guessed_letters:
            print(Fore.YELLOW + "You already guessed that letter." + Style.RESET_ALL)
            continue

        guessed_letters.append(letter)

        if letter in word:
            print(Fore.GREEN + "Correct!" + Style.RESET_ALL)
            correct_guesses = correct_guesses + 1

        else:
            print(Fore.RED + "Wrong!" + Style.RESET_ALL)
            attempts = attempts + 1

        print("Letters guessed:", guessed_letters)
        print("Attempts remaining:", max_attempts - attempts)

        # Checks if all letters in the word have been guessed
        if all(char in guessed_letters for char in word):
            print(Fore.GREEN + "\n--------------------------------")
            print("          YOU WON!")
            print("--------------------------------" + Style.RESET_ALL)
            print("Congratulations! The word was:", word)

            return correct_guesses, True, attempts

    print(Fore.RED + "\n--------------------------------")
    print("          GAME OVER")
    print("--------------------------------" + Style.RESET_ALL)
    print("The word was:", word)

    return correct_guesses, False, attempts


def two_players():
    """
    ALGORITHM:
    1. Request the names of both players.
    2. Ask how many battles they want to play.
    3. Validate the names and number of battles.
    4. Initialize both players' scores and battle history.
    5. Select the difficulty level.
    6. Repeat for the selected number of battles:
       a. Select a random word for Player 1.
       b. Start Player 1's turn and save the result.
       c. Select a random word for Player 2.
       d. Start Player 2's turn and save the result.
       e. Compare both players' results.
       f. Assign a point to the battle winner.
       g. Store the results in a matrix.
    7. Compare the total points of both players.
    8. Display the overall winner or a tie.
    9. Display the complete battle history.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("          TWO PLAYERS")
    print("--------------------------------" + Style.RESET_ALL)

    player1 = input("Enter Player 1 name: ").strip()

    while player1 == "":
        print(Fore.RED + "Name cannot be empty." + Style.RESET_ALL)
        player1 = input("Enter Player 1 name: ").strip()

    player2 = input("Enter Player 2 name: ").strip()

    while player2 == "":
        print(Fore.RED + "Name cannot be empty." + Style.RESET_ALL)
        player2 = input("Enter Player 2 name: ").strip()

    while player2.lower() == player1.lower():
        print(Fore.YELLOW + "Players must have different names." + Style.RESET_ALL)
        player2 = input("Enter Player 2 name: ").strip()

        while player2 == "":
            print(Fore.RED + "Name cannot be empty." + Style.RESET_ALL)
            player2 = input("Enter Player 2 name: ").strip()

    battles = input("\nHow many battles do you want to play? ")

    while not battles.isdigit() or int(battles) <= 0:
        print(Fore.RED + "Please enter a valid positive number." + Style.RESET_ALL)
        battles = input("How many battles do you want to play? ")

    battles = int(battles)

    player1_points = 0
    player2_points = 0
    battle_history = []

    max_attempts, level = difficulty()

    for battle in range(1, battles + 1):

        print(Fore.CYAN + "\n--------------------------------")
        print("             BATTLE", battle)
        print("--------------------------------" + Style.RESET_ALL)

        # Player 1 turn
        word1 = select_word(level)

        if word1 == "":
            print(Fore.RED + "Battle cancelled because the word file is empty." + Style.RESET_ALL)
            return

        print(Fore.GREEN + "\n" + player1 + "'s turn!" + Style.RESET_ALL)

        score1, won1, attempts1 = play(word1, max_attempts)

        # Player 2 turn
        word2 = select_word(level)

        if word2 == "":
            print(Fore.RED + "Battle cancelled because the word file is empty." + Style.RESET_ALL)
            return

        print(Fore.GREEN + "\n" + player2 + "'s turn!" + Style.RESET_ALL)

        score2, won2, attempts2 = play(word2, max_attempts)

        print(Fore.CYAN + "\n--------------------------------")
        print("          BATTLE RESULTS")
        print("--------------------------------" + Style.RESET_ALL)

        print(player1, "- Correct guesses:", score1)
        print(player2, "- Correct guesses:", score2)

        # Compares both players' results
        if won1 and not won2:
            winner = player1
            player1_points = player1_points + 1

        elif won2 and not won1:
            winner = player2
            player2_points = player2_points + 1

        elif score1 > score2:
            winner = player1
            player1_points = player1_points + 1

        elif score2 > score1:
            winner = player2
            player2_points = player2_points + 1

        else:
            winner = "Tie"

        if winner == "Tie":
            print(Fore.YELLOW + "\nIt's a tie!" + Style.RESET_ALL)
        else:
            print(Fore.GREEN + "\nBattle winner:", winner + Style.RESET_ALL)

        # Stores each battle in a matrix
        battle_record = [battle, player1, score1,
                         player2, score2, winner]

        battle_history.append(battle_record)

    # Displays final results
    print(Fore.CYAN + "\n--------------------------------")
    print("          FINAL RESULTS")
    print("--------------------------------" + Style.RESET_ALL)

    print(player1, "total points:", player1_points)
    print(player2, "total points:", player2_points)

    if player1_points > player2_points:
        final_winner = player1

    elif player2_points > player1_points:
        final_winner = player2

    else:
        final_winner = "Tie"

    if final_winner == "Tie":
        print(Fore.YELLOW + "\nTHE MATCH ENDED IN A TIE!" + Style.RESET_ALL)
    else:
        print(Fore.GREEN + "\nOVERALL WINNER:", final_winner + Style.RESET_ALL)

    # Displays the battle history
    print("\nBATTLE HISTORY")

    for row in battle_history:
        print("Battle", row[0], "|",
              row[1], ":", row[2], "|",
              row[3], ":", row[4], "| Winner:", row[5])

    print("--------------------------------")


def statistics(games_played, games_won, games_lost,
               total_correct_guesses, total_user_words):
    """
    ALGORITHM:
    1. Receive the player's accumulated statistics.
    2. Display the total games played.
    3. Display games won and lost.
    4. Display total correct guesses and words added.
    5. If at least one game has been played:
       Calculate the win rate:
       (games won / games played) * 100.
    6. Otherwise, display a win rate of zero.
    7. Display all statistics.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("        PLAYER STATISTICS")
    print("--------------------------------" + Style.RESET_ALL)

    print("Games played:", games_played)
    print("Games won:", games_won)
    print("Games lost:", games_lost)
    print("Total correct guesses:", total_correct_guesses)
    print("Words added by user:", total_user_words)

    if games_played > 0:
        win_rate = (games_won / games_played) * 100
        print("Win rate:", round(win_rate, 2), "%")
    else:
        print("Win rate: 0%")

    print("--------------------------------")


def show_history(history):
    """
    ALGORITHM:
    1. Receive the game history matrix.
    2. Check if the matrix is empty.
    3. If empty, display a message.
    4. Otherwise, display the history headings.
    5. Iterate through every row in the matrix.
    6. Display the game number, word, difficulty,
       attempts and result.
    """

    print(Fore.CYAN + "\n--------------------------------")
    print("           GAME RECORDS")
    print("--------------------------------" + Style.RESET_ALL)

    if len(history) == 0:
        print("No games played yet.")

    else:
        print("Game | Word | Difficulty | Attempts | Result")

        for row in history:
            print(row[0], "|", row[1], "|", row[2],
                  "|", row[3], "|", row[4])

    print("--------------------------------")


def main():
    """
    ALGORITHM:
    1. Initialize all game statistics and counters.
    2. Create an empty matrix to store game history.
    3. Start an infinite loop using while True.
    4. Display the main menu and request an option.
    5. Evaluate the selected option:
       - Single Player: Start an individual game.
       - Two Players: Start a multiplayer competition.
       - Statistics: Display accumulated statistics.
       - Game History: Display previous individual games.
       - Add a Word: Add a new word to a difficulty file.
       - Exit: Display final statistics and terminate.
    6. After each individual game:
       Update the counters and store the result
       in the game history matrix.
    7. If the option is invalid, display an error message.
    8. Repeat until the user selects Exit.
    """

    games_played = 0
    games_won = 0
    games_lost = 0
    total_correct_guesses = 0
    total_user_words = 0

    history = []

    while True:

        option = menu()

        # Single-player mode
        if option == "1" or option == "01":

            max_attempts, level = difficulty()
            word = select_word(level)

            if word == "":
                continue

            score, won, attempts = play(word, max_attempts)

            games_played = games_played + 1
            total_correct_guesses = total_correct_guesses + score

            if won:
                games_won = games_won + 1
                result = "Won"

            else:
                games_lost = games_lost + 1
                result = "Lost"

            # Adds each game as a row in the history matrix
            game = [games_played, word, level, attempts, result]
            history.append(game)

        # Two-player mode
        elif option == "2" or option == "02":

            two_players()

        # Displays statistics
        elif option == "3" or option == "03":

            statistics(
                games_played,
                games_won,
                games_lost,
                total_correct_guesses,
                total_user_words
            )

        # Displays game history
        elif option == "4" or option == "04":

            show_history(history)

        # Adds a new word
        elif option == "5" or option == "05":

            added = add_word()

            if added:
                total_user_words = total_user_words + 1
                print("Total words added by user:", total_user_words)

        # Exits the program
        elif option == "6" or option == "06":

            print(Fore.CYAN + "\n--------------------------------")
            print("       THANKS FOR PLAYING!")
            print("            BLUEMAN")
            print("--------------------------------" + Style.RESET_ALL)

            statistics(
                games_played,
                games_won,
                games_lost,
                total_correct_guesses,
                total_user_words
            )

            break

        else:
            print(Fore.RED + "Invalid option. Please choose from 01 to 06." + Style.RESET_ALL)


main()

