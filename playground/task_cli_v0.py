"""Day 02: an in-memory task list you drive from a menu."""


def add_task(tasks: list[dict], seen_titles: set[str], title: str) -> dict | None:
    title = title.strip()

    if not title:
        print("Title cannot be empty.")
        return None

    # A set answers "have I seen this?" instantly; the list would need a full scan
    if title.lower() in seen_titles:
        print(f'"{title}" already exists.')
        return None

    task = {"title": title, "done": False}
    tasks.append(task)
    seen_titles.add(title.lower())
    print(f'Added "{title}".')
    return task


def list_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("No tasks yet.")
        return

    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def mark_done(tasks: list[dict], number: int) -> bool:
    # Users count from 1, the list counts from 0. Check the range ourselves,
    # because tasks[-1] would silently pick the last task instead of failing.
    if number < 1 or number > len(tasks):
        print(f"There is no task {number}.")
        return False

    tasks[number - 1]["done"] = True
    print(f'Marked "{tasks[number - 1]["title"]}" as done.')
    return True


def read_number(prompt: str) -> int | None:
    try:
        return int(input(prompt))
    except ValueError:
        print("Please enter a number.")
        return None


def main() -> None:
    tasks: list[dict] = []
    seen_titles: set[str] = set()

    while True:
        print("\n1 Add · 2 List · 3 Done · 4 Quit")
        choice = read_number("Choose: ")

        if choice is None:
            continue
        elif choice == 1:
            add_task(tasks, seen_titles, input("Title: "))
        elif choice == 2:
            list_tasks(tasks)
            pending = [task["title"] for task in tasks if not task["done"]]
            print(f"Pending: {', '.join(pending) if pending else 'none'}")
        elif choice == 3:
            number = read_number("Task number: ")
            if number is not None:
                mark_done(tasks, number)
        elif choice == 4:
            print("Bye!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
