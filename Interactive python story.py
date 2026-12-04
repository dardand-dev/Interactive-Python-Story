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
has_key = False
inventory = []



def introduction():
    # Display the character profile
    print(f"\n=== YOUR CHARACTER ===")
    print(f"Name: {playerName}")
    print(f"Class: {characterClass}")
    print(f"Age: {age}")
    print(f"Health: {health}")
    print(f"Starting Gold: {gold}")
    print(f"Has a key?: {has_key}")

    # Begin the story
    print(f"\n{playerName}, you wake up in a dark castle.")
    print("You hear footsteps approaching...")
    print("Your adventure is about to begin!")
    print("\nGreetings, adventurer! You find yourself in a dimly lit castle. The air is damp and the walls are cold to the touch. You can hear distant echoes of footsteps, but you can't see anyone around.")

introduction()



# ESCAPE THE CASTLE - SCENE 1: THE CELL
# ==========================================

# Introduce the scene to the player
def cell():

    print("\nYou wake up in a dark castle cell.")
    print("You can see a door, a window and an old bed.")

    has_key = False
   
    while has_key == False:
        choice = input("\nInvestigate the door, window or bed? ").lower()
 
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

def corridor():
 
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

corridor()



import random

def encounter():  # Saves this monster fight so I can reuse it anytime without copying code

    global health
    creature_list = ["spider", "goblin", "ghost", "dragon", "elf", "snake"]
    chosen_creature = random.choice(creature_list)
    
    print(f"\nA wild {chosen_creature} appears!")

    action = input("Do you want to [fight] or [run]? ").lower()

    if action == "fight":
        if "Rusty Dagger" in inventory:
            if chosen_creature == "spider":
                print("The spider lunges at your boots, but you react quickly—bringing your heel down hard and crushing it instantly before it can bite!")
                print(f"You took 0 health, you still have {health} remaining!")

            elif chosen_creature == "goblin":
                print("You lunge forward with your rusty dagger, clashing with the goblin. He is fast, small, and nimble, darting around your strikes—but after a tough battle, you finally manage to defeat him!")
                health = health - 5  # Subtracts 5 from total health
                print(f"You took 5 damage! You have {health} health remaining.")
            
            elif chosen_creature == "ghost":
                print("You swing your rusty dagger straight through the ghost, but your blade slices through thin air! It lets out an eerie wail and floats away through the wall—leaving you completely unharmed, though slightly spooked.")
                print(f"You took 0 damage! You still have {health} health remaining.")

            elif chosen_creature == "dragon":
                print("A massive red dragon unleashes a wave of searing heat! You manage to land a quick strike, but the intense fire blasts you back before it takes flight.")
                health = health - 30  # Dragons hit hard!
                print(f"You took 30 damage! You have {health} health remaining.")

            elif chosen_creature == "elf":
                print("You try to engage the nimble woodland elf, but they effortlessly parry your rusty blade and sweep your legs into the dirt before vanishing into the trees.")
                health = health - 10
                print(f"You took 10 damage! You have {health} health remaining.")

            elif chosen_creature == "snake":
                print("A venomous snake strikes suddenly from the tall grass, sinking its fangs into your ankle before slithering away into the brush!")
                health = health - 15
                print(f"You took 15 damage! You have {health} health remaining.")

        else:
            print(f"You try to fight the {chosen_creature} with your bare hands, but without a weapon you get overwhelmed!")
            health = health - 20
            print(f"You took 20 damage! You have {health} health remaining.")

    # Checks for run so typos don't accidentally trigger it
    elif action == "run":
        print("You turn around and sprint away safely into the safety of the corridor!")

# This basically runs the function 
encounter()



def library():

    print("As you go deeper into the castle You step into a massive, dusty library. ")
    print("You see: restricted section, A desk with a box sat on top of it, and a ladder leading up to a loft")

    clue = False
    while clue == False:
        choice = input("Where do you look? (restricted / desk / loft): ").lower()
        
        if choice == "restricted":
            print("You walk toward the restricted section and all you see are dusty old books.")
        elif choice == "desk":
            print("You open the mysterious box and you find a clue: [Welcome traveler you have found a note! You closely examine the note and all you see is the word [DRAGON]")
            inventory.append("Note")
            print("you pick up the note!")
            print(f"\nYour inventory: {inventory}")
            clue = True
        elif choice == "loft":
            print("You climb the ladder and enter the loft, you see nothing but cobwebs")
        else:
            print("Please type restricted, desk, or loft.")
library()




def castle_gate():
    print(f"\nAs you leave the library and continue forward you see GIANT castle gate doors and what seems to be a friendly elf.")
    print("Mae govannen, eledh mellon, i vellon nâ hon i gelair an sí.")
    print(f"Oh sorry, I forgot you don't speak elvish: Congratulations {playerName}, you have made it to the final challenge! For me to let you go through these castle doors, I require a password.")
    
    # This loop keeps running until the player types the correct password
    while True:
        guess = input("Enter the password: ").lower()
        
        if guess == "dragon":
            print("\nThe elf smiles and steps aside.")
            print("The heavy castle doors slowly swing open.")
            print("\nCongratulations! You have successfully escaped the castle!")
            break # The 'break' command is like shouting "STOP!" to the infinite loop. 
                # Once we get the password right, break stops the repeating loop right 
                # there so Python doesn't ask for the password forever, and lets the 
                # game finish.
        else:
            print("The elf shakes his head. 'That is not the correct password! Try again.'")

castle_gate()


def play_game():
    introduction() #Intro
    cell() # Cell scene
    corridor() # Corridor scene
    encounter() # Encounter Monster
    library() # Library scene
    castle_gate() #final castle gate room










