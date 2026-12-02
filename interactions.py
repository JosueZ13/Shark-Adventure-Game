from random import shuffle
from Class import shark
import globalvars,Chapter1

def ch1_sea_turtle(player1):
    global sea_turtle_response
    global sea_turtle_name

#Sea turtles Dialogue
    responses = ["Hi,there's something very odd with the reef today",
                 "Ah a shark,please don't eat me",
                 "This reminds me of  a terrible accident that happened years ago",
                 "I'm too old for this",
                 "You look young and strong,you should find out what's happening",
                 "I heard you're trying to find out what happened. Hopefully this will help you"]
#Sea Turtle Names
    sea_turtle_name_choice = ["Jose","Jorge","Luis","Dexter","Shawn","Antonio"]
#Makes the name and dialogue random
    shuffle(sea_turtle_name_choice)
    shuffle(responses)
    while sea_turtle_name_choice:#Loop while there are still sea turtle names in the list
        # Pull the next random name and dialogue line from the lists
        sea_turtle_name = sea_turtle_name_choice.pop()
        sea_turtle_response = responses.pop()

        # Player inputs either if speak to turtles or quit
        speak = input("Press (Y or Q to quit) to speak with turtles: ")
        if speak.upper() == "Y":#Player chooses to speak with turtle
            print(f"[{sea_turtle_name}] | {sea_turtle_response}")#Prints turtle name and dialogue
            # Check if the turtle gave the specific clue dialogue
            if sea_turtle_response == "I heard you're trying to find out what happened. Hopefully this will help you":
                print(f"{sea_turtle_name} has given you a clue!")
                player1.add_inventory("Clue1")# Adds Clue1 item to the player's inventory
                globalvars.t()
                # Pause until the player presses a key, then return to Chapter 1's scene
                print(f"Your inventory is now {player1.inventory}")
                Continue = input("press any key to continue")
                if Continue is not None:
                    Chapter1.ch1_scene(player1)
        elif speak.upper() == "Q":# Exit back to Chapter 1's scene if the player presses Q
            Chapter1.ch1_scene(player1)
        else:
            print("Invalid Input")#Unexpected input
            ch1_sea_turtle(player1)




def main():
    player1 = shark()
    ch1_sea_turtle(player1)

if __name__ == "__main__":
    main()