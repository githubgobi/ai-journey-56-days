# Day 03: Keyword-based intent detection

## Limitations

1. **"can you add milk?" → UNKNOWN** — doesn't start with a keyword. An LLM would understand this means ADD.
2. **Exact phrase matching** — "remind me to add milk" works, but "remind me please add milk" doesn't match because "remind me please" ≠ "remind me to".
3. **No parameters extracted** — "done 3" detects DONE but we still need to extract the number 3. (Tomorrow's task.)

## Why an LLM helps

- Understands natural language variations: "can you add milk?" → ADD
- Extracts meaning even when keywords are mixed: "please remind me to call mom" → ADD + parameter "mom"
- Learns from context: knows "show" can mean LIST

## New risks with an LLM

- Hallucination: might make up intents that don't exist
- Format inconsistency: returns `{"intent": "add"}` one time, `"ADD"` another
- **Still need validation code** to check output before using it