# Comparisons and conditionals

number = int(input("Guess the correct number between 1 and 10: "))
 
correctNumber = 4
 
if number == correctNumber:
    print("Well done you guessed correctly")
elif number == 5:
    print("Ooooh Very Close")
else:
    print("Incorrect Guess")



#FIZZBUZZ
#Any number divisble by 3 should output Fizz
#Any number divisble by 5 should output Buzz
#if both write FIZZBUZZ
#if neither print the inputted number
 
newNumber = int(input("Enter a Number: "))
 
if  newNumber % 3 == 0 and newNumber % 5 == 0:
    print("FizzBuzz")
elif newNumber % 5 == 0:
    print("Buzz")
elif newNumber % 3 == 0:
    print("Fizz")
else:
    print(newNumber)



# CINEMA TICKETS
# Learning about AND and OR
 
age = 17
has_ticket = True
is_student = False
 
# AND - Both conditions must be True
# You must be at least 18 AND have a ticket
# to watch an age-restricted film.
 
if age >= 18 and has_ticket:
    print("You can watch the film!")
else:
    print("Sorry, you cannot watch this film.")
 
 
# OR - At least one condition must be True
# Students OR people under 18 get a discount.
 
if is_student or age < 18:
    print("You qualify for a discount!")
else:
    print("You must pay full price.")



#Lists
# Create a shopping list
#Appened and pop are called methoods.
item = "bannana"
 
shopping_list = ["milk", "apple", "bread", item]
 
print(shopping_list)
 
#add another item to the end of list
shopping_list.append("eggs")
 
print(shopping_list)
 
if "bread" in shopping_list:
    print("Bread is on your shopping list")
else:
    print("You need to add Bread to your list")
 
shopping_list.remove("milk")
 
print("milk removed")
 
 
print(shopping_list)
 
 
shopping_list.pop()
 
print(shopping_list)


#checks if 5 is greater than 3
print(5 > 3)  # True
 
#checks if 5 is less than 3
print(5 < 3)  # False
 
#checks if 5 is equal to 3
print(5 == 3)  # False
 
#checks if 5 is NOT equal to 3
print(5 != 3)  # True
 
#checks if 5 is greater than OR Equal to 3
print(5 >= 3)  # True
 
print(5 <= 3)  # False
 
 
 
input
 
variable
 
input int ("please give me a number: !")
 
im getting a few erros
 
can you use or?
 
number = int(input("Guess the correct number between 1 and 10: "))
 
correctNumber = 4
 
if number == correctNumber:
    print("Well done you guessed correctly")
elif number == 5:
    print("Ooooh Very Close")
else:
    print("Incorrect Guess")
 
 
 
 
the elif was indented i saw
 
#FIZZBUZZ
#Any number divisble by 3 should output Fizz
#Any number divisble by 5 should output Buzz
#if both write FIZZBUZZ
#if neither print the inputted number
 
newNumber = int(input("Enter a Number: "))
 
if  newNumber % 3 == 0 and newNumber % 5 == 0:
    print("FizzBuzz")
elif newNumber % 5 == 0:
    print("Buzz")
elif newNumber % 3 == 0:
    print("Fizz")
else:
    print(newNumber)
 
 
 
yes
 
# CINEMA TICKETS
# Learning about AND and OR
 
age = 17
has_ticket = True
is_student = False
 
# AND - Both conditions must be True
# You must be at least 18 AND have a ticket
# to watch an age-restricted film.
 
if age >= 18 and has_ticket:
    print("You can watch the film!")
else:
    print("Sorry, you cannot watch this film.")
 
 
# OR - At least one condition must be True
# Students OR people under 18 get a discount.
 
if is_student or age < 18:
    print("You qualify for a discount!")
else:
    print("You must pay full price.")
 
 
 
bread
 
#Lists
# Create a shopping list
item = "bannana"
 
shopping_list = ["milk", "apple", "bread", item]
 
print(shopping_list)
 
#add another item to the end of list
shopping_list.append("eggs")
 
print(shopping_list)
 
if "bread" in shopping_list:
    print("Bread is on your shopping list")
else:
    print("You need to add Bread to your list")
 
shopping_list.remove("milk")
 
print("milk removed")
 
 
print(shopping_list)
 
 
shopping_list.pop()
 
print(shopping_list)
 
health = 90


#Orginal
if health >= 20:
    print("You are badly injured!")
elif health >= 50:
    print("You are slightly injured.")
elif health >= 80:
    print("You are in excellent health!")
else:
    print("You are too weak to continue.")


#Corrected
if health >= 80:
    print("You are in excellent health!")
elif health >= 50:
    print("You are slightly injured.")
elif health >= 20:
    print("You are badly injured!")
else:
    print("You are too weak to continue.")
 
 
 





 
 
 


