import streamlit as st
import pyttsx3

engine = pyttsx3.init('sapi5')

st.title("Text to speech app")
text = st.text_area("Enter text")

if st.button("Convert to Speech"):
    if text:
        engine.say(text)
        engine.runAndWait()