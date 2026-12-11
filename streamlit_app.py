import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import os

# Sidebar menu with Login before Chatbot
with st.sidebar:
    selected = option_menu("Admin Panel",
                           ["Dashboard", "About us","Login", "Chatbot", "Settings"],
                           icons=["cast", "people","lock", "chat", "gear"],
                           menu_icon="cast",
                           default_index=0,
                           orientation="vertical")

# Dashboard
if selected == "Dashboard":
    st.title("🌿 NutriPath: AI-Based Diet and Wellness Guide")
    st.write("Welcome to the NutriPath Dashboard! Your personal diet and wellness companion.")

# About us
elif selected == "About us":
    st.header("About NutriPath")
    st.write("""
*NutriPath: AI-Based Diet and Wellness Guide*

NutriPath is a smart AI-powered chatbot that helps people get basic guidance on:
- Diet and healthy eating
- Exercise tips for beginners
- Weight management
- Water intake
- General wellness advice

This app is built using Python and Streamlit, and gives quick, easy-to-understand answers to health-related questions. It is especially helpful for students and individuals who want to start a healthy lifestyle but don’t know where to begin.

This project was developed as part of a Machine Learning Internship for the Diploma in Information Technology (5th Semester).
    """)

    st.subheader("🛠 Tools and Technologies Used")
    st.markdown("""
- *Python* – Core programming language.
- *Streamlit* – For the web app interface.
- *Pandas* – To manage chat history and store it in CSV.
- *Streamlit Option Menu* – For sidebar navigation.
- *Rule-Based NLP* – For chatbot logic.
- *CSV File Handling* – To store chat logs.

> Future enhancements can include OpenAI-based responses, real-time nutrition APIs, and personalized diet tracking.
    """)

    st.subheader("🎯 Benefits to Users")
    st.markdown("""
- ✅ Easy access to health and diet guidance.
- ✅ No login required for general help.
- ✅ Clean and simple chat interface.
- ✅ Mobile and desktop friendly.
- ✅ Promotes wellness and awareness.

> NutriPath is a wellness buddy for anyone who wants to live healthier.
    """)

    st.subheader("👨‍💻 Project Developer")
    st.markdown("""
- *Name:* Isha Hingu  
- *Course:* Diploma in Information Technology (5th Semester)  
- *Project:* Machine Learning Internship Project  
    """)

# Login Page
elif selected == "Login":
    st.header("Login")
    with st.form(key="form1"):
        email = st.text_input("Enter your email")
        password = st.text_input("Enter your password", type="password")
        submitbtn = st.form_submit_button(label="Submit")

        if submitbtn:
            if email == "abc@gmail.com" and password == "1234":
                st.success("Login Successfully")
            elif not email and not password:
                st.error("Email and password should not be blank")
            elif not email:
                st.error("Email should not be blank")
            elif not password:
                st.error("Password should not be blank")
            else:
                st.error("Invalid email or password")

# Chatbot Section
elif selected == "Chatbot":
    st.header("NutriPath Chatbot 🤖")
    st.write("Ask me anything about diet, nutrition, fitness or wellness!")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_input = st.text_input("You:", key="chat_input")

    if user_input:
        def get_bot_reply(message):
            message = message.lower()
            if "diet" in message:
                return "A balanced diet includes fruits, vegetables, proteins, and whole grains. Avoid too much sugar or processed foods."
            elif "water" in message:
                return "You should aim for 8–10 glasses of water per day. Hydration is key to health!"
            elif "weight loss" in message or "lose weight" in message or "vajan" in message:
                return "To lose weight, focus on eating fewer calories, more exercise, and healthy meals with less sugar."
            elif "exercise" in message:
                return "Try to include at least 30 minutes of physical activity daily, like walking, yoga, or home workouts."
            elif "pizza" in message:
                return "Eating pizza sometimes is okay, but try to choose healthier toppings or homemade options."
            elif "feel weak" in message or "not healthy" in message or "tired" in message:
                return "Feeling weak? Make sure you're eating enough, drinking water, getting sleep, and taking small breaks."
            elif "sleep" in message:
                return "Good sleep matters! Try to sleep 7–8 hours per night and avoid screens before bed."
            else:
                return "I'm still learning! Try asking about diet, water, exercise, weight loss, or how to feel healthy."

        bot_reply = get_bot_reply(user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("NutriPath Bot", bot_reply))

    for speaker, text in st.session_state.chat_history:
        if speaker == "You":
            st.markdown(f"*You:* {text}")
        else:
            st.markdown(f"🤖 NutriPath Bot:** {text}**")

# Settings Page
elif selected == "Settings":
    st.header("Settings")
    st.info("Settings page is under development.")