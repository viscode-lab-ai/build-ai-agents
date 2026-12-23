"""A tiny AI agent that runs on your own computer."""
import ast
import operator
from pathlib import Path

import ollama

MODEL = "qwen3.5:4b"  # any Ollama model that supports tools
FOLDER = Path(__file__).resolve().parent / "sample_files"
MEMORY = Path(__file__).resolve().parent / "memory.txt"
RULES = ("You are a helpful assistant. Use the calculator for every sum. "
         "Use read_file when the user names a file. If a tool returns an "
         "error, tell the user. Never guess. "
         "When the user tells you about themselves, save each fact with "
         "remember. Save only what the user said, never a guess, and never "
         "save a question. If you do not know something about the user, say "
         "so. Reply in short, plain text, no markdown.")

# The only maths the calculator is allowed to do
MATHS = {ast.Add: operator.add, ast.Sub: operator.sub,
         ast.Mult: operator.mul, ast.Div: operator.truediv,
         ast.USub: operator.neg}


def solve(node):
    """Work out one small piece of the sum."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in MATHS:
        return MATHS[type(node.op)](solve(node.left), solve(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in MATHS:
        return MATHS[type(node.op)](solve(node.operand))
    raise ValueError("only numbers and + - * / are allowed")


def calculator(expression: str) -> str:
    """Work out a sum, for example 12 * (3 + 4)."""
    return str(solve(ast.parse(expression, mode="eval").body))


def read_file(filename: str) -> str:
    """Read a text file from the sample_files folder."""
    path = (FOLDER / filename).resolve()
    if not path.is_relative_to(FOLDER):
        raise ValueError("that file is outside sample_files")
    return path.read_text(encoding="utf-8")


def load_memory():
    """Read the saved facts, one on each line."""
    if not MEMORY.exists():  # the first run: nothing saved yet
        return []
    return MEMORY.read_text(encoding="utf-8").splitlines()


def remember(fact: str) -> str:
    """Save one new fact about the user, for example: The user likes tea."""
    fact = " ".join(fact.split())[:200]  # one line, not too long
    if not fact or fact in load_memory():
        return "Nothing new to save"
    with MEMORY.open("a", encoding="utf-8") as file:
        file.write(fact + "\n")
    return "Saved"


TOOLS = {"calculator": calculator, "read_file": read_file,
         "remember": remember}


def run_tool(name, arguments):
    """Run one tool. Send any error back as text."""
    print(f"  [tool] {name} {dict(arguments)}")
    try:
        return TOOLS[name](**arguments)
    except OSError:  # missing or unreadable; keeps private paths hidden
        return "Error: file not found, or it could not be opened"
    except Exception as error:
        return f"Error: {error}"


def start_chat():
    """Begin a chat with the rules and everything saved so far."""
    facts = "\n".join(load_memory()) or "nothing yet"
    return [{"role": "system",
             "content": f"{RULES}\n\nWhat you know about the user:\n{facts}"}]


def ask(question, messages):
    """The agent loop: think, use a tool, look at the result, repeat."""
    messages.append({"role": "user", "content": question})
    for _ in range(8):  # a limit, so it can never loop forever
        reply = ollama.chat(model=MODEL, messages=messages,
                            tools=list(TOOLS.values())).message
        messages.append(reply)
        if not reply.tool_calls:
            return reply.content
        for call in reply.tool_calls:
            result = run_tool(call.function.name, call.function.arguments)
            messages.append({"role": "tool", "content": result,
                             "tool_name": call.function.name})
    return "Sorry, I could not finish that."


if __name__ == "__main__":
    messages = start_chat()  # one list for the whole chat
    while (question := input("You: ").strip()) not in ("", "quit"):
        print("Agent:", ask(question, messages))
