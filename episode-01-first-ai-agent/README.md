[← All episodes](../README.md)

# Episode 1: Build Your First AI Agent on a Mac

![My first AI agent](assets/thumbnail.png)

A small AI agent in less than 80 lines of Python. It runs on your own Mac, with
no API key and no monthly fee. It has two tools:

- **Calculator**: works out sums safely, without using Python's `eval`
- **File reader**: opens files only inside the `sample_files` folder

```text
You: Read shopping.txt and tell me the total cost.
  [tool] read_file {'filename': 'shopping.txt'}
  [tool] calculator {'expression': '240 + 160 + 60'}
Agent: The total cost from shopping.txt is 460 rupees (240 + 160 + 60 = 460).
```

## What you need

- A Mac with macOS 14 or newer (an Apple chip, M1 or later, is best)
- About 10 GB of free space
- Internet for the setup

## Setup

**1. Install Ollama.** Download it from [ollama.com/download](https://ollama.com/download),
drag it into Applications, and open it. Then open Terminal and download the model:

```bash
ollama pull qwen3.5:4b
```

**2. Install uv**, which sets up Python for you. Then close Terminal and open it again.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**3. Download this code.** Go to the [main page of this repo](../README.md), click the green
**Code** button, choose **Download ZIP**, and open the ZIP file. In Terminal, type `cd`
and a space, drag the `episode-01-first-ai-agent` folder into the Terminal window, and
press Enter.

**4. Install the library:**

```bash
uv venv --python 3.11
uv pip install -r requirements.txt
```

## Run it

Keep the Ollama app open, then type:

```bash
uv run agent.py
```

Try these questions:

- `What is 23 * 47 + 19?`
- `Read shopping.txt and tell me the total cost.`
- `What is written in budget.txt?` (this file does not exist, so the agent should say so)

Type `quit` to stop. Your agent may use slightly different words, and that is normal.

## What is in this folder

| File | What it is |
|---|---|
| `agent.py` | The full agent, the same code as in the video |
| `sample_files/` | The only folder the agent can read. Add your own text files here |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The one Python library you need |

## How it works

1. Your question and the list of tools go to the AI model.
2. The model either answers, or asks for a tool.
3. Python runs the tool and gives the result back to the model.
4. This repeats until the model has an answer, up to 8 rounds.

## Common problems

| Message | Fix |
|---|---|
| `No module named 'ollama'` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open the Ollama app, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |
| `command not found: uv` | Close Terminal and open it again |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
