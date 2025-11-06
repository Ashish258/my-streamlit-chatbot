# chatbot_app.py

import streamlit as st

# --- Simple chatbot logic ---
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a chatbot, but I'm doing great! How about you?"
    elif "your name" in user_input:
        return "I'm ChatBot-1, your friendly assistant 😊"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn’t understand that. Can you please rephrase?"

# --- Streamlit setup ---
st.set_page_config(page_title="My Chatbot", page_icon="🤖", layout="centered")
st.markdown(
    """
    <style>
        .chat-container {
            max-width: 600px;
            margin: auto;
            padding: 20px;
            border-radius: 12px;
            background-color: #f4f4f4;
            box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
        }
        .user-bubble {
            background-color: #DCF8C6;
            color: #000;
            padding: 10px 15px;
            border-radius: 15px 15px 0 15px;
            margin: 8px 0;
            text-align: right;
        }
        .bot-bubble {
            background-color: #E5E5EA;
            color: #000;
            padding: 10px 15px;
            border-radius: 15px 15px 15px 0;
            margin: 8px 0;
            text-align: left;
        }
        .clear-btn {
            background-color: #FF6961;
            color: white;
            border-radius: 10px;
            padding: 5px 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🤖 My Stylish Chatbot")

# --- Initialize session state ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "user_message" not in st.session_state:
    st.session_state.user_message = ""

# --- Handle message sending ---
def handle_submit():
    user_input = st.session_state.user_message.strip()
    if user_input:
        response = chatbot_response(user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("ChatBot-1", response))
        st.session_state.user_message = ""

# --- Input box ---
st.text_input("Type your message here:", key="user_message", on_change=handle_submit)

# --- Chat container ---
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f'<div class="user-bubble">🧑 {message}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-bubble">🤖 {message}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# --- Clear chat button ---
if st.button("🗑️ Clear Chat", help="Click to clear all messages"):
    st.session_state.chat_history = []
    st.rerun()
