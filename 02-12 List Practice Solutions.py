#================================================================================
# EXERCISE 1
#================================================================================
# Create a list of 5 animals
# Remove an animal from the list.
# Then print the updated list.

# Challenge: Ask the user which animal they want to remove.
#Animal List
#INDEX      0       1       2       3           4
animals = ["Dog", "Cat", "Goose", "Horse", "Giraffe"]
print(f"Here is your list of animals : \n {animals}")

animals.remove("Cat")
#animals.pop(1)
print("Removed Cat from animal list")
choice = input("What animal would you like to remove: ").capitalize()

if choice in animals:
    animals.remove(choice)
    print(f"You removed {choice}")

print(f"Here is your NEW list of animals : \n {animals}")



#================================================================================
# Exercise 2:
#================================================================================
# Create a list containing 5 films.
# Ask the user to enter a number between 1 and 5.
# Display the film in that position.

#Index      0           1          2             3          4
films = ["Toy Story","Shrek", "Spider-man", "Wicked", "Project Hail Mary"]

choice = int(input("Choose a number between 1 and 5: "))
print(f"You choce the film {films[choice - 1]}")



#================================================================================
# Exercise 3: 
#================================================================================

 
# Replace "Fortnite" with another game.
# Print the updated list.
# Challenge: Ask the user which game they would like to add as the replacement.
 
games = ["Minecraft", "Fortnite", "Roblox"]
print(f"Original games list: {games}")
# games[1] = "Dark Souls"
newGame = input("What game would you like to replace Fortnite with: ")

games[1] = newGame

print(f"\nUpdated games list: {games}")

#================================================================================
# Exercise 4: 
#================================================================================


# Create a list of ten colours:
# Print:
# The first colour
# The third colour
# The last colour

# Challenge: Can you print the second-to-last colour without knowing how long the list is 
# HINT: research negative index

colours = ["red", "blue", "green", "yellow", "purple", "pink","light-blue", "dark-blue", "light-green", "dark-green"]
print(colours)

print(f"\nThe First Colour is : {colours[0]}")
print(f"\nThe Third Colour is : {colours[2]}")
print(f"\nThe Last Colour is : {colours[-1]}")


print(f"\nThe Second-to-last Colour is : {colours[-2]}")


