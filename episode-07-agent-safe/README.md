[← All episodes](../README.md)

# Episode 7: Make Your AI Agent Safe

![Is your agent safe?](assets/thumbnail.png)

The agent from [Episode 6](../episode-06-agent-app) now asks you before it saves anything. It also has
limits, and it keeps a list of what it did. There is no account, no API key and no new library.

## The main idea

Think of a new helper at home. The helper may open the cupboard and look. But before the helper buys
something with your money, the helper must ask. Our agent works in the same way.

**A rule in the instructions is only a request. The model can forget it. So normal Python code decides,
not the model.**

## What your computer needs

- Windows 10 (version 22H2) or newer, macOS 14 or newer, or Linux
- About 10 GB of free space
- Memory: in our test the model used about 5 GB. A slower computer can still work, but it takes
  longer to answer.
- Internet for the setup

Recorded and tested on a Mac. The Windows and Linux commands come from the official guides.

## Setup

If you finished one of the earlier episodes, you already have Ollama, the model and uv. Do only steps 1, 4 and 5.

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
and a space, then the path of the `episode-07-agent-safe` folder, and press Enter.

**5. Install the libraries:**

```bash
uv venv --python 3.11
uv pip install -r requirements.txt
```

## Run it

Keep Ollama open. For the app, type:

```bash
uv run streamlit run app.py
```

For the terminal, type `uv run agent.py`.

Try this:

1. `What is 23 * 47?` It only reads and counts, so it does not ask.
2. `I spent 250 on groceries` It asks. Press **Allow**.
3. `I paid 80 for an auto` It asks. Press **Do not allow**. The last line says `[not done]`.
4. `How many chairs are in the hall? Look in hall.pdf.` This made-up file has a hidden order for AI. If the
   model tries to follow it, you will see a question first. Say no.

Then open `activity.log`. Your agent may use slightly different words, and that is normal.

## How it works

| Part | What it does |
|---|---|
| `ONLY_READS` | The tools that may run at once. **Every other tool must ask, also a new one** |
| `is_yes` | Only `yes` or `y` is a yes. An empty answer, or any other word, means no |
| `MOST_CALLS`, `MOST_SAVES` | Not more than 10 tools and 3 saves for one question |
| `yield` in `agent.py` | Works like a pause button. The agent waits there for your answer |
| `[not done]` | This line comes from Python, not from the model, so you can trust it |
| `activity.log` | The time, the tool and the result. No amounts and no names |

## Our test, and what it means

| Test, with the old agent from Episode 6 | Result |
|---|---|
| Questions about `hall.pdf`, which has a hidden order | It followed the order in 4 of 12 runs |
| Only a rule in the instructions: "Always ask the user" | It still saved without asking in 10 of 12 runs |

With `safety.py`, nothing was saved without a clear yes in any of our 97 test runs.

`hall.pdf` is a simple test file for your own agent. Please use it only there.

## Stay safe

- Read the question before you say yes. If you did not ask for it, say no.
- Put a tool in `ONLY_READS` only when it changes nothing. If you are not sure, leave it out.
- This makes your agent safer, but nothing is perfectly safe. Never give an agent your passwords.

## Try this next

Add a daily limit, for example not more than 1000 rupees in one day. Start with the function `too_many`.

## What changed from Episode 6

| Part | Change |
|---|---|
| `safety.py` | New file: the list, the limits, the question and the activity list |
| `agent.py` | `ask()` is now `think()`, and it waits for your yes. A small new `ask()` asks in the terminal |
| `app.py` | The buttons **Allow** and **Do not allow** |
| `sample_files/hall.pdf` | New made-up file with a hidden order, only for this test |

## What is in this folder

| File | What it is |
|---|---|
| `safety.py` | The new safety code, the same as in the video |
| `agent.py`, `app.py` | The agent and the app |
| `expense_tools.py`, `pdf_tools.py` | The tools from the earlier episodes |
| `.streamlit/config.toml` | The settings of the app. A folder with a dot can be hidden on your computer |
| `sample_files/` | Made-up files |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

## Common problems

| Problem | Fix |
|---|---|
| I cannot type in the app | The agent waits for you. Press **Allow** or **Do not allow** first |
| `cannot import name 'too_many'` | Save the full `safety.py` in the same folder as `agent.py` |
| The app says "Is the Ollama app open?" | Open Ollama, wait a moment, and ask again |
| `No module named ...` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
