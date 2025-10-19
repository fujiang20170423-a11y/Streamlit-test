import streamlit as st
import requests

st.sidebar.header("Sidebar")
st.sidebar.write("This is the side bar")
button = st.sidebar.button("Want to hear a joke? Click me!")

st.title("Test App")
st.write("Hello Streamlit!")
if button:
    resp = requests.get("https://v2.jokeapi.dev/joke/Any?blacklistFlags=nsfw,religious,political,racist,sexist,explicit&type=single")
    joke_api = resp.json()
    st.write(joke_api["joke"])
st.video("https://www.youtube.com/watch?v=FhwBbVE-8YY")
st.image("Picture.png")
