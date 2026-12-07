#

# #if "moonstar" not in st.session_state:
#     #st.session_state.moonstar = []

# #if "message" not in st.session_state:
#     #st.session_state.message = "Please select"

# #if st.button("Star"):
#     #if "Star" not in st.session_state.moonstar:
#         #st.session_state.moonstar.append("Star")
#         #st.session_state.message = "You have collected a Star"
#     #else:
#         #st.session_state.message = "You already have a Star"

# #if st.button("Moon"):
#     #if "Moon" not in st.session_state.moonstar:
#         st.session_state.moonstar.append("Moon")
#         st.session_state.message = "You have collected a Moon"
#     #else:
#         st.session_state.message = "You already have a Moon"

# st.write(st.session_state.message)
# st.write(f"Your items: {st.session_state.moonstar}")


# import streamlit as st

# st.title("Welcome APP")

# name = st.text_input("Enter your name")
# game = st.text_input("Enter your favourite game")

# if st.button("Say Hello to the friendly Welcome App"):

#     if name:
#         st.write(f"Hello {name} how are doing today i hope you had a good weekend")
#     if game:
#         st.write(f"Hello {name}, your fav game is {game}, good choice")

import streamlit as st 
st.title("CLICK COUNTER")

if "count" not in st.session_state:
    st.session_state.count = 0

# A button means the thing the person clicks
if st.button("Increase Counter"):
    st.session_state.count += 1

if st.button("Reset Counter"):
    st.session_state.count = 0
    
if st.button("Decrease Counter"):
    if st.session_state.count > 0:
        st.session_state.count -= 1
    else:
        st.session_state.count = 0
        st.write("counter cannont go below 0")

st.write(f"Current count: {st.session_state.count}")





 

