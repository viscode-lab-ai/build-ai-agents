[← All episodes](../README.md)

# Episode 8: Build a Team of AI Agents

![Build an AI team](assets/thumbnail.png)

Type one topic. A Researcher searches Wikipedia, a Writer makes a short note, and a Checker reads every
sentence. At the end you get a small note with its real link. There is no account, no API key and no new
library.

## The main idea

Think of a small newspaper office. The reporter collects facts, the writer writes the story, and the
editor reads it with a red pen. If something is wrong, the story goes back to the writer.

**The honest secret: it is one AI model with three different jobs. Each agent gets only the tools that it
needs. And normal Python code checks the numbers and the links.**

## What your computer needs

- Windows 10 (version 22H2) or newer, macOS 14 or newer, or Linux
- About 10 GB of free space
- Memory: in our test the model used about 5 GB. A slower computer can still work, but it takes
  longer to answer.
- Internet for the setup, and for the Wikipedia search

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
and a space, then the path of the `episode-08-agent-team` folder, and press Enter.

**5. Install the libraries:**

```bash
uv venv --python 3.11
uv pip install -r requirements.txt
```

## Run it

Keep Ollama open, and type:

```bash
uv run team.py
```

Try this:

1. `Statue of Unity` You see each agent at work, and then the note with its source.
2. `The Blintharia Zorb festival` This topic is made up. The team finds nothing, so it writes no note.

Your notes will use different words, and that is normal. The agent and the app from Episode 7 are here
too: `uv run agent.py` and `uv run streamlit run app.py`.

## How it works

| Agent | Tools | Job |
|---|---|---|
| Researcher | Only the Wikipedia search | Writes short facts, each with its link |
| Writer | None | Makes a short note from these facts only |
| Checker | None | Compares one sentence at a time with the facts. It says OK, or what is wrong |

| Part of `team.py` | What it does |
|---|---|
| `work` | One agent does its job. The same function works for all three |
| `check` | Python looks for numbers that are not in the facts. Then the Checker reads the sentence |
| `keep_real` | Keeps a fact only if its link really came from the search, and its page says the same |
| `team` | Calls the agents one after another. Two rounds at most, then a clear warning |

## Our test, and what it means

| Test | Result |
|---|---|
| We put a wrong sentence into a note | Found in 20 of 20 runs |
| Made-up topics | The team stopped in 9 of 9 runs |
| Notes about 4 real topics, compared with Wikipedia | All numbers right in 12 of 12 notes |
| The same 12 notes | 1 had an extra sentence that was not on the page, and the Checker missed it |

## Stay safe

- The Checker is also an AI, and it can miss mistakes. The last check is always yours. Open the link and
  read the page.
- A bigger team is slower, and it is not always better. For a small question, one agent is enough.

## Try this next

Change the rules in `WRITER`, and ask for a note in your own language. Then check the result carefully.

## What changed from Episode 7

Only one new file, `team.py`. All other files are the same.

## What is in this folder

| File | What it is |
|---|---|
| `team.py` | The new team, the same as in the video |
| `agent.py`, `app.py`, `safety.py` | The agent, the app and the safety code from Episode 7 |
| `expense_tools.py`, `pdf_tools.py` | The tools from the earlier episodes |
| `.streamlit/config.toml` | The settings of the app. A folder with a dot can be hidden on your computer |
| `sample_files/` | Made-up files |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

## Common problems

| Problem | Fix |
|---|---|
| "I found no facts" for a real topic | Wikipedia can be busy. Wait a little and try again, or write the full name |
| "Wikipedia did not answer" | Check your internet, then try again |
| A WARNING under the note | The Checker was still not happy after two rounds. Read the note with care, or run it again |
| `No module named ...` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
