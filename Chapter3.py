from Class import shark,big_shark
import random,main_game,Chapter2,globalvars


# Displays the player's current attributes followed by a visual divider
def ch3_attributes(player1):
    player1.attributes()
    print("================")


# Main scene menu for Chapter 3
def ch3_scene(player1):
    # Display the available choices for this chapter
    print("\nChoose one of the following options: ")
    print(
        "1.Explore the ruins for a clue (Clue3)\n2.Solve a puzzle to unlock an ancient chamber(Secret)\n3.Search for a hidden tunnel (find a shortcut to Chapter 4)\n4.Return to Chapter 2")
    scene_3 = str(input("Enter your choice: "))

    # Evaluate the player's menu selection
    match scene_3:
        # Option 1: Start the statue exploration game if Clue3 hasn't been collected yet
        case "1":
            if "Clue3" not in player1.inventory:
                print(f"{globalvars.player_name} you found three ancient statues")
                globalvars.t()
                print("The clue is behind one of them")
                ch3_explore_game(player1)
            else:
                print("Clue already found")
                ch3_scene(player1)

        # Option 2: Start the riddle puzzle if the player hasn't unlocked the Sword yet
        case "2":
            if "Sword" not in player1.inventory:
                ch3_puzzle_game(player1)
            else:
                print("Secret Chamber already open")
                ch3_scene(player1)

        # Option 3: Confirm before advancing to Chapter 4
        case "3":
            while True:
                sure = input("Are you sure you want to move to chapter 4 (Y/N): ").upper()
                match sure:
                    case "Y":
                        main_game.ch4(player1)
                        return False
                    case "N":
                        ch3_scene(player1)
                        return False
                    case _:
                        print("Invalid Input")

        # Option 4: Return to Chapter 2 and reset the shark's presence
        case "4":
            print("Returning to Chapter 2")
            big_shark.is_present = True
            globalvars.t()
            Chapter2.ch2_scene(player1)

        # Handle unexpected inputs and reload the Chapter 3 menu
        case _:
            print("Invalid Input")
            globalvars.t()
            ch3_scene(player1)


# Statue guessing mini-game to find Clue3
def ch3_explore_game(player1):
    print("1.Shark Statue \n2.Turtle Statue\n3.Whale Statue\n4.Turn Back")

    # Control flag for the outer game loop
    game = True
    while game:
        # Pick a random statue number (1 to 3) to hide the clue behind
        rand_num = random.randint(1, 3)
        guess = ''

        # Keep prompting until the player picks the right statue
        while guess != rand_num:
            guess = int(input("Choose statue 1, 2 or 3: "))

            # Correct statue: add Clue3 to inventory and exit the loop
            if guess == rand_num:
                print("Congratulations you have found clue3")
                player1.add_inventory("Clue3")
                print(f"Your inventory is now {player1.inventory}")
                game = False

            # Wrong statue: trigger a trap, deal 10 damage, and ask to retry
            else:
                print("Sorry you have fallen in a trap")
                print("You have received 10 damage")
                player1.damage(10)
                print(f"Your current health is {player1.health}")

                # Prompt the player to retry or return to the Chapter 3 menu
                while True:
                    again = input("Would you like to try again (Y/N): ").upper()
                    if again == "N":
                        ch3_scene(player1)
                        return False
                    elif again == "Y":
                        ch3_explore_game(player1)
                    else:
                        print("Invalid Input")
                        continue

        # Return to the Chapter 3 menu after finding the clue
        ch3_scene(player1)


# Riddle mini-game to unlock the secret chamber and earn the Sword
def ch3_puzzle_game(player1):
    print("You found an ancient stone door!")
    print("Answer three riddles to unlock it.")

    # List of [question, expected_answer] pairs
    questions = [
        ["What animal has eight arms?", "octopus"],
        ["What is the largest animal in the ocean?", "blue whale"],
        ["What color is the sky?", "blue"]
    ]

    # Loop through each riddle in order
    for question, answer in questions:
        while True:
            # Prompt the player and convert input to lowercase for comparison
            guess = input(question + " ").lower()

            # Move to the next riddle if the answer is correct
            if guess == answer:
                print("Correct!")
                break

            # On a wrong answer, ask if the player wants to restart the puzzle or quit
            else:
                print("Wrong answer")
                while True:
                    again = input("Would you like to try again (Y/N): ").upper()
                    if again == "N":
                        ch3_scene(player1)
                        return False
                    elif again == "Y":
                        ch3_puzzle_game(player1)
                    else:
                        print("Invalid Input")
                        continue

    # Reward the player with the Sword once all three riddles are solved
    print("The ancient chamber is unlocked!")
    print("Congratulations You have found a sword")
    player1.add_inventory("Sword")
    print(f"Your inventory is now {player1.inventory}")
    ch3_scene(player1)



def main():
    player1 = shark()
    ch3_scene(player1)


if __name__ == "__main__":
    main()
