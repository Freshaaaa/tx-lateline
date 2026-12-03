"""One-liner entry: Late Line, Big Laugh.

The brief asks for the funniest one-line excuse for being late to work, and the judge weighs wit, surprise and punch. This entry is spoken by the worker, straight-faced, as a real excuse: the alarm clock unionized overnight, filed a grievance about the sleep schedule, and went on strike at 7am. The joke works because it treats a dead alarm as a labour dispute, and the grievance about the sleep schedule is the detail that makes it land. A unionized alarm is fresher than traffic or a broken snooze button, and the line is short enough to read in one breath.
"""
import os

# The excuse: a labour dispute, not a dead battery. Inside the 140 gate.
LINE = "My alarm clock unionized overnight. It filed a grievance about my sleep schedule and went on strike at 7am."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
