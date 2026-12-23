"""Find the right pages in a PDF file."""
import re
from pathlib import Path

from pypdf import PdfReader

FOLDER = Path(__file__).resolve().parent / "sample_files"
MOST_PAGES = 3  # never send more pages than this
MOST_TEXT = 2000  # letters from each page
# Words that are in almost every question, so they do not help
SMALL = set("a an the is are was be do does can i we you my our it in on at of "
            "to for and or if how what when where which who much many there "
            "any from with this that not per tell me about pdf file".split())


def words(text):
    """The important words of a text. Fees and fee count as the same."""
    found = re.findall(r"[a-z0-9]+", text.lower())
    return {word.rstrip("s") for word in found if word not in SMALL}


def read_pages(path):
    """The text of every page, one after another."""
    return [page.extract_text() for page in PdfReader(path).pages]


def search_pdf(filename: str, question: str) -> str:
    """Find the pages of a PDF file that match a question.

    Args:
        filename: the name of the PDF file, for example notes.pdf
        question: the user's full question, in the user's own words
    """
    path = (FOLDER / filename).resolve()
    if not path.is_relative_to(FOLDER):
        return "Error: that file is outside sample_files"
    if path.suffix.lower() != ".pdf":
        return "Error: that is not a PDF file"
    if not path.exists():
        return "Error: file not found"
    try:
        pages = read_pages(path)
    except Exception:  # a PDF can be locked or broken in many ways
        return "Error: cannot read this PDF. It may be locked or damaged"
    if not any(text.strip() for text in pages):
        return "Error: no text found. This PDF may be a scan, only pictures"

    wanted = words(question)
    scores = []
    for number, text in enumerate(pages, start=1):
        score = len(wanted & words(text))  # how many words match
        if score:
            scores.append((score, number, text))
    scores.sort(key=lambda item: -item[0])  # the best page first
    if not scores:
        return "No page has these words. Tell the user it was not found."
    best = scores[:MOST_PAGES]
    print("  [pages]", *[number for _, number, _ in best])
    parts = [f"Page {number}:\n{text[:MOST_TEXT]}\nSource: page {number}"
             for _, number, text in best]
    return "\n\n".join(parts + ["The user needs the page to check. "
                                "End with Source: page number"])
