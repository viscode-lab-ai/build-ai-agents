[← All episodes](../README.md)

# Episode 6: Give Your AI Agent an App Screen

![Give your agent an app](assets/thumbnail.png)

The agent from [Episode 5](../episode-05-agent-expenses) leaves the black command window and gets a
friendly chat app in your browser. It runs on your own computer. There is no account and no API key.

## The main idea

Think of a good cook who gets a restaurant with a signboard and a menu. The food is the same, but now
everybody can order. **The app is only a new face for the same agent.** `app.py` calls the same
`ask()` function as before, and `agent.py` did not change at all.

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
and a space, then the path of the `episode-06-agent-app` folder, and press Enter.

**5. Install the libraries:**

```bash
uv venv --python 3.11
uv pip install -r requirements.txt
```

## Run it

Keep Ollama open, then type:

```bash
uv run streamlit run app.py
```

The first time, Streamlit may ask for your email. You can leave it empty and press Enter. Then the app
opens in your browser. **To stop it, press Control and C in the terminal.** Closing the browser does
not stop the app.

Try this:

1. `What is 23 * 47?`, and then `Double that.`
2. `In society.pdf, when does the gym close on Sunday?` Click on the small tool line to see the page.
3. `I spent 250 on groceries`
4. Press **New chat**, and ask: `What is my total this month?`

"New chat" clears the screen. Your saved facts and your expenses are in files, so they stay.
Your agent may use slightly different words, and that is normal.

The old way still works too: `uv run agent.py`

## The settings file

`.streamlit/config.toml` has these important lines:

| Line | What it does |
|---|---|
| `address = "localhost"` | Localhost means this computer. Other computers cannot open your app |
| `gatherUsageStats = false` | Streamlit does not collect usage statistics |

Below them are four colours. Change them, and make it your own app.

## The mistake in the video

Streamlit runs the whole page again, from the top, after every message. If the chat is in a normal
list, the list becomes empty again and the chat disappears. So we keep it in `st.session_state`.

## Stay safe

- This app is only for your own computer. Do not put it on the Internet as it is. It has no login, so a
  stranger could see your files and expenses.
- Do not use the "Deploy" button for this app.
- The app never loads web pictures from an answer, because a picture address can carry your data away.

## What changed from Episode 5

| Part | Change |
|---|---|
| `app.py` | New file: the chat window |
| `.streamlit/config.toml` | New file: the address, the statistics and the colours |
| `requirements.txt` | Now also lists `streamlit` |

## What is in this folder

| File | What it is |
|---|---|
| `app.py` | The app, the same code as in the video |
| `agent.py` | The full agent, the same as in Episode 5 |
| `expense_tools.py`, `pdf_tools.py` | The tools from the earlier episodes |
| `.streamlit/config.toml` | The settings of the app. A folder with a dot can be hidden on your computer |
| `sample_files/` | Made-up files for the earlier skills |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

## Common problems

| Problem | Fix |
|---|---|
| The app says "Is the Ollama app open?" | Open Ollama, wait a moment, and ask again |
| The address ends in 8502, not 8501 | The app is already running in another terminal. Stop the old one there with Control and C |
| `No module named ...` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
