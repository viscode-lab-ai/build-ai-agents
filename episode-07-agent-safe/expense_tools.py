"""Save expenses in a table, and add them up. Python does all the maths."""
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

FILE = Path(__file__).resolve().parent / "expenses.csv"
CATEGORIES = ["food", "travel", "bills", "shopping", "other"]
MOST = 1000000  # rupees. A bigger amount is probably a typing mistake


def read_amount(text):
    """Turn text like 250 or 99.50 into exact money, or stop with an error."""
    text = str(text).replace(",", "").strip().removesuffix("/-")
    try:
        amount = Decimal(text).quantize(Decimal("0.01"))  # rupees and paise
        if 0 < amount <= MOST:
            return amount
    except InvalidOperation:  # not a number
        pass
    raise ValueError(f"the amount must be a number above 0, up to {MOST}. "
                     "Nothing was saved")


def add_expense(amount: str, category: str, note: str) -> str:
    """Save money that the user has already spent or paid.

    Only for sentences like "I spent" or "I paid". If the user only tells you
    a price, like "milk costs 30 a litre", do not use this tool.

    Args:
        amount: the number the user wrote, for example 250 or 99.50. Keep a
            minus sign. If the user gave no number, ask. Never guess it
        category: food, travel, bills, shopping or other
        note: what the money was spent on, in a few words
    """
    amount = read_amount(amount)
    category = category.strip().lower()
    if category not in CATEGORIES:
        category = "other"
    note = " ".join(note.split())[:80]  # one line, not too long
    if note.startswith(("=", "+", "-", "@")):
        note = "'" + note  # so a spreadsheet cannot run it as a formula
    new = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as file:
        table = csv.writer(file)
        if new:
            table.writerow(["date", "amount", "category", "note"])
        table.writerow([date.today(), amount, category, note])
    print(f"  [saved] {amount} {category}: {note}")
    return (f"Saved {amount} rupees, {category}, {note}. Tell the user. It "
            "cannot be changed here, only by hand in expenses.csv.")


def expense_report(month: str = "") -> str:
    """Get the total of all expenses in one month, and of each category.

    Args:
        month: year and month, for example 2026-03. Empty means this month
    """
    month = month.strip() or f"{date.today():%Y-%m}"
    try:
        date.fromisoformat(month + "-01")
    except ValueError:
        return "Error: write the month like 2026-03"
    totals, bad = {}, 0
    if FILE.exists():
        with FILE.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    day = date.fromisoformat(row["date"])
                    amount = read_amount(row["amount"])
                except (ValueError, TypeError, KeyError):
                    bad += 1  # a line that was changed by hand and is broken
                    continue
                if f"{day:%Y-%m}" == month:
                    name = row["category"]
                    totals[name] = totals.get(name, 0) + amount
    lines = [f"{name}: {total}" for name, total in totals.items()]
    lines.append(f"Total for {month}: {sum(totals.values())} rupees")
    if bad:
        lines.append(f"Warning: {bad} lines in expenses.csv are not readable")
    print(*[f"  [report] {line}" for line in lines], sep="\n")
    return "\n".join(lines)
