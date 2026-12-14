import streamlit as st

st.title("Greeter App")

name = st.text_input("Enter your name")

language = st.selectbox(
    "Choose a language",
    ["English", "Tamil", "Hindi"]
)

if st.button("Greet Me"):
    if name:
        if language == "English":
            st.success(f"Hello, {name}!")

        elif language == "Tamil":
            st.success(f"வணக்கம், {name}!")

        elif language == "Hindi":
            st.success(f"नमस्ते, {name}!")
    else:
        st.warning("Please enter your name")