import globalvars


# Player character class representing the main shark
class shark:
    # Initialize player name, color, empty inventory, and starting health (100)
    def __init__(self):
        self.name = globalvars.player_name
        self.color = globalvars.shark_color
        self.inventory = []
        self.health = 100

    # Add an item (clue or weapon) to the player's inventory
    def add_inventory(self, inventory):
        self.inventory.append(inventory)
        return inventory

    # Remove an item from the player's inventory
    def remove_inventory(self, inventory):
        self.inventory.remove(inventory)
        return inventory

    # Return the player's current inventory list
    def get_inventory(self):
        return self.inventory

    # Restore health to the player by the given amount
    def cure(self, cure):
        self.health += cure
        return self.health

    # Reduce the player's health by the given damage amount
    def damage(self, damage):
        self.health -= damage
        return self.health

    # Return the player's current health value
    def get_health(self):
        return self.health

    # Print a formatted summary of the player's current stats and inventory
    def attributes(self):
        print("===Attributes===")
        print(f"Shark_Name:{self.name}\nShark_Color:{self.color}\nHealth:{self.health}\nInventory{self.inventory}")


# Create the default player instance
player1 = shark()


# Enemy class for the aggressive shark encountered in Chapter 2
class evil_shark:
    # Initialize the enemy shark's health, move pool, and presence/alive flags
    def __init__(self):
        self.health = 100
        self.attacks = ["Bite", "Dash", "Ambush"]
        self.is_present = True
        self.alive = True

    # Reduce the shark's health by 20 when hit
    def damage(self, damage):
        self.health -= 20

    # Mark the shark as defeated/dead
    def death(self):
        self.alive = False
        return self.health

    # Return the list of possible attack moves
    def attacks(self):
        return self.attacks

    # Mark the shark as no longer blocking the path
    def shark_gone(self):
        self.is_present = False

    # Reset the shark's presence so it blocks the path again
    def shark_return(self):
        self.is_present = True


# Create the Chapter 2 enemy shark instance
big_shark = evil_shark()


# Boss enemy class for the guarding predators in Chapter 4
class final_shark:
    # Initialize boss health at 0 (charged before battle), attack moves, and presence flag
    def __init__(self):
        self.health = 0
        self.attacks = ["Bite", "Dash", "Ambush"]
        self.is_present = True

    # Reduce boss health by the exact damage dealt (20 normal, 100 with Sword)
    def damage(self, damage):
        self.health -= damage

    # Return the list of possible boss attack moves
    def attacks(self):
        return self.attacks

    # Mark the boss shark as gone
    def shark_gone(self):
        self.is_present = False

    # Add health to the boss shark before a battle starts
    def charge_health(self, health):
        self.health += health


# Create the three boss sharks for Chapter 4
boss_shark = final_shark()
boss_shark2 = final_shark()
boss_shark3 = final_shark()


# Tracks which ending condition the player unlocked in Chapter 4
class prob_endings():
    # Sets both ending flags to False
    def __init__(self):
        self.ending1 = False
        self.ending2 = False

# Create the global endings tracker instance
endings = prob_endings()




