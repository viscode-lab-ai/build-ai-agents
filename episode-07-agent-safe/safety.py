"""Safety rules in normal code. The model cannot skip them."""
from datetime import datetime
from pathlib import Path

LOG = Path(__file__).resolve().parent / "activity.log"
# These tools only read. Every other tool, old or new, must ask first.
ONLY_READS = {"calculator", "read_file", "search_wikipedia", "search_pdf",
              "expense_report"}
MOST_CALLS = 10  # tools for one question
MOST_SAVES = 3  # things to save for one question
WORDS = {"remember": "Save this fact", "add_expense": "Save this expense"}


def must_ask(name):
    """Only the tools in the list may run without asking."""
    return name not in ONLY_READS


def too_many(name, used):
    """Is the limit reached? used has the tools of this question so far."""
    saves = sum(must_ask(old) for old in used)
    return len(used) >= MOST_CALLS or (must_ask(name)
                                       and saves >= MOST_SAVES)


def in_words(name, arguments):
    """Say in simple words what will happen, with nothing hidden."""
    text = ", ".join(str(value) for value in arguments.values())
    text = "".join(c if c.isprintable() else " " for c in text)
    return f"{WORDS.get(name, 'Use the tool ' + name)}: {text}"


def is_yes(answer):
    """Only a clear yes is a yes. Everything else means no."""
    return str(answer).strip().lower() in ("yes", "y")


def log(name, result):
    """Write the time, the tool and the result. No private details."""
    with LOG.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {name}: {result}\n")
