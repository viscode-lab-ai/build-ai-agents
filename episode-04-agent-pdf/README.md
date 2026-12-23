[← All episodes](../README.md)

# Episode 4: Chat with Your PDF Files

![Ask your PDF](assets/thumbnail.png)

The agent from [Episode 3](../episode-03-agent-search) can now answer questions about a PDF file.
It also says on which page it found the answer, so you can check it. The PDF is read on your own
computer. There is no account and no API key.

```text
You: In society.pdf, when does the gym close on Sunday?
  [tool] search_pdf {'filename': 'society.pdf', 'question': 'when does the gym close on Sunday'}
  [pages] 6 3 5
Agent: On Sunday, the gym is open only in the morning, from 7 am to 11 am. So it closes at 11 am on Sunday.

Source: page 6
```

## How it finds the page

A model can read only a limited amount at one time. This is called the **context window**. So we do
not send the whole PDF. Our code gives each page a score, by counting the important words that match
the question. Only the best three pages go to the model.

This is a **simple word search**. If you ask about a "fitness centre" and the page says "gym", it can
miss the page.

## What your computer needs

- Windows 10 (version 22H2) or newer, macOS 14 or newer, or Linux
- About 10 GB of free space
- Memory: in our test the model used about 5 GB. A slower computer can still work, but it takes
  longer to answer.
- Internet for the setup

Recorded and tested on a Mac. The Windows and Linux commands come from the official guides.

## Setup

If you finished Episode 1, 2 or 3, you already have Ollama, the model and uv. Do only steps 1, 4 and 5.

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
and a space, then the path of the `episode-04-agent-pdf` folder, and press Enter.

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

1. `In society.pdf, when does the gym close on Sunday?`
2. `What is the monthly fee for a two bedroom flat, and how much is that in one year?`
3. `Is there a tennis court?` (The PDF does not say. The agent should tell you that.)

To use your own PDF, put it in the `sample_files` folder, and write its name in your question.
Your agent may use slightly different words, and that is normal.

## Stay safe

- Your PDF file is not uploaded. But the agent can still make a mistake. Open the page and check it
  yourself, above all for medical, legal or money matters.
- Text in a PDF can try to trick an agent. The rules tell ours to treat it only as information.
  That helps, but no agent is perfect.

## What changed from Episode 3

| Part | Change |
|---|---|
| `pdf_tools.py` | New file: reads the PDF, scores the pages, and returns the best three |
| `RULES` | New lines for PDF questions. `read_file` is now only for text files |
| `TOOLS` | Now also lists `search_pdf` |
| `num_ctx` in `ask()` | Sets the context window to 8192 tokens |
| `PAGE_NOTE` and `remind` | If the model forgets the page number, our code asks once more |

## What is in this folder

| File | What it is |
|---|---|
| `agent.py` | The full agent, the same code as in the video |
| `pdf_tools.py` | The new PDF tool |
| `sample_files/society.pdf` | 12 pages of rules from a made-up housing society |
| `sample_files/scan.pdf` | A scanned page, to see the common mistake |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

## Common problems

| Problem | Fix |
|---|---|
| "No text found" | The PDF is a scan, so it is only a picture. Use a PDF where you can select a word |
| "It may be locked" | The PDF has a password. Use a copy without one |
| "File not found" | Put the PDF in `sample_files`, and check its name |
| The agent does not find the answer | Use the same words as the PDF |
| `No module named ...` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
