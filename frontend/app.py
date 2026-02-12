import streamlit as st
import requests

st.set_page_config(page_title="AI Agent Chatbot", layout="centered")

st.title("AI Agent Chatbot")
st.markdown("Chat with powerful LLMs like Groq LLaMA3  with optional web search!")

# Sidebar form for input configuration
with st.sidebar:
    st.header("Agent Configuration")
    
    model_provider = st.selectbox("Model Provider", ["Groq", "OpenAI"])
    
    model_name = st.selectbox(
        "Model Name",
        ["llama-3.3-70b-versatile", "gemini-3-flash-preview"]
    )
    
    system_prompt = st.text_area(
        "System Prompt",
        value="Act as an AI chatbot who is smart and friendly",
        height=100
    )
    
    allow_search = st.checkbox("Enable Web Search Tool", value=False)

# Session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for role, msg in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(msg)

# Handle user input
user_query = st.chat_input("Type your message...")

if user_query:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.chat_history.append(("user", user_query))

    # Call FastAPI backend
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                payload = {
                    "model_name": model_name,
                    "model_provider": model_provider,
                    "system_prompt": system_prompt,
                    "messages": [user_query],
                    "allow_search": allow_search
                }

                res = requests.post("http://localhost:8000/chat", json=payload)
                response = res.json()

                ai_text = response.get("response", str(response))

                st.markdown(ai_text)
                st.session_state.chat_history.append(("assistant", ai_text))

            except Exception as e:
                st.error(f"Error: {e}")
