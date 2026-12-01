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
hasKey = False
 
# Display the character profile
print(f"\n=== YOUR CHARACTER ===")
print(f"Name: {playerName}")
print(f"Class: {characterClass}")
print(f"Age: {age}")
print(f"Health: {health}")
print(f"Starting Gold: {gold}")
print(f"Has a key?: {hasKey}")
 
# Begin the story
print(f"\n{playerName}, you wake up in a dark castle.")
print("You hear footsteps approaching...")
print("Your adventure is about to begin!")
