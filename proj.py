from dotenv import load_dotenv
load_dotenv()

import os
import streamlit as st
import google.generativeai as genai

# Configure your API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Initialize the generative model (more powerful model)
model = genai.GenerativeModel("gemini-2.5-pro")  # Upgrade from mini to pro

# Streamlit page config
st.set_page_config(page_title="WALL-E", page_icon="🤖", layout="centered")

# Inject background image CSS
st.markdown(
    """
    <style>
    .stApp {
        background-image: url('retro_sunset_grid.png');
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# App header
st.header("WALL-E 🤖")

# Initialize chat session and history in session state
if 'chat' not in st.session_state:
    st.session_state['chat'] = model.start_chat(history=[])

if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

# Function to handle user input
def handle_submit(user_input):
    if user_input:
        # Append user message to history
        st.session_state['chat_history'].append(("You", user_input))
        
        # Get streaming response
        response_chunks = st.session_state['chat'].send_message(user_input, stream=True)
        
        # Display streamed response
        response_text = ""
        placeholder = st.empty()
        for chunk in response_chunks:
            response_text += chunk.text
            placeholder.markdown(response_text)
        
        # Append bot response to history
        st.session_state['chat_history'].append(("Bot", response_text))

# Input form
with st.form(key="input_form"):
    user_input = st.text_input("Ask a question:")
    submit_btn = st.form_submit_button("Ask")
    
    if submit_btn:
        handle_submit(user_input)

# Display chat history
st.subheader("Chat History")
for role, text in st.session_state['chat_history']:
    st.markdown(f"**{role}:** {text}")
