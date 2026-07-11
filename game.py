import streamlit as st
import random

st.set_page_config(page_title="Guess Game", page_icon="🎮")

# 🎨 Stylish UI (gradient + buttons + card)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #1f1c2c, #928dab);
    color: white;
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
}

h1 {
    color: #ffffff;
}

.game-box {
    background: white;
    color: black;
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.3);
}

.stNumberInput input {
    background-color: #f3e5f5 !important;
    color: black !important;
    border-radius: 10px;
}

.stButton>button {
    background: linear-gradient(45deg, #ff416c, #ff4b2b);
    color: white;
    border: none;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🎮 Number Guessing Game")

# Initialize session
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "message" not in st.session_state:
    st.session_state.message = ""

# Game UI box
st.markdown('<div class="game-box">', unsafe_allow_html=True)

guess = st.number_input("🔢 Guess the Tasneem's number (1-100)", min_value=1, max_value=100, step=1)

if st.button("🚀 Check"):
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.session_state.message = "📉 Too Low!"
    elif guess > st.session_state.number:
        st.session_state.message = "📈 Too High!"
    else:
        st.session_state.message = f"🎉 Correct! Attempts: {st.session_state.attempts}"

st.subheader(st.session_state.message)

if st.button("🔄 Restart Game"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = ""

st.markdown('</div>', unsafe_allow_html=True)