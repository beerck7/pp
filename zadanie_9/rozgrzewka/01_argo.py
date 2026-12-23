import csv


def count_missed_replies(events):
    missed_by_module = {}

    for module, status in events:
        if status == "NO REPLY":
            missed_by_module[module] = missed_by_module.get(module, 0) + 1

    return missed_by_module


def load_events(path):
    events = []

    with open(path, "r", encoding="utf-8") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            text = line.strip()
            if not text:
                continue

            fields = text.split(";")
            if len(fields) != 2:
                print(f"Line {line_number}: expected two fields")
                continue

            module, status = fields
            module = module.strip()
            status = status.strip()

            if not module or status not in ("OK", "NO REPLY"):
                print(f"Line {line_number}: invalid module or status")
                continue

            events.append((module, status))

    return events


def save_report(path, counts):
    with open(path, "w", encoding="utf-8", newline="") as report_file:
        writer = csv.writer(report_file)
        writer.writerow(["module", "missed_replies"])

        for module, count in counts.items():
            writer.writerow([module, count])


def show_alerts(path, threshold=2):
    with open(path, "r", encoding="utf-8", newline="") as report_file:
        for row in csv.DictReader(report_file):
            module = row["module"]
            missed = int(row["missed_replies"])

            if missed >= threshold:
                print(f"{module}: {missed} missed replies")


log_path = "argo_log.txt"
report_path = "argo_report.csv"

try:
    events = load_events(log_path)
except FileNotFoundError:
    print(f"Log file not found: {log_path}")
else:
    print(events)
    print(f"Liczba krotek: {len(events)}")
    counts = count_missed_replies(events)
    save_report(report_path, counts)
    show_alerts(report_path)
