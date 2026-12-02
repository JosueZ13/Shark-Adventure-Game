from unittest import case
from Class import endings

import Chapter1,Chapter2,Chapter3,Chapter4,Chapter5,globalvars,ch_intro
from Class import shark,big_shark

# Character creation and game setup screen
def intro():
    # Prompt the player for their name and shark color, storing them globally
    globalvars.player_name = input("Please enter your name: ").capitalize()
    globalvars.shark_color = input("Enter your favorite color: ").capitalize()

    # Initialize the player object and display starting attributes
    player1 = shark()
    player1.attributes()

    # Wait for the player to press Enter before launching Chapter 1
    continue_playing = input("Press any key to start the game")
    if continue_playing is not None or None:
        ch1(player1)
    return player1


# Chapter 1 transition and confirmation prompt
def ch1(player1):
    print(f"\nWelcome {globalvars.player_name} to Chapter 1")
    globalvars.t()
    # Display Chapter 1 opening narration
    ch_intro.ch1_intro()

    # Ask the player if they want to begin or exit the game
    while True:
        game = input("Are you ready to start the adventure (Y/N): ")
        match game.upper():
            case "Y":
                ch_intro.ch1_scene()
                globalvars.t()
                Chapter1.ch1_scene(player1)
                return False
            case "N":
                print("Good Bye")
                return False
            case _:
                print("Invalid input")


# Chapter 2 transition and confirmation prompt
def ch2(player1):
    print("\nWelcome to Chapter 2")
    # Display current player stats before starting the chapter
    Chapter2.ch2_attributes(player1)
    globalvars.t()
    ch_intro.ch2_intro()

    # Prompt the player to proceed into Chapter 2 or return to Chapter 1
    while True:
        game = input(f"{globalvars.player_name}, do you wish to continue (Y/N go back): ")
        match game.upper():
            case "Y":
                ch_intro.ch2_scene()
                globalvars.t()
                Chapter2.ch2_scene(player1)
                return False
            case "N":
                print("Back to Chapter 1")
                Chapter1.ch1_scene(player1)
                return False
            case _:
                print("Invalid input")


# Chapter 3 transition and confirmation prompt
def ch3(player1):
    print("\nWelcome to Chapter 3")
    Chapter3.ch3_attributes(player1)
    globalvars.t()
    ch_intro.ch3_intro()

    # Prompt the player to proceed into Chapter 3 or return to Chapter 2
    while True:
        game = input(f"{globalvars.player_name}, do you wish to continue (Y/N go back): ")
        match game.upper():
            case "Y":
                ch_intro.ch3_scene()
                globalvars.t()
                Chapter3.ch3_scene(player1)
                return False
            case "N":
                print("Back to Chapter 2")
                # Reset the Chapter 2 shark's presence if the player goes back
                big_shark.is_present = True
                Chapter2.ch2_scene(player1)
                return False
            case _:
                print("Invalid input")


# Chapter 4 transition and confirmation prompt
def ch4(player1):
    print("\nWelcome to Chapter 4")
    Chapter4.ch4_attributes(player1)
    globalvars.t()
    ch_intro.ch4_intro()

    # Prompt the player to proceed into Chapter 4 or return to Chapter 3
    while True:
        game = input(f"{globalvars.player_name}, do you wish to continue (Y/N go back): ")
        match game.upper():
            case "Y":
                ch_intro.ch4_scene()
                globalvars.t()
                Chapter4.ch4_scene(player1)
                return False
            case "N":
                print("Back to Chapter 3")
                Chapter3.ch3_scene(player1)
                return False
            case _:
                print("Invalid input")


# Chapter 5 epilogue router based on which ending the player unlocked
def ch5(player1):
    print("\nWelcome to Chapter 5")
    Chapter5.ch5_attributes(player1)
    globalvars.t()
    ch_intro.ch5_intro()
    globalvars.t()

    # Branch to Ending 1 (machine destroyed with clues) or Ending 2 (machine disabled via puzzles)
    if endings.ending1:
        ch_intro.ch5_scene1()
        Chapter5.ch5_scene()
    elif endings.ending2:
        ch_intro.ch5_scene2()
        Chapter5.ch5_scene2()


def main():
    intro()

if __name__ == "__main__":
    main()