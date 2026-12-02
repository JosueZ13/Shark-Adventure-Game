import globalvars,random,interactions,main_game
from Class import shark
from random import choice

def ch1_scene(player1):#Decision list for player in Chapter1
    print("\nChoose one of the following options:")
    print("1.Hunt for food to restore energy.\n2.Talk to a friendly sea turtle for clues.\n3.Follow the strange marks (continue to Chapter 2).")
    scene_1 = str(input("Enter your choice: "))#Player inputs a choice in string so if a letter is typed game still runs with no error
    if scene_1 == "1" and player1.health != 125:#Game 1 runs if player health is less than 125
        globalvars.t()
        ch1_game(player1)
    elif scene_1 == "1" and player1.health == 125:#Game 1 does not run if player health is 125
        print("YOU ARE FULL\nTry something else")
        globalvars.t()
        ch1_scene(player1)
    elif scene_1 == "2" and "Clue1" not in player1.inventory:#Interactions runs if clue1 not in player inventory
        interactions.ch1_sea_turtle(player1)#Takes player to interactions.py
    elif scene_1 == "2"  and "Clue1" in player1.inventory:#Interactions does not run if clue1 already in player inventory
        print("You have already found Clue1")
        globalvars.t()
        ch1_scene(player1)
    elif scene_1 == "3":#Transaction to Chapter2
        main_game.ch2(player1)
    else:#If neither 1,2,3 were typed it runs invalid choice
        print("invalid choice")
        globalvars.t()
        ch1_scene(player1)

#Game1
def ch1_game(player1):
    print(f"{globalvars.player_name} there are three rocks and the fish is behind one")
    game = True#Sets game as a true boolean
    while game:#Loop runs while game is set as True
        num = ["1","2","3"]#Numbers list
        rand_num = choice(num)#Choice command chooses a random number as the right one
        guess = ''#Sets guess variable
        while guess != rand_num:#Loop runs as long as the user hasn't guessed the right number
            guess = (input("Choose rock 1, 2 or 3: "))#User inputs guess
            if guess == rand_num:#If user guess the right number
                print("Congratulations you have found the fish")
                player1.cure(25)#Adds 25 points to player health bar
                print(f"Your health is now: {player1.health}")
                ch1_scene(player1)#Goes back to decision list of Chapter1
                game = False#Sets game as False and finishes the loop

            elif guess not in num:#If player typed an unexpected input
                print("Invalid Input")
            elif guess != rand_num:#If player did not guess the right number
                print("Sorry you missed the fish")
                while True:#Loop to try again
                    again = str(input("Would you like to try again (Y/N): ").upper())
                    if again == "Y":#When player wants to try again it runs the game one more time
                        ch1_game(player1)
                        return False
                    elif again == "N":#When player does not want to try again it takes him back to decision list of Chapter 1
                        ch1_scene(player1)
                    else:#Not expected input
                        print("Invalid Input")












def main():
    player1 = shark()
    ch1_scene(player1)


if __name__ == "__main__":
    main()