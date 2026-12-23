"""A chat window for the same agent. Run it: uv run streamlit run app.py"""
import streamlit as st

from agent import start_chat, think

SORRY = ("I could not answer. Is the Ollama app open? "
         "Open it, wait a moment, and ask me again.")

st.set_page_config(page_title="My AI Agent", page_icon="🤖")
st.title("🤖 My AI Agent")

# The page runs again from the top after every message and every click.
# Only session_state stays, so both lists live there.
if st.button("New chat") or "chat" not in st.session_state:
    st.session_state.chat = []  # what we see on the screen
    st.session_state.messages = start_chat()  # what the model reads
    st.session_state.job = {"wants": None}  # what the agent is doing now
chat, messages = st.session_state.chat, st.session_state.messages
job = st.session_state.job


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


def work(answer):
    """Let the agent work until it is finished, or until it needs a yes."""
    with st.spinner("Thinking..."):
        job["wants"] = None  # so one click can never count twice
        try:
            job["wants"] = job["agent"].send(answer)
        except StopIteration as end:  # finished: here is the answer
            tools = tools_used(messages[job["start"]:])
            chat.append(("assistant", end.value, tools))
        except Exception:  # most often: Ollama is closed
            chat.append(("assistant", SORRY))
            del messages[job["start"]:]  # forget the question that failed
    st.rerun()  # draw the page again


for old in chat:
    bubble(*old)

if job["wants"]:  # the agent waits for you
    with st.chat_message("assistant"):
        st.text(f"May I do this?\n{job['wants']}")
        yes = st.button("Allow", key=f"yes{len(messages)}")
        no = st.button("Do not allow", key=f"no{len(messages)}")
    if yes or no:
        work("yes" if yes and not no else "no")

if question := st.chat_input("Ask me anything", submit_mode="disable",
                             disabled=bool(job["wants"])):
    chat.append(("user", question))
    bubble("user", question)
    job.update(agent=think(question, messages), start=len(messages))
    work(None)
