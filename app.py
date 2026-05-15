import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import speech_recognition as sr

def voice_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... 🎤 Speak now")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        return text
    except:
        return "Sorry, could not understand"
if st.button("🎤 Speak"):
    prompt = voice_input()
else:
    prompt = st.chat_input("Ask anything...")
load_dotenv()

# Gemini client (NEW SDK)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("🤖 Gemini AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt:
    # user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    reply = response.text

    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})