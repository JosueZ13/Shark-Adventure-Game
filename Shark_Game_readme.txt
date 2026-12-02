SHARK ADVENTURE GAME
Technical Documentation
=======================

1. WHERE THE CODE IS HOSTED
---------------------------
The project is intended to be hosted on GitHub. The repository contains
all Python source files and this technical documentation.

GitHub repository: [INSERT YOUR GITHUB REPOSITORY URL HERE]

2. EXTERNAL SERVICES
--------------------
The game is designed to run locally in a Python console. No external
services, databases, or APIs are expected to be required. GitHub is used
to host and distribute the source code.

3. LANGUAGES AND TECHNOLOGIES
-----------------------------
- Python: Main programming language.
- PyCharm: Development environment used to create and test the game.
- random: Generates random attacks, choices, and puzzle outcomes.
- time: Adds delays and countdowns during gameplay.
- GitHub: Hosts the project source code.

4. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
------------------------------------------------
- Python 3.10 or newer (the game uses match/case statements).
- A computer capable of running Python and a terminal.
- Windows, macOS, or Linux with a compatible Python installation.
- PyCharm, Visual Studio Code, or a standard command prompt or terminal.

No third-party Python packages are expected to be required.

5. CODING AND NAMING CONVENTIONS
--------------------------------
Functions and variables generally use lowercase names with underscores,
such as ch2_fight, final_boss, and player_name. Chapter-specific functions
use prefixes such as ch1_ and ch2_ to identify their chapter. Chapter
files use names such as Chapter1.py and Chapter2.py. Class names in the
existing project include shark, big_shark, and boss_shark. Indentation
is used to organize Python code into functions, classes, and statements.

6. HOW TO RUN, BUILD, AND DEPLOY THE PROGRAM
-------------------------------------------
1. Open the project's GitHub repository.
2. Select Code and then Download ZIP.
3. Extract the downloaded folder.
4. Make sure Python 3.10 or newer is installed.
5. Open the extracted project folder in PyCharm or a terminal.
6. Keep all required Python files together so imports work correctly.
7. Run the main_game.py file using Python.

Terminal command:
    python main_game.py

If necessary, use python3 main_game.py on macOS or Linux, or
py main_game.py on Windows.

Python runs the source code directly, so no separate build or compilation
step is required. To distribute the game, upload the source files and
readme.txt to GitHub.

Troubleshooting:
- If Python is not recognized, check the Python installation and PATH.
- If a module cannot be found, check that all project files are present
  and that their names match the import statements.
- If PyCharm reports a missing interpreter, select a valid local Python
  interpreter in the project settings.
- If match/case causes a syntax error, check the Python version.

7. OVERVIEW OF THE ARCHITECTURE
-------------------------------
Shark Adventure Game is a console-based adventure in which the player
controls a shark, explores different areas, fights enemies, collects
clues, and solves puzzles. The project uses separate Python modules to
organize its chapters and supporting functionality.

Module overview:
- main_game.py: Main entry point and game initialization.
- Chapter1.py: First chapter and introductory gameplay.
- Chapter2.py: Second chapter and encounters with an enemy shark.
- Chapter3.py: Exploration of ruins and progression toward Chapter 4.
- Chapter4.py: Machine, clue, combat, and puzzle challenges.
- Chapter5.py: Final chapter and conclusion of the adventure.
- Class.py: Defines shark-related classes and their behavior.
- globalvars.py: Stores shared game information and progress flags.
- miniGame.py: Contains mini-games and combat-related functions.
- scene.py: Displays choices and controls chapter navigation.
- interactions.py: Handles interactions within the adventure.
- ch_intro.py: Contains introductory content for the game or chapters.

Object-oriented programming:
The game uses a shark object to represent the player. The object stores
information such as health and inventory. Methods such as damage(),
cure(), and add_inventory() allow the game to update the player's state.
Enemy shark objects are used during combat encounters.

Functions and arguments:
Functions separate gameplay into smaller tasks. For example, functions
such as ch2_fight(player1) and final_boss(player1) receive the player
object as an argument. Passing the same object between functions allows
health and inventory to be maintained as the player moves through chapters.

Global variables:
The globalvars.py module stores shared information such as the player's
name, required clues, enemy defeat counts, and puzzle progress. These
variables help control which events are available during the adventure.

Game flow:
The main program initializes the game and player. Chapter modules and
scene functions present choices, call gameplay functions, and move the
player through the story based on their actions and progress.

8. HOW TO START THE GAME
------------------------
Open main_game.py in PyCharm and click Run, or open a terminal in the
project folder and enter:

    python main_game.py

Follow the instructions displayed in the console. Enter the requested
information and select the available options to progress through the
adventure. The player can explore, participate in combat, collect items,
and solve puzzles as the story progresses.
