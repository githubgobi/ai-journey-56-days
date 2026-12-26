"""Day 03 Part 1: Normalize messy text."""


def normalize(text: str) -> str:
    """Clean up user text: lowercase, trim, collapse spaces, remove trailing punctuation."""
    text = text.lower()                    # "  ADD   Buy Milk!! " → "  add   buy milk!! "
    text = text.strip()                    # Remove spaces at start/end → "add   buy milk!! "
    text = " ".join(text.split())          # Collapse multiple spaces → "add buy milk!! "
    text = text.rstrip(".!?")              # Remove trailing punctuation → "add buy milk"
    return text

def detect_intent(text: str) -> str:
    """Detect the intent of the user text based on keywords."""
    normalized_text = normalize(text)

    # build a list of (phrase, intent) tuples, sorted by length  (longest first)
    phrases = [(phrase, intent) for intent, keywords in INTENT_KEYWORDS.items() for phrase in keywords]
    phrases.sort(key=lambda x: len(x[0]), reverse=True)

    for phrase, intent in phrases:
        # Match only if text starts with phrase  and followed by space or end
        if normalized_text.startswith(phrase + " ") or normalized_text == phrase:
            return intent
    return "UNKNOWN"

if __name__ == "__main__":
    # Test with 5 messy inputs
    inputs = [
        "remind me to call amma",    # ADD
        "add milk",                  # ADD
        "show my tasks",             # LIST
        "can you add milk?",         # UNKNOWN (doesn't start with keyword)
        "done 3",                    # DONE
        "DELETE task 1",             # DELETE
        "help me please",            # HELP
        "exit"                       # EXIT
    ]

    INTENT_KEYWORDS = {
        'ADD': ['add', 'remaind me to', 'create','new'],
        'LIST': ['show my tasks', 'list', 'display', 'view', 'show'],
        'DONE': ['done', 'complete', 'finish', 'mark as done'],
        'DELETE': ['delete', 'remove', 'discard'],
        'HELP': ['help', 'assist', 'support', 'guide',  '?'],
        'EXIT': ['exit', 'quit', 'close', 'bye'],
        'UPDATE': ['update', 'modify', 'change', 'edit', 'rename'],
    }

    print("Testing detect intent():\n")
    
    for text in inputs:
        result = normalize(text)
        intent = detect_intent(text)
        print(f"{text!r:30} → {result!r} (Intent: {intent})")