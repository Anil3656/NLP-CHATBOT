import streamlit as st
from chatbot import Chatbot

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NLP Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: #f0f0f0;
    }

    /* Chat container */
    .chat-container {
        max-height: 480px;
        overflow-y: auto;
        padding: 1rem;
        border-radius: 16px;
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 1rem;
    }

    /* User bubble */
    .user-bubble {
        display: flex;
        justify-content: flex-end;
        margin: 8px 0;
    }
    .user-bubble span {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 10px 16px;
        border-radius: 18px 18px 4px 18px;
        max-width: 75%;
        font-size: 0.95rem;
        box-shadow: 0 4px 15px rgba(102,126,234,0.3);
    }

    /* Bot bubble */
    .bot-bubble {
        display: flex;
        justify-content: flex-start;
        margin: 8px 0;
    }
    .bot-bubble span {
        background: rgba(255,255,255,0.1);
        color: #e8e8e8;
        padding: 10px 16px;
        border-radius: 18px 18px 18px 4px;
        max-width: 75%;
        font-size: 0.95rem;
        border: 1px solid rgba(255,255,255,0.15);
    }

    /* Avatar labels */
    .avatar {
        font-size: 1.3rem;
        margin: 0 6px;
        align-self: flex-end;
    }

    /* Input area */
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        color: white !important;
        border-radius: 12px !important;
        padding: 12px 16px !important;
        font-size: 0.95rem !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: rgba(255,255,255,0.4) !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(102,126,234,0.4) !important;
    }

    /* Title */
    h1 { color: #ffffff !important; }

    /* Sidebar */
    .css-1d391kg { background: rgba(15,12,41,0.9) !important; }

    /* Spinner */
    .stSpinner > div { border-top-color: #667eea !important; }

    /* Status messages */
    .stSuccess { background: rgba(102,234,102,0.1) !important; }
    .stError   { background: rgba(234,102,102,0.1) !important; }
</style>
""", unsafe_allow_html=True)


# ─── Session State Init ──────────────────────────────────────────────────────
if "chatbot" not in st.session_state:
    st.session_state.chatbot = Chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = []   # list of {"role": "user"|"bot", "text": str}

if "model_loaded" not in st.session_state:
    st.session_state.model_loaded = False


# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")

    # Load model button
    if not st.session_state.model_loaded:
        st.warning("Model not loaded yet.")
        if st.button("🚀 Load Model"):
            with st.spinner("Loading BlenderBot model... (~800 MB, first time only)"):
                try:
                    st.session_state.chatbot.load_model()
                    st.session_state.model_loaded = True
                    st.success("Model loaded successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to load model: {e}")
    else:
        st.success("✅ Model is ready!")

    st.markdown("---")

    # Clear chat button
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.chatbot.reset_history()
        st.rerun()

    st.markdown("---")
    st.markdown("**Model:** `BlenderBot-400M`")
    st.markdown("**Backend:** HuggingFace Transformers")
    st.markdown("**UI:** Streamlit")


# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("<h1 style='text-align:center;'>🤖 NLP Chatbot</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:rgba(255,255,255,0.5);'>Powered by BlenderBot · Running Locally</p>", unsafe_allow_html=True)
st.markdown("---")


# ─── Chat Display ─────────────────────────────────────────────────────────────
chat_html = "<div class='chat-container'>"

if not st.session_state.messages:
    chat_html += "<p style='text-align:center; color:rgba(255,255,255,0.3); margin-top:2rem;'>Start a conversation below 👇</p>"
else:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f"""
            <div class='user-bubble'>
                <span>{msg['text']}</span>
                <span class='avatar'>🧑</span>
            </div>"""
        else:
            chat_html += f"""
            <div class='bot-bubble'>
                <span class='avatar'>🤖</span>
                <span>{msg['text']}</span>
            </div>"""

chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)


# ─── Input Area ───────────────────────────────────────────────────────────────
if not st.session_state.model_loaded:
    st.info("👈 Please load the model from the sidebar first.")
else:
    col1, col2 = st.columns([5, 1])

    with col1:
        user_input = st.text_input(
            label="",
            placeholder="Type your message here...",
            key="user_input",
            label_visibility="collapsed"
        )

    with col2:
        send = st.button("Send ➤")

    if send and user_input.strip():
        # Add user message
        st.session_state.messages.append({"role": "user", "text": user_input.strip()})

        # Generate bot response
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.chatbot.generate_response(user_input.strip())
                st.session_state.messages.append({"role": "bot", "text": response})
            except Exception as e:
                st.session_state.messages.append({
                    "role": "bot",
                    "text": f"⚠️ Error generating response: {str(e)}"
                })

        st.rerun()