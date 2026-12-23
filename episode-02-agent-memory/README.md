[← All episodes](../README.md)

# Episode 2: Give Your AI Agent a Memory

![My AI has a memory](assets/thumbnail.png)

The agent from [Episode 1](../episode-01-first-ai-agent) forgets everything. This one remembers,
and it is still less than 110 lines of Python. It runs on your own computer, with no API key.
It has two kinds of memory:

- **Short-term memory**: one list of messages for the whole chat, so you can say "Double that."
- **Long-term memory**: a tool called `remember` saves facts in a text file, `memory.txt`.
  The agent reads this file every time it starts.

```text
You: My name is Asha and I am vegetarian.
  [tool] remember {'fact': "The user's name is Asha"}
  [tool] remember {'fact': 'The user is vegetarian'}
Agent: I've saved your name and dietary preference, Asha!
You: quit
```

Close it, start it again, and ask:

```text
You: What is my name, and what food do I eat?
Agent: Your name is Asha, and you are vegetarian.
```

## What your computer needs

- Windows 10 (version 22H2) or newer, macOS 14 or newer, or Linux
- About 10 GB of free space
- Memory: in our test the model used about 5 GB. A slower computer can still work, but it takes
  longer to answer.
- Internet for the setup

Recorded and tested on a Mac. The Windows and Linux commands come from the official guides.

## Setup

If you finished Episode 1, you already have Ollama, the model and uv. Do only steps 1, 4 and 5.

**1. Open a terminal.**

| Windows | Mac | Linux |
|---|---|---|
| Open the Start menu, type `PowerShell`, and open it | Press Command and Space, type `Terminal`, and open it | Open your Terminal app |

**2. Install Ollama** from [ollama.com/download](https://ollama.com/download), and open it.
Then download the model:

```bash
ollama pull qwen3.5:4b
```

**3. Install uv**, which sets up Python for you. Then close the terminal and open it again.

Windows:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac and Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**4. Download this code.** Go to the [main page of this repo](../README.md), click the green
**Code** button, choose **Download ZIP**, and open the ZIP file. In the terminal, type `cd`
and a space, then the path of the `episode-02-agent-memory` folder, and press Enter.

**5. Install the library:**

```bash
uv venv --python 3.11
uv pip install -r requirements.txt
```

## Run it

Keep Ollama open, then type:

```bash
uv run agent.py
```

Try this:

1. `My name is Asha and I am vegetarian.`
2. `quit`
3. Start the agent again and ask: `What is my name, and what food do I eat?`

Look for the line that starts with `[tool] remember`. If you do not see it, nothing was saved.
Your agent may use slightly different words, and that is normal.

## Look inside the memory

This works in PowerShell and in the Mac and Linux terminal:

```bash
cat memory.txt
```

To make the agent forget something, open the file, delete that line, and save.

| Windows | Mac and Linux |
|---|---|
| `notepad memory.txt` | `nano memory.txt` |

**Stay safe:** `memory.txt` is a plain file. Anyone who uses your computer can open it, so never
tell the agent your passwords or bank details.

## What changed from Episode 1

| Part | Change |
|---|---|
| `MEMORY` | New line: where the facts are saved |
| `RULES` | New lines: when to save a fact, and to reply in plain text |
| `load_memory()` | New: reads the saved facts |
| `remember()` | New tool: saves one fact on one line, never the same fact twice |
| `TOOLS` | Now also lists `remember` |
| `start_chat()` | New: starts a chat with the rules and the saved facts |
| `ask()` | Now uses the same list of messages for the whole chat |

## What is in this folder

| File | What it is |
|---|---|
| `agent.py` | The full agent, the same code as in the video |
| `sample_files/` | The only folder the file reader can open |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The one Python library you need |

`memory.txt` is made on your computer when the agent saves its first fact.

## Common problems

| Problem | Fix |
|---|---|
| The agent says it will remember, but forgets | Check that `remember` is in `TOOLS` |
| A saved fact is wrong | Open `memory.txt`, delete that line, and save |
| A stray `</think>` appears in a reply | The small model does this sometimes. It is harmless |
| `No module named 'ollama'` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
