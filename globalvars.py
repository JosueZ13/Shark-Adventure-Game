import time
player_name = ""
shark_color = ""

# List of all clues required to disable the machine in Chapter 4 (Ending 1)
required_clues = ["Clue1", "Clue2", "Clue3"]

# Tracks how many guarding sharks have been defeated in Chapter 4 (out of 3)
shark_defeat = 0
# Flag indicating whether the guarding sharks are still present
shark_present = True

# Automatically mark the sharks as gone once 3 have been defeated
if shark_defeat == 3:
    shark_present = False

# Flags tracking which Chapter 4 machine puzzles remain unsolved
puzzle1_active = True
puzzle2_active = True
puzzle3_active = True


# Pauses program execution for 1.2 seconds to pace dialogue and scene transitions
def t():
    for x in range(0, 1):
        time.sleep(1.2)


# Test the delay function if this module is run directly
if __name__ == "__main__":
    t()







