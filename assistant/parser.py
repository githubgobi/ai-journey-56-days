"""Day 03 Part 1: Normalize messy text."""


def normalize(text: str) -> str:
    """Clean up user text: lowercase, trim, collapse spaces, remove trailing punctuation."""
    text = text.lower()                    # "  ADD   Buy Milk!! " → "  add   buy milk!! "
    text = text.strip()                    # Remove spaces at start/end → "add   buy milk!! "
    text = " ".join(text.split())          # Collapse multiple spaces → "add buy milk!! "
    text = text.rstrip(".!?")              # Remove trailing punctuation → "add buy milk"
    return text


if __name__ == "__main__":
    # Test with 5 messy inputs
    inputs = [
        "  Add   Buy Milk!! ",
        "SHOW tasks?",
        "   DONE  3   ",
        "Delete!!!",
        "help   me"
    ]
    
    for text in inputs:
        result = normalize(text)
        print(f"{text!r:30} → {result!r}")