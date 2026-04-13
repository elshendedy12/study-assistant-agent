import streamlit as st
import requests

API = "http://127.0.0.1:8000"

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("⚙️ Settings")

    st.header("📄 Upload PDF")
    file = st.file_uploader("Upload document", type=["pdf"])

    if file:
        with st.spinner("Uploading..."):
            res = requests.post(f"{API}/upload", files={"file": file})
            st.success(res.json().get("message", "Uploaded"))

    st.markdown("---")
    st.info("💡 Ask anything in chat below")

# ---------------- MAIN TITLE ----------------
st.title("📚 AI Study Assistant Agent")
st.caption("Chat with your AI tutor powered by Gemini + RAG")

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- CHAT HISTORY ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- USER INPUT ----------------
user_input = st.chat_input("Ask me anything...")

if user_input:
    # show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # loading indicator
    with st.chat_message("assistant"):
        with st.spinner("Thinking... 🤔"):
            res = requests.post(
                f"{API}/chat",
                params={"user_input": user_input}
            )

            try:
                reply = res.json().get("response", "No response")
            except:
                reply = res.text

            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})