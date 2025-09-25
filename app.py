import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()
from groq import Groq

api_key = "GROQ_API_KEY"
client = Groq(api_key=api_key)


st.title("📚 Educational Chatbot")
st.write("Ask me any educational question!")

user_input = st.text_input("Your question:")

if st.button("Ask"):
    if user_input.strip() != "":
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": user_input}]
        )
        st.write("🤖 Bot:", response.choices[0].message.content)
    else:
        st.warning("Please enter a question first.")
