# Welcome the player
print("=== ESCAPE THE CASTLE ===")
print("Welcome, adventurer!")
 
# Get information from the player
playerName = input("What is your name? ")
characterClass = input("What type of adventurer are you? ")
age = int(input("How old is your character? "))
 
# Set starting values
health = 100
gold = 20
haskey = False
inventory = []

# Display the character profile
print(f"\n=== YOUR CHARACTER ===")
print(f"Name: {playerName}")
print(f"Class: {characterClass}")
print(f"Age: {age}")
print(f"Health: {health}")
print(f"Starting Gold: {gold}")
print(f"Has a key?: {haskey}")

# Begin the story
print(f"\n{playerName}, you wake up in a dark castle.")
print("You hear footsteps approaching...")
print("Your adventure is about to begin!")
print("\nGreetings, adventurer! You find yourself in a dimly lit castle. The air is damp and the walls are cold to the touch. You can hear distant echoes of footsteps, but you can't see anyone around.")



# ESCAPE THE CASTLE - SCENE 1: THE CELL
# ==========================================

# Introduce the scene to the player
def cell():
    print("\nYou wake up in a dark castle cell.")
    print("You can see a door, a window and an old bed.")

    has_key = False
   
    while has_key == False:
        choice = input("\nInvestigate the door, window or bed?").lower()
 
        if choice == "door":
            print("You walk towards the door.")
            print("You try the handle, but it is locked.")
 
        elif  choice == "window":
            print("You look through the window.")
            print("It is too small to escape through")
 
        elif choice == "bed":
            print("You look underneath the bed.")
            print("You find a small Iron Key")
            inventory.append("Iron Key")
            has_key = True
        else:
            print("You decide not to investigate anything")

cell()



# ESCAPE THE CASTLE - SCENE 2: THE CORRIDOR
# ==========================================


 
# Introduce the scene
print("You enter a long, dark corridor.")
print("You notice an old wooden cabinet.")

choice = input("Do you want to open the cabinet? (yes/no): ").lower()
if choice == "yes":
    print("You open the cabinet")
    print("inside you find a Rusty Dagger")
    inventory.append("Rusty Dagger") #Append is needed to add the dagger to the inventory list if you have to many lines of code you can use the append function to add items to the list without having to rewrite the whole list.
    print("you pick up the dagger")

else:
    print("You leave the cabinet alone")
print(f"\nYour inventory: {inventory}")

if "Rusty Dagger" in inventory:
    print("You have a weapon to defend yourself with.")
else:
    print("You dont have weapon yet.")




