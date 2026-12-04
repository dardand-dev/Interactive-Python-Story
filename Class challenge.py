# Animal_list = ["dog", "cat", "rabbit", "fish", "bird"]
# print(f"Current animal list: {Animal_list}")
# Remove_Animal = input("Which animal would you like to remove from the list? ").lower()
# if Remove_Animal in Animal_list:
#     Animal_list.remove(Remove_Animal)
#     print(f"{Remove_Animal} has been removed from the list.")
# else:
#     print(f"{Remove_Animal} is not in the list.")
# print(f"Updated animal list: {Animal_list}")


# # challenge 2:

# films = ["harry potter", "up", "the lion king", "frozen", "the matrix"]
# print(f"Current film list: {films}")
# input_number = int(input("Enter a number between 1 and 5 to select a film: "))
# if input_number == 1:
#     print("harry potter")
# elif input_number == 2:
#     print("up")
# elif input_number == 3:
#     print("the lion king")
# elif input_number == 4:
#     print("frozen")
# elif input_number == 5:
#     print("the matrix")
# else:
#     print("Invalid input. Please enter a number between 1 and 5.")




import random 

secret_number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

while guess != secret_number:
    print("incorrect, please guess again")
    guess = int(input("Guess a number between 1 and 10: "))

else:
    print("Congratulations! You guessed correctly!")

    