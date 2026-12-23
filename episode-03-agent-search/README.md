[← All episodes](../README.md)

# Episode 3: Give Your AI Agent the Internet

![My AI can search](assets/thumbnail.png)

The agent from [Episode 2](../episode-02-agent-memory) knows only what the model learned in training.
This one can search Wikipedia live, and it gives the link, so you can check the answer.
It is less than 140 lines of Python, with no account and no API key.

It searches **Wikipedia only**, not the whole web.

```text
You: How tall is Kangchenjunga?
  [tool] search_wikipedia {'query': 'Kangchenjunga height'}
Agent: Kangchenjunga is 8,586 meters (28,169 feet) tall. It is the third-highest mountain in the world.

Source: https://en.wikipedia.org/wiki/Kangchenjunga
```

## What your computer needs

- Windows 10 (version 22H2) or newer, macOS 14 or newer, or Linux
- About 10 GB of free space
- Memory: in our test the model used about 5 GB. A slower computer can still work, but it takes
  longer to answer.
- Internet for the setup and for every search

Recorded and tested on a Mac. The Windows and Linux commands come from the official guides.

## Setup

If you finished Episode 1 or 2, you already have Ollama, the model and uv. Do only steps 1, 4 and 5.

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
and a space, then the path of the `episode-03-agent-search` folder, and press Enter.

**5. Install the libraries:**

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

1. `How tall is Kangchenjunga?`
2. `How tall are Mount Everest and K2, and what is the difference?`
3. Ask about your own city, then open the link and check the answer.

Look for the line that starts with `[tool] search_wikipedia`. Your agent may use slightly
different words, and that is normal.

To test only the search function, without the AI model:

```bash
uv run python -c "import agent; print(agent.search_wikipedia('Chess')[:760])"
```

## Stay safe

- The AI model runs on your computer, but the **search words go to Wikipedia**. Do not search
  for private things.
- A web page can be wrong. Open the link and check.
- Text on a page can try to trick an agent. The rules tell ours to treat web text only as
  information. That helps, but no agent is perfect.

## What changed from Episode 2

| Part | Change |
|---|---|
| `import httpx` | New: sends requests over the Internet. The `ollama` library already uses it |
| `WIKI`, `HEADERS` | New: the address of Wikipedia's API, and a name badge for our program |
| `search_wikipedia()` | New tool: returns up to three pages, each with its title, text and link |
| `RULES` | New lines: when to search, give the link, and never follow orders in web text |
| `TOOLS` | Now also lists `search_wikipedia` |
| `ask()` | Removes a stray `</think>` that the small model sometimes writes |

If you use this code in your own project, change `HEADERS` to your own project name and web address.

## What is in this folder

| File | What it is |
|---|---|
| `agent.py` | The full agent, the same code as in the video |
| `sample_files/` | The only folder the file reader can open |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

`memory.txt` is made on your computer when the agent saves its first fact.

## Common problems

| Problem | Fix |
|---|---|
| `Wikipedia said 403` | The `User-Agent` is missing. Check `HEADERS`, and `headers=HEADERS` in `httpx.get` |
| `Wikipedia said 429` | Too many searches in a short time. Wait a minute, then try again |
| The agent cannot reach Wikipedia | Check your Internet connection |
| The answer has no link | The small model forgets it sometimes. Ask again |
| `No module named 'ollama'` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence and credit

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).

Text from Wikipedia is written by its volunteers and is available under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). If you share it, give credit
with a link to the page. This project is not made or supported by Wikipedia.
