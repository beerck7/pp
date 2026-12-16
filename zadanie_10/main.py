from pathlib import Path

from event_reader import load_events
from event_analysis import summarize_events


def main():
    path = Path(__file__).parent / "events.txt"

    try:
        events = load_events(path)
    except FileNotFoundError:
        print("File not found")
        return

    summary = summarize_events(events)
    for category, count in summary.items():
        print(f"{category}: {count}")


if __name__ == "__main__":
    main()