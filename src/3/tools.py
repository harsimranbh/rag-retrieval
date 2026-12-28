from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "knowledge.txt"
)


def calculator(a: float, b: float, operation: str):
    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            return "Error: Division by zero"

        return a / b

    return "Error: Unsupported operation"

def discount(price: float, percentage: float):
    """Return the discounted price, it needs to be subtracted from the original price to get the final price after discount."""
    if price < 0 or percentage < 0 or percentage > 100:
        return "Error: Invalid input"

    return price * percentage / 100

def search_file(query: str):
    if not DATA_FILE.exists():
        return "Knowledge file not found"

    text = DATA_FILE.read_text(encoding="utf-8")

    matches = [
        line.strip()
        for line in text.splitlines()
        if query.lower() in line.lower()
    ]

    return "\n".join(matches[:5]) or "No matches found"