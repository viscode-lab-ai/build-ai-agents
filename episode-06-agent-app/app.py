"""A chat window for the same agent. Run it: uv run streamlit run app.py"""
import streamlit as st

from agent import ask, start_chat

SORRY = ("I could not answer. Is the Ollama app open? "
         "Open it, wait a moment, and ask me again.")

st.set_page_config(page_title="My AI Agent", page_icon="🤖")
st.title("🤖 My AI Agent")

# The page runs again from the top after every message and every click.
# Only session_state stays, so both lists live there.
if st.button("New chat") or "chat" not in st.session_state:
    st.session_state.chat = []  # what we see on the screen
    st.session_state.messages = start_chat()  # what the model reads
chat, messages = st.session_state.chat, st.session_state.messages


def clean(text):
    """Never load a picture from the web, and keep $ signs as they are."""
    return text.replace("![", "[").replace("$", "\\$")


def tools_used(new):
    """Each tool in the new messages: its name, its input and its result."""
    calls = [call.function for message in new
             for call in getattr(message, "tool_calls", None) or []]
    results = [message["content"] for message in new
               if isinstance(message, dict) and message["role"] == "tool"]
    return [(f"{call.name}: {', '.join(map(str, call.arguments.values()))}",
             result) for call, result in zip(calls, results)]


def bubble(role, text, tools=()):
    """Draw one chat bubble, with a small line for each tool."""
    with st.chat_message(role):
        for name, result in tools:
            with st.expander(clean(f"🔧 {name}")):
                st.text(result)
        st.markdown(clean(text))


for old in chat:
    bubble(*old)

if question := st.chat_input("Ask me anything", submit_mode="disable"):
    chat.append(("user", question))
    bubble("user", question)
    start = len(messages)
    try:
        with st.spinner("Thinking..."):
            answer = ask(question, messages)
    except Exception:  # most often: Ollama is closed
        answer = SORRY
        del messages[start:]  # forget the question that failed
    chat.append(("assistant", answer, tools_used(messages[start:])))
    bubble(*chat[-1])
