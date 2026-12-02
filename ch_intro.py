import globalvars


# --- Chapter 1 Narration ---
# Prints the opening intro of the game in the quiet reef
def ch1_intro():
    print("The reef was once full of life, but today the water was silent. You noticed something terrible had happened.")


# Prints the chapter 1 scene
def ch1_scene():
    print(f"\n{globalvars.player_name} you have discovered that fish have disappeared and strange marks leading toward deeper waters")


# --- Chapter 2 Narration ---
# Prints the opening intro of Chapter 2
def ch2_intro():
    print(f"\nThe deeper you {globalvars.player_name} swam, the colder the water became. Suddenly, a massive shadow appeared behind you.")


# Prints the Chapter 2 scene
def ch2_scene():
    print(f"\n{globalvars.player_name} you have encountered a larger, aggressive shark guarding a narrow underwater passage.")


# --- Chapter 3 Narration ---
# Prints the opening intro of chapter 3
def ch3_intro():
    print(f"\n{globalvars.player_name}, you have discovered an underwater city with a mysterious machine which is disturbing the ocean.")


# Prints the Chapter 3 scene
def ch3_scene():
    print(f"\n{globalvars.player_name} you have discovered an underwater city and found a mysterious machine that is disturbing the ocean.")


# --- Chapter 4 Narration ---
# Prints the opening intro of chapter 4
def ch4_intro():
    print("\nA deep rumble shook the ruins. You have finally understood why the sea creatures had fled their homes.")


# Prints the Chapter 4 scene
def ch4_scene():
    print("\nYou find a damaged machine that is releasing strange vibrations and attracting dangerous predators. He must stop it before the reef is destroyed.")


# --- Chapter 5 Narration ---
# Prints the opening scene of chapter 5
def ch5_intro():
    print("\nCongratulations The reef has been saved As the strange vibrations faded, sunlight returned to the ocean. For the first time in days, you heard the reef come alive again.")


# Prints ending 1 of the game (When the machine is destroyed by the keys)
def ch5_scene1():
    print(f"\n{globalvars.player_name} returns home and discovers the consequences of his decisions. The reef may be saved, or the danger may remain.")


# Prints ending 2 of the game (when the machine was only shut down via puzzles and turns back on)
def ch5_scene2():
    print(f"{globalvars.player_name} walks home but from the distance you can hear the machine is on again, you need to DESTROY IT")


def main():
    ch1_intro()


if __name__ == "__main__":
    main()

