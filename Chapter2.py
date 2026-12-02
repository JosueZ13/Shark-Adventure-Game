import Chapter1,main_game,time,globalvars
from Class import shark,big_shark
from random import choice

# Displays the player's current attributes followed by a visual divider
def ch2_attributes(player1):
    player1.attributes()
    print("================")


# Main scene menu for Chapter 2
def ch2_scene(player1):
    # Print the player's available choices for this scene
    print("\nChoose one of the following options: ")
    print("1.Fight the shark for a clue(Clue2)\n2.Hide among the rocks(Wait)\n3.Scape through a narrow passage(Go to Chapter 3)\n4.Swim back(Chapter1)")
    scene_2 = str(input("Enter your choice: "))

    # Option 1: Fight the shark if it is both alive and present
    if scene_2 == "1":
        if big_shark.alive and big_shark.is_present:
            ch2_fight_game(player1)
        else:
            print("\nThere is no shark to fight")
            globalvars.t()
            ch2_scene(player1)

    # Option 2: Hide from the shark if it is still around
    elif scene_2 == "2":
        if big_shark.is_present and big_shark.alive:
            ch2_hide_game(player1)
        else:
            print("\nThere is no shark to hide from")
            globalvars.t()
            ch2_scene(player1)

    # Option 3: Advance to Chapter 3 only if the shark is dead or gone
    elif scene_2 == "3":
        if big_shark.is_present and big_shark.alive:
            print("You can't go through there while the shark still is present")
            globalvars.t()
            ch2_scene(player1)
        else:
            main_game.ch3(player1)

    # Option 4: Retreat to Chapter 1 and reset the shark's presence
    elif scene_2 == "4":
        print("Back to Chapter 1")
        big_shark.is_present = True
        Chapter1.ch1_scene(player1)

    # Handle invalid menu inputs and reload the scene
    else:
        print("Invalid input")
        globalvars.t()
        ch2_scene(player1)


# Turn-based combat mini-game against the big shark
def ch2_fight_game(player1):
    # Loop while both the player and the shark still have health remaining
    while player1.health > 0 and big_shark.health > 0:
        # Randomly select an attack move for the enemy shark
        evil_attack = choice(big_shark.attacks)
        # Prompt the player to pick an attack or quit the fight
        attacks = str(input("Choose one of the following attacks (Q to quit): Bite,Dash,Ambush: "))

        # Return to the Chapter 2 menu if the player chooses to quit
        if attacks.capitalize() == "Q":
            ch2_scene(player1)

        # Re-prompt if the player entered an unrecognized attack
        elif attacks.capitalize() not in big_shark.attacks:
            print("Invalid input")
            continue

        # If both chose the same move, the player's attack misses and they take 25 damage
        elif attacks.capitalize() == evil_attack:
            print("MISS")
            print("You have taken damage")
            player1.damage(25)
            print(f"Your current health is now: {player1.health}")
            continue

        # If the moves differ, the player lands a hit and deals 20 damage to the shark
        elif attacks.capitalize() != evil_attack:
            print("HIT")
            big_shark.damage(20)
            print(f"Shark's health is now: {big_shark.health}")
            continue

        globalvars.t()
        ch2_scene(player1)

    # Check if the loop ended because the player ran out of health
    if player1.health <= 0:
        print("Sorry you have lost")
        return False

    # Otherwise, the player defeated the shark
    else:
        globalvars.t()
        print("\nYOU WON")
        print(f"Your current health is now: {player1.health}")
        print("The shark has drop a clue")
        # Reward the player with Clue2 and display updated inventory
        player1.add_inventory("Clue2")
        print(f"Your inventory is {player1.inventory}")
        # Update the shark's status to dead and no longer present
        big_shark.death()
        big_shark.shark_gone()

        # Pause before returning to the Chapter 2 scene menu
        Continue = input("press any key to continue")
        if Continue is not None:
            ch2_scene(player1)


# Stealth mini-game where the player waits to see if the shark leaves
def ch2_hide_game(player1):
    # Randomly decide whether the shark stays ("Shark") or leaves ("Gone")
    shark_fight = ["Shark", "Gone"]
    scape = choice(shark_fight)

    # 3-second countdown for suspense
    for x in range(3, 0, -1):
        print(x)
        time.sleep(1)

    # Reveal the outcome and update the shark's presence if it left
    print(scape)
    if scape == "Gone":
        print("Shark is GONE")
        big_shark.shark_gone()
        globalvars.t()
        ch2_scene(player1)
    elif scape == "Shark":
        print("Shark is NOT gone")
        globalvars.t()
        ch2_scene(player1)


def main():
    player1 = shark()
    ch2_scene(player1)


if __name__ == "__main__":
    main()
