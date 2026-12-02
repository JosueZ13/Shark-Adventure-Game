import globalvars,main_game,sys

# Displays the player's current attributes followed by a visual divider
def ch5_attributes(player1):
    player1.attributes()
    print("================")


# Main epilogue menu for Chapter 5
def ch5_scene():
    # Display the final choices for the player
    print("\nChoose one of the following")
    print("1.Return to the Reef\n2.Leave the reef\n3.Play again")

    # Loop until the player enters a valid choice
    while True:
        scene_5 = str(input(f"{globalvars.player_name}, choose one of the following: "))

        # Option 1: Trigger the "Return to the Reef" epilogue
        if scene_5 == "1":
            reef()
            return False

        # Option 3: Restart the game from the beginning
        elif scene_5 == "3":
            print("Back to the game \n")
            globalvars.t()
            main_game.intro()
            return False

        # Option 2: Trigger the "Leave the reef" cliffhanger epilogue
        elif scene_5 == "2":
            leave()
            return False

        # Re-prompt on unexpected input
        else:
            print("Invalid Input")


# Post-game menu asking the player if they want to restart or exit
def ch5_scene2():
    print("THANKS FOR PLAYING")

    # Loop until a valid Y/N response is given
    while True:
        play_again = input("Would you like to play again (Y/N)").capitalize()

        # Restart the game from the intro if the player chooses Y
        if play_again == "Y":
            print("Back to the game \n")
            globalvars.t()
            main_game.intro()
            return False

        # Exit the program completely if the player chooses N
        elif play_again == "N":
            print("Goodbye")
            sys.exit()

        # Re-prompt on unexpected input
        else:
            print("Invalid Input")


# Epilogue 1: The player returns home to celebrate with friends
def reef():
    print(f"{globalvars.player_name} you've made it back to the reef and reunited with your friends")
    print("CONGRATULATIONS")
    print("THANKS FOR PLAYING")


# Epilogue 2: The player sets off on a new adventure (sequel hook)
def leave():
    print("Congratulations you've saved your home but...")
    globalvars.t()
    print(f"A terrified swordfish comes to you")
    print("[Sword Fish] Something bad happened my home is gone")
    globalvars.t()
    print(f"{globalvars.player_name} more fish are are loosing their homes")
    print("You decide to help")
    print("TO BE CONTINUED...")



def main():
    ch5_scene()
    ch5_scene2()


if __name__ == "__main__":
    main()
