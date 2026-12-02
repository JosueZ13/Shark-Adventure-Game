import Chapter3,main_game,globalvars,time
from Class import shark,boss_shark,endings
from random import choice

# Displays the player's current attributes followed by a visual divider
def ch4_attributes(player1):
    player1.attributes()
    print("================")


# Main scene menu for Chapter 4
def ch4_scene(player1):
    # Display the available choices for shutting down the machine
    print("\nChoose one of the following")
    print("1.Disable machine using clues\n2.Fight a guarding predator\n3.Search for another way to shut it down\n4.Go back")
    scene_4 = input("Enter your choice: ")

    # Evaluate the player's menu selection
    match str(scene_4):
        # Option 1: Attempt to disable the machine using the collected clues (Ending 1 path)
        case "1":
            clue_end(player1)

        # Option 2: Fight the guarding sharks (up to 3 total) to earn missing clues
        case "2":
            if globalvars.shark_defeat < 3:
                final_boss(player1)
            elif not globalvars.shark_defeat < 3:
                print("You have already defeated the shark")
                ch4_scene(player1)

        # Option 3: Start or resume the three-part machine override puzzle (Ending 2 path)
        case "3":
            print("\n You have found an error in the machine")
            print("Solve the puzzles to terminate it")
            globalvars.t()
            # Resume from whichever puzzle is still active
            if globalvars.puzzle1_active:
                puzzle1(player1)
            elif globalvars.puzzle2_active:
                puzzle2(player1)
            elif globalvars.puzzle3_active:
                puzzle3(player1)
            else:
                print("Puzzles already solved")

        # Option 4: Return to Chapter 3's scene menu
        case "4":
            print("Back to Chapter3")
            Chapter3.ch3_scene(player1)

        # Handle unexpected inputs and reload the Chapter 4 menu
        case _:
            print("Invalid input")
            globalvars.t()
            ch4_scene(player1)


# Checks if the player has all 3 clues to trigger Ending 1 and advance to Chapter 5
def clue_end(player1):
    required_clues = ["Clue1", "Clue2", "Clue3"]
    missing_clues = []

    # Check which required clues are missing from the player's inventory
    for clue in required_clues:
        if clue not in player1.inventory:
            missing_clues.append(clue)

    # If all clues are collected, count down, destroy the machine, and trigger Ending 1
    if all(clue in player1.inventory for clue in required_clues):
        for x in range(3, 0, -1):
            print(x)
            time.sleep(1)
        print("KABOOOOM")
        print("CONGRATULATIONS")
        print("The machine has been destroyed")
        continue_game = input("Press any key to continue")
        endings.ending1 = True
        if continue_game != None:
            main_game.ch5(player1)
        return False

    # Otherwise, tell the player which clues they still need and return to the menu
    else:
        print(f"You are missing {missing_clues}")
        ch4_scene(player1)


# Turn-based boss battle against up to 3 guarding sharks to earn missing clues
def final_boss(player1):
    # Stop if all 3 guarding sharks have already been defeated
    if globalvars.shark_defeat >= 3:
        print("Sharks already defeated")
        return False

    # Reset the boss shark's health to 200 for this fight
    boss_shark.charge_health(200)
    print("Try to fight the sharks for clues")

    # Loop while both the player and boss shark have health remaining
    while player1.health > 0 and boss_shark.health > 0:
        # Randomly select the boss shark's attack move
        evil_attacks = choice(boss_shark.attacks)
        attacks = input("Choose one of the following attacks: Bite,Dash,Ambush: ").capitalize()

        # Re-prompt if the player entered an invalid move
        if attacks not in boss_shark.attacks:
            print("Invalid attack")
            continue

        # Matching move: player's attack misses and they take 25 damage
        elif attacks == evil_attacks:
            print("MISS")
            print("You have taken damage")
            player1.damage(25)
            print(f"Current health is {player1.health}")

        # Different move: player hits (100 damage with the Sword, 20 damage without)
        else:
            if "Sword" in player1.inventory:
                print("HIT")
                boss_shark.damage(100)
            else:
                print("HIT")
                boss_shark.damage(20)
            print(f"Shark health is now {boss_shark.health}")

    # Check if the player lost all health
    if player1.health <= 0:
        print("Sorry you have lost")
        return False

    # If the boss shark was defeated, increment the defeat counter and check for missing clues
    elif boss_shark.health <= 0:
        globalvars.shark_defeat += 1
        missing_clues = []
        for clue in globalvars.required_clues:
            if clue not in player1.inventory:
                missing_clues.append(clue)

    # Award a random missing clue if any remain uncollected
    if missing_clues:
        rand_clue = choice(missing_clues)
        player1.add_inventory(rand_clue)

    # Display victory stats and defeated shark count
    print("YOU WON")
    print(f"Current Health is {player1.health}")
    print(f"Your inventory is {player1.inventory}")
    print(f"Shark defeated {globalvars.shark_defeat}/3")

    # Mark all guarding sharks as gone once 3 have been defeated
    if globalvars.shark_defeat >= 3:
        globalvars.shark_present = False
        print("Sharks defeated")

    # Pause before returning to the Chapter 4 menu
    continue_game = input("Press anywhere to continue ")
    if continue_game != None:
        ch4_scene(player1)


# Puzzle 1: Wire-cutting mini-game
def puzzle1(player1):
    print("\nPuzzle 1")
    cables = ["Red", "Blue", "Green"]
    # Randomly pick the correct cable to cut
    correct_cable = choice(cables)
    print("You have found three cables")

    # Loop while the player is alive
    while player1.health > 0:
        print("Cut the right cable")
        print(f"Available cables (Q to quit): {cables}")
        answer = input("Enter your choice: ").capitalize()

        # Return to the Chapter 4 menu if the player quits
        if answer == "Q":
            ch4_scene(player1)
        elif answer not in cables:
            print("invalid choice")
            globalvars.t()
            continue

        # Correct cable: mark Puzzle 1 complete and advance to Puzzle 2
        if answer == correct_cable:
            print("Well done you have solved the first puzzle")
            globalvars.puzzle1_active = False
            continue_game = input("Press any key to continue")
            if continue_game != None:
                puzzle2(player1)

        # Wrong cable: deal 10 shock damage to the player
        else:
            print("Wrong choice you have been zapped")
            print("You have lost 10hp")
            player1.damage(10)
            print(f"Your current health is now: {player1.health}")
            globalvars.t()

    # Handle loop exit if player health reaches 0
    globalvars.puzzle1_active = False
    puzzle2(player1)
    if player1.health <= 0:
        print("Sorry you have lost")


# Puzzle 2: Algebra equation mini-game (2x + 7 = 21)
def puzzle2(player1):
    print("\nPuzzle 2")
    print("A screen pop up")
    print("[Screen] Solve for x")
    print("2x + 7 = 21")

    # Loop while the player is alive
    while player1.health > 0:
        x = str(input("Enter your choice or Q to go back: "))
        match x.capitalize():
            # Correct answer (x = 7): mark Puzzle 2 complete and advance to Puzzle 3
            case "7":
                print("You have found the right solution")
                globalvars.puzzle2_active = False
                continue_game = input("Press any key to continue")
                if continue_game != None:
                    puzzle3(player1)

            # Return to the Chapter 4 menu if the player quits
            case "Q":
                print("You chose to go back")
                ch4_scene(player1)

            # Wrong answer: deal 10 shock damage
            case _:
                print("Wrong choice you have been zapped")
                player1.damage(10)
                print(f"Your current health is now: {player1.health}")

    if player1.health <= 0:
        print("Sorry you have lost")


# Puzzle 3: Riddle mini-game that unlocks Ending 2 upon completion
def puzzle3(player1):
    # Loop while the player is alive
    while player1.health > 0:
        print("\nPuzzle 3")
        print("[Screen] Solve the following riddle")
        print("I have no lungs, but I live in the sea.\nI have no legs, but I swim freely.\nI have many sharp teeth, \nand other fish fear me.What am I?")
        answer = input("Enter your answer here or Q to quit:")

        # Return to the Chapter 4 menu if the player quits
        if answer.capitalize() == "Q":
            ch4_scene(player1)

        # Correct answer ("Shark"): mark Puzzle 3 complete, set Ending 2, and advance to Chapter 5
        elif answer.capitalize() == "Shark":
            print("CONGRATULATIONS")
            print("You did it you have solved all puzzles")
            globalvars.puzzle3_active = False
            endings.ending2 = True
            continue_game = input("Press any key to continue to chapter 5")
            endings.ending2 = True
            if continue_game != None:
                main_game.ch5(player1)
                return False

        # Wrong answer: deal 10 shock damage
        elif answer.capitalize() != "Shark":
            print("Wrong answer you have been zapped")
            player1.damage(10)
            print(f"Your current health is now: {player1.health}")

        # Notify the player if their health reaches 0
        if player1.health <= 0:
            print("Sorry you have lost")


def main():
    player1 = shark()
    ch4_scene(player1)

if __name__ == "__main__":
    main()