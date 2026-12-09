import random

weather_conditions = ["sunny", "cold", "rain", "Snow"]

def generate_weather():
    # Randomly select a weather condition
    selected = random.choice(weather_conditions)
    print(f"The weather today is: {selected}")
    if selected == "sunny":
        print("it is sunny no umbrella nedeed")
    elif selected == "cold":
        print("It is chilly today make sure to wear a coat")
    elif selected == "rain":
        print("it is raining today make sure to bring an umbrella")
    elif selected == "Snow":
        print("it is snowing today bring a jacket, gloves and an umbrella")



def welcome():
    user_name = input("enter your name: ")
    print(f"Hello, {user_name}")

welcome()
welcome()




generate_weather()


# 1. Build the machine with two slots
def add_numbers(num1, num2):
    result = num1 + num2
    print(f"The answer is: {result}")

# 2. Ask the user for two numbers and turn them into actual numbers using int()
user_num1 = int(input("Enter your first number: "))
user_num2 = int(input("Enter your second number: "))

# 3. Drop what the user typed straight into the machine slots!
add_numbers(user_num1, user_num2)




#TUTORS WAY OF DOING THE CODE!!!!
def guessing_game():
    secret_number = random.randint(1, 10)
 
    # Ask the player to guess
    guess = int(input("Guess a number between 1 and 10: "))
 
    # Check whether the guess is correct
    if guess == secret_number:
        print("Correct!")
 
    # Check whether the guess is too high
    elif guess > secret_number:
        print("Too high!")
 
    # Otherwise, the guess must be too low
    else:
        print("Too low!")
 
    # Reveal the answer
    print(f"The number was {secret_number}.")
 
 
guessing_game()
 
 
# ============================================================
# NTRODUCING PARAMETERS
# ============================================================
 
def greet():
    print("Hello, Jim")
 
greet()
 
 
def greet_player(name):
    # The name parameter can be used inside the function
    print(f"Hello {name}")
 
 
greet_player("Jayla")
greet_player("Sam")
greet_player("Alex")
 

 
#=======================================#===
# CHALLENGE 1 - RANDOM WEATHER GENERATOR
# ==========================================
 
# Import the random module if you haven't already
 
 
# Create a list of 4 possible weather conditions
 
 
# Randomly select a weather condition
 
 
# Display the selected weather
 
 
# EXTENSION:
# Use if/elif/else to display different advice
# depending on the weather.
 
# ==========================================
# CHALLENGE 2 - PERSONALISED GREETING
# ==========================================
 
# Define a function called welcome()
 
# Ask the user for their name
 
# Print a personalised welcome message
 
# Call your function twice
 
 
# ==========================================
# CHALLENGE 3 - WEATHER FORECAST
# ==========================================
 
# Import the random module
 
# Define a function called weather_forecast()
 
# Create a list of weather conditions
 
# Randomly select the weather
 
# Use if/elif/else to display advice
 
# Call your function twice
 
 
# ==========================================
# CHALLENGE 4 - PERSONALISED CALCULATOR
# ==========================================
 
# Define a function called add_numbers()
# It should accept two parameters
 
# Add the numbers together
 
# Print the result
 
# Call the function three times
# using different numbers
 
 
# ==========================================
# CHALLENGE 5 - DICE BATTLE
# ==========================================
 
# Define a function called dice_battle()
 
# Generate a random dice roll for the player
 
# Generate a random dice roll for the computer
 
# Display both results
 
# Use if/elif/else to decide the winner
 
# Call the function
 
# EXTENSION:
# Add a player_name parameter
 
 
#==========================================
# CHALLENGE 1 - RANDOM WEATHER GENERATOR
# ==========================================
# Import the random module if you haven't already
# Create a list of 4 possible weather conditions
# Randomly select a weather condition
# Display the selected weather
# EXTENSION:
# Use if/elif/else to display different advice
# depending on the weather.
 
import random
weather_list = ["sunny", "windy", "hail", "raining"]
 
def randomize_weather():
    weather = random.choice(weather_list)
    print(f"Todays weather will be {weather}")
 
    if weather == "sunny":
        print("It will be sunny. Make sure to wear sunscreen")
    elif weather == "windy":
        print("High wind warning please take care")
    elif weather == "hail":
        print("It will be hailing bring an umbrella")
    elif weather == "raining":
        print("It will be raining heavily bring an umbrella")
randomize_weather()
 
  # ==========================================
# CHALLENGE 2 - PERSONALISED GREETING
# ==========================================
 
# Define a function called welcome()
# Ask the user for their name
# Print a personalised welcome message
# Call your function twice
 
def welcome():
    user_name = input("Enter your name: ")
    print(f"Hello, {user_name}")
 
welcome()
welcome()
 
 
# ==========================================
# CHALLENGE 3 - WEATHER FORECAST
# ==========================================
 
# Import the random module
# Define a function called weather_forecast()
# Create a list of weather conditions
# Randomly select the weather
# Use if/elif/else to display advice
# Call your function twice
 
import random
 
def weather_forecast():
    weather_list = ["sunny", "windy", "hail", "raining"]
    weather = random.choice(weather_list)
    print(f"Todays weather will be {weather}")
    if weather == "sunny":
        print("It will be sunny. Make sure to wear sunscreen")
    elif weather == "windy":
        print("High wind warning please take care")
    elif weather == "hail":
        print("It will be hailing bring an umbrella")
    elif weather == "raining":
        print("It will be raining heavily bring an umbrella")
 
 
weather_forecast()
weather_forecast()
 
# ==========================================
# CHALLENGE 4 - PERSONALISED CALCULATOR
# ==========================================
 
# Define a function called add_numbers()
# It should accept two parameters
# Add the numbers together
# Print the result
# Call the function three times
# using different numbers
 
def add_numbers(number1, number2):
    new_Number = number1 + number2
    print(new_Number)
 
add_numbers(2,7)
add_numbers(123,4)
add_numbers(7898, 1)
 
 
# ==========================================
# CHALLENGE 5 - DICE BATTLE
# ==========================================
 
# Define a function called dice_battle()
# Generate a random dice roll for the player
# Generate a random dice roll for the computer
# Display both results
# Use if/elif/else to decide the winner
# Call the function
 
# EXTENSION:
# Add a player_name parameter
import random
 
def dice_battle(player_name):
 
    player_roll = random.randint(1,6)
    cpu_roll = random.randint(1,6)
 
    print(f"{player_name} Rolled: {player_roll}")
    print(f"CPU Rolled: {cpu_roll}")
 
    if player_roll > cpu_roll:
        print(f"{player_name} Wins!!!!")
    elif player_roll < cpu_roll:
        print("CPU Wins!!!")
    else:
        print("Its a Draw")
 
 
player = input("Enter your name: ")
 
 
# dice_battle("Jim")
dice_battle(player)
 
 
 
 
 
import streamlit as st
 
 
st.title("Museum Exhibit")
st.header("🦖 Dinosaur Exhibit")
st.write("Explore fossils from millions of years ago.")
st.header("Art Gallery")
st.write("paintings in here")
st.divider()
 
st.sidebar.title("Museum Exhibit")
st.sidebar.header("🦖 Dinosaur Exhibit")
st.sidebar.write("Explore fossils from millions of years ago.")
 
art_tab, dinosaur_tab = st.tabs(["Art Gallery", "Dinosaur Exhibit"])
 
with art_tab:
    with st.expander("Paintings and sculptures", expanded=True):
        st.write("Welcome to the Art Gallery! Explore our collection of paintings and sculptures.")
 
 
art_column, dinosaur_column = st.columns(2)
 
with art_column:
    if st.button("Enter Art Gallery"):
        st.write("Welcome to the Art Gallery")
 
with dinosaur_column:
    if st.button("Enter Dinosaur Exhibit"):
        st.write("Welcome to the Dinosaur Exhibit")
 
