# import streamlit as st
# import random

# st.title("Escape The Castle!")



# # 1. Initialize all session state variables at the very top
# if "name" not in st.session_state:
#     st.session_state.name = ""
# if "health" not in st.session_state:
#     st.session_state.health = 100
# if "inventory" not in st.session_state:
#     st.session_state.inventory = []
# if "scene" not in st.session_state:
#     st.session_state.scene = "start"
# if "result" not in st.session_state:
#     st.session_state.result = ""



# # Show player info if they have started
# if st.session_state.name:
#     st.write(f"Player: {st.session_state.name} | Health: {st.session_state.health} | Inventory: {st.session_state.inventory}")

# # 2. SCENE: START
# if st.session_state.scene == "start":
#     st.subheader("Create your Character:")
#     entered_name = st.text_input("What is your name?")
#     if st.button("Start Adventure"):
#         if entered_name.strip():
#             st.session_state.name = entered_name.strip()
#             st.session_state.scene = "cell"
#             st.session_state.result = ""
#             st.rerun()
#         else:
#             st.warning("Please enter your name first")



# # 3. SCENE: CELL
# elif st.session_state.scene == "cell":
#     st.subheader("The Cell")
#     st.write("You wake up in a dark castle cell.")
#     st.write("You can see a door, a window and an old bed.")

#     if st.button("Investigate the Door"):
#         st.session_state.result = "The Door is locked. You need a Key"
#     if st.button("Investigate the Window"):
#         st.session_state.result = "The window is too small to escape through."
#     if st.button("Investigate the Bed"):
#         if "Iron Key" not in st.session_state.inventory:
#             st.session_state.inventory.append("Iron Key")
#             st.session_state.result = "You found an Iron Key!"
#             st.rerun()
#         else:
#             st.session_state.result = "There is nothing else under the bed"
 
#     if st.session_state.result:
#         st.info(st.session_state.result)

#     if "Iron Key" in st.session_state.inventory:
#         if st.button("Unlock the door and continue"):
#             st.session_state.scene = "corridor"
#             st.session_state.result = ""
#             st.rerun()



# # 4. SCENE: CORRIDOR
# elif st.session_state.scene == "corridor":
#     st.subheader("The Corridor")
#     st.write("You enter a long, dark corridor.")
#     st.write("You notice an old wooden cabinet.")
 
#     if st.button("Open the cabinet"):
#         if "Rusty Dagger" not in st.session_state.inventory:
#             st.session_state.inventory.append("Rusty Dagger")
#             st.session_state.result = "You found a Rusty Dagger!"
#             st.rerun()
#         else:
#             st.session_state.result = "The Cabinet is Empty"
#     if st.button("Leave the cabinet"):
#         st.session_state.result = "You decide to leave the cabinet alone!"
 
#     if st.session_state.result:
#         st.info(st.session_state.result)


#     # Button to move forward into the monster encounter
#     if st.button("Walk deeper into the corridor"):
#         st.session_state.scene = "fight"
#         st.session_state.result = ""
#         st.rerun()



# # 5. SCENE: FIGHT (Monster Encounter)
# elif st.session_state.scene == "fight":
#     st.subheader("Monster Encounter!")
    
#     if "chosen_creature" not in st.session_state:
#         creature_list = ["spider", "goblin", "ghost", "dragon", "elf", "snake"]
#         st.session_state.chosen_creature = random.choice(creature_list)

#     st.write(f"A wild {st.session_state.chosen_creature} appears!")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         fight_clicked = st.button("Fight")
#     with col2:
#         run_clicked = st.button("Run")

#     if fight_clicked:
#         if "Rusty Dagger" in st.session_state.inventory:
#             if st.session_state.chosen_creature == "spider":
#                 st.session_state.result = "The spider lunges at your boots, but you bring your heel down hard and crush it instantly!"
#             elif st.session_state.chosen_creature == "goblin":
#                 st.session_state.result = "You fight the goblin and win, but take 5 damage!"
#                 st.session_state.health -= 5
#             else:
#                 st.session_state.result = f"You fought off the {st.session_state.chosen_creature}!"
#         else:
#             st.session_state.result = "You fight with bare hands and get overwhelmed, taking 20 damage!"
#             st.session_state.health -= 20
#         st.rerun()

#     elif run_clicked:
#         st.session_state.result = "You turn around and sprint away safely back into the corridor!"
#         st.rerun()

        
#     # Display the result message if there is one
#     if st.session_state.result:
#         st.info(st.session_state.result)
        
#         # Button to move forward to the library after the encounter
#         if st.button("Continue deeper into the castle"):
#             st.session_state.scene = "library"
#             st.session_state.result = ""
#             st.rerun()




# # 6. SCENE: LIBRARY
# elif st.session_state.scene == "library":
#     st.subheader("The Library")
#     st.write("As you go deeper into the castle you step into a massive, dusty library.")
#     st.write("You see: a restricted section, a desk with a box sat on top of it, and a ladder leading up to a loft.")

#     if st.button("Investigate Restricted Section"):
#         st.session_state.result = "You walk toward the restricted section and all you see are dusty old books."

#     if st.button("Investigate Desk"):
#         if "Note" not in st.session_state.inventory:
#             st.session_state.inventory.append("Note")
#             st.session_state.result = "You open the mysterious box and find a note: [Welcome traveler! The word is DRAGON]"
#             st.rerun()
#         else:
#             st.session_state.result = "You already checked the desk. The box is empty."

#     if st.button("Investigate Loft"):
#         st.session_state.result = "You climb the ladder and enter the loft, but you see nothing but cobwebs."

#     # Display library result (ONLY ONCE!)
#     if st.session_state.result:
#         st.info(st.session_state.result)

#     # Button to leave the library once you have the Note
#     if "Note" in st.session_state.inventory:
#         if st.button("Approach the Castle Gates"):
#             st.session_state.scene = "Castle Gates"
#             st.session_state.result = ""
#             st.rerun()




# # 7. SCENE: CASTLE GATES
# elif st.session_state.scene == "Castle Gates":
#     st.subheader("Castle Gates")
#     st.write("As you leave the library and continue forward you see GIANT castle gate doors and what seems to be a friendly elf.")
#     st.write("Mae govannen, eledh mellon, i vellon nâ hon i gelair an sí")
#     st.write(f"Oh sorry, I forgot you don't speak elvish: Congratulations {st.session_state.name}, you have made it to the final challenge! For me to let you go through these castle doors, I require a password.")

#     # Everything below here MUST be indented 4 spaces so it stays inside Castle Gates!
#     password = st.text_input("Enter the password:").lower().strip()
#     if st.button("Speak Password"):
#         if password == "dragon":
#             st.session_state.result = "Congratulations! Correct password, you may pass through the castle gates. YOU WIN!!!!!"
#             st.balloons()
#         else:
#             st.session_state.result = "Wrong password, please try again."

#     if st.session_state.result:
#         if "YOU WIN" in st.session_state.result:
#             st.success(st.session_state.result)
#         else:
#             st.error(st.session_state.result)















# import streamlit as st

# st.set_page_config(page_title="City Museum", page_icon="🏛️", layout="centered")

# # One title and one emoji
# st.title("Welcome to the City Museum 🏛️")

# # First heading and short description
# st.header("The Ice Age Hall")
# st.write("Step back into the frozen tundra and come face-to-face with giant woolly mammoths, saber-toothed cats, and ancient glaciers.")

# # Divider
# st.divider()

# # Second heading and short description
# st.header("The Dinosaur Wing")
# st.write("Walk beneath towering fossil skeletons of the mighty Tyrannosaurus Rex, Triceratops, and Velociraptor from millions of years ago.")

# # Two buttons for choosing between two rooms in two columns
# col1, col2 = st.columns(2)

# with col1:
#     if st.button("Enter Ice Age Room"):
#         st.info("You step into the chilly Ice Age Hall!")

# with col2:
#     if st.button("Enter Dinosaur Room"):
#         st.info("You walk into the massive Dinosaur Wing!")



# import streamlit as st

# # 1. Change the rooms list to 'reception' and 'workshop'
# if "rooms" not in st.session_state:
#     st.session_state.rooms = ["reception", "workshop"]

# if "room_number" not in st.session_state:
#     st.session_state.room_number = 0

# current_room = st.session_state.rooms[st.session_state.room_number]

# st.title("Museum Tour")
# st.write(f"Current room: {current_room}")

# # 2. Check for 'reception' and add descriptions
# if current_room == "reception":
#     st.write("Welcome to the museum reception! Grab a map at the front desk before heading inside.")
#     if st.button("Continue to Workshop"):
#         st.session_state.room_number += 1
#         st.rerun()
# else:
#     st.write("You have arrived at the workshop, where tools, clay, and half-finished sculptures cover the tables.")









# import streamlit as st
 
# if "action_complete" not in st.session_state:
#     st.session_state.action_complete = False
 
# if "result_message" not in st.session_state:
#     st.session_state.result_message = ""
 
# st.title("The Treasure Chest ")
 
# #Same as if st.session_state.action_complete == False:
# if not st.session_state.action_complete:
#     if st.button("Open the box"):
#         st.session_state.result_message = "You found a golden coin!"
#         st.session_state.action_complete = True
#         st.rerun()
# else:
#     st.success(st.session_state.result_message)
#     if st.button("Try Again"):
#         st.session_state.action_complete = False
#         st.session_state.result_message = ""
#         st.rerun()
 

 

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



import streamlit as st

tab1, tab2, tab3 = st.tabs(["🐱 Cats", "🐶 Dogs", "🐦 Birds"])

with tab1:
  st.write("Cats like naps.")

with tab2:
  st.write("Dogs like walks and treats.")

with tab3:
  st.write("Birds like singing.")




#=================
#Research into the following Streamlit Functions
#How do they work?
#What do they look like then running your code
import streamlit as st
 
#====================================================================
#SideBar
 
st.sidebar.header("Fruit")
option = st.sidebar.selectbox("Pick one", ["Apple", "Banana", "Coconut"])
st.write(f"You picked: {option}")
 
# SideBar alternative
with st.sidebar:
    st.header("Fruit")
    option = st.selectbox("Pick one", ["Apple", "Banana", "Coconut"])
 
st.write(f"You picked: {option}")
 
#====================================================================
#Tabs
 
tab1, tab2, tab3 = st.tabs(["🐱 Cats", "🐶 Dogs", "🐦 Birds"])
 
with tab1:
  st.write("Cats like naps.")
 
with tab2:
  st.write("Dogs like walks and treats.")
 
with tab3:
  st.write("Birds like singing.")
 
#====================================================================
# st.expander()
 
art_tab, dinosaur_tab = st.tabs(["Art Gallery", "Dinosaur Exhibit"])
 
with art_tab:
    with st.expander("Paintings and sculptures",):
        st.write("We have a lot of paintings and sculptures in our museuem ranging from 1600's")
 
#====================================================================
# st.container()    
import numpy as np
 
with st.container():
    st.write("❤️‍🩹 Your Health")
    st.line_chart(np.random.randn(100, 1))
 
 
 
# st.selectbox()    
 
option = st.selectbox("Pick one", ["Red", "Blue", "Green"],
                      index=None,
                      placeholder="Please choose a colour")
 
if option:
    st.write(f"You Chose: {option}")
 
 
 
#====================================================================
#METRIC
# st.metric()
 
st.title("Welcome Player")
 
playerHealth = 70
maxHealth = 100
st.metric("Player Health", 100)
 
st.metric( label= "Wind power", value = "50 MPH", delta="/20" )
st.metric( label= "Wind power", value = "50 MPH", delta="20" )
 
st.metric(label="Gold", value="83 Coins", icon="🪎")