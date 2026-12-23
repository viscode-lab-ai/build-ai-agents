[← All episodes](../README.md)

# Episode 5: Build an Expense Tracker Agent

![Where is my money?](assets/thumbnail.png)

Type a normal sentence, and the agent from [Episode 4](../episode-04-agent-pdf) saves your expense in
a simple table file. Then ask for the total of the month. It runs on your own computer. There is no
account and no API key.

```text
You: I paid 599 for my phone bill
  [tool] add_expense {'amount': '599', 'category': 'bills', 'note': 'phone bill'}
  [saved] 599.00 bills: phone bill
Agent: Your expense of 599.00 rupees on bills (phone bill) has been saved.
You: What is my total this month?
  [tool] expense_report {'month': '2026-12'}
  [report] food: 250.00
  [report] travel: 80.00
  [report] bills: 599.00
  [report] Total for 2026-12: 929.00 rupees
```

## The main lesson

An AI model writes the next likely word. It does not work like a calculator. In one of our tests, it
wrote 2,880 in place of 28,800. So **let the AI understand your words, and let normal code do the maths.**

Python checks the amount, writes today's date, saves the line, and works out every total. The lines
`[saved]` and `[report]` come directly from Python, so you can compare them with the agent's answer.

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
and a space, then the path of the `episode-05-agent-expenses` folder, and press Enter.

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

1. `I spent 250 on groceries`
2. `I paid 80 for an auto and 599 for my phone bill`
3. `Rice costs 60 rupees a kilo` (Only a price. No expense should be saved.)
4. `What is my total this month?`

Your agent may use slightly different words, and that is normal.

## Your data

- The expenses are in `expenses.csv`, in this folder. You can open it in Excel or any other
  spreadsheet app. `expenses-example.csv` shows how it looks. Its data is made up.
- The date is always today's date.
- **To correct a wrong entry:** close the agent, open `expenses.csv` in Notepad or nano, change the
  line, and save. Excel can change how the dates are written, and then the report cannot read them.

## Stay safe

- `expenses.csv` shows how you spend money. Keep it private. Git ignores it, so it is not uploaded.
- Never type card numbers, PINs or passwords.
- The agent can misunderstand you. In our final test, 31 of 33 runs passed. In one of the others, we
  wrote "some money", and it guessed an amount. So look at the `[saved]` line every time.
- This is a simple tracker. It is not financial advice.

## What changed from Episode 4

| Part | Change |
|---|---|
| `expense_tools.py` | New file: checks the amount, saves an expense, and adds up a month |
| `RULES` | New lines about expenses |
| `remember` | Two new lines keep spending out of `memory.txt` |
| `TOOLS` | Now also lists `add_expense` and `expense_report` |
| `start_chat` | Tells the model today's date, so it understands "last month" |

## What is in this folder

| File | What it is |
|---|---|
| `agent.py` | The full agent, the same code as in the video |
| `expense_tools.py` | The two new expense tools |
| `pdf_tools.py` | The PDF tool from Episode 4 |
| `expenses-example.csv` | A made-up example of the table |
| `sample_files/` | Made-up files for the earlier skills |
| `models/` | Links to download the model. No model files are stored here |
| `requirements.txt` | The Python libraries you need |

## Common problems

| Problem | Fix |
|---|---|
| "The amount must be a number above 0" | Write the amount in digits, for example 250 or 99.50 |
| "Lines in expenses.csv are not readable" | A line was changed by hand. The date must look like 2026-01-31 |
| Permission error when saving | Close `expenses.csv` in Excel, then try again |
| `No module named ...` | Run `uv pip install -r requirements.txt` inside this folder |
| `Failed to connect to Ollama` | Open Ollama, then try again |
| `model 'qwen3.5:4b' not found` | Run `ollama pull qwen3.5:4b` |

AI can make mistakes, so always check important answers.

## Licence

The code is under the [MIT licence](../LICENSE). The model has its own licence, see
[models/README.md](models/README.md).
