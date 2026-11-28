# Day 02: Python fundamentals

| Python | PHP | When to use |
|---|---|---|
| `list` `["a", "b"]` | Indexed array `["a", "b"]` | Order matters or duplicates are allowed, e.g. `tasks` in the CLI, numbered 1, 2, 3 |
| `dict` `{"title": "x", "done": False}` | Associative array `["title" => "x", "done" => false]` | You look things up by a name, e.g. one task's `title` and `done` fields |
| `set` `{"a", "b"}` | `array_unique()`, but built in | Items must be unique and you only ask "is it in there?", e.g. `seen_titles` for the duplicate check |
| `None` | `null` | "No value yet" or "nothing found", e.g. `add_task()` returns `None` when it rejects a title |

## Gotchas from today

- `"0"` is falsy in PHP but truthy in Python. Only `""`, `0`, `None`, `[]`, `{}` and `set()` are falsy.
- An empty set is `set()`, not `{}`. `{}` makes an empty dict.
- `tasks[-1]` doesn't raise an error. It returns the last item, so check ranges yourself.
- Catch `ValueError`, not a bare `except:`. A bare `except:` also swallows Ctrl+C and real bugs.
- Never write `def add(item, items=[])`. The same list is reused on every call. Use `items=None`, then `items = items or []` inside the function.
