import csv


def load_events(path):
    events = []
    with open(path, "r", encoding="utf-8") as plik:
        numer = 0
        for linia in plik:
            numer += 1
            linia = linia.strip()
            if linia == "":
                continue
            pola = linia.split(";")
            if len(pola) != 2:
                print(f"Blad w wierszu {numer}: {linia}")
                continue
            module = pola[0].strip()
            status = pola[1].strip()
            events.append((module, status))
    return events


def count_missed(events):
    missed = {}
    for module, status in events:
        if status == "NO REPLY":
            missed[module] = missed.get(module, 0) + 1
    return missed


def save_report(path, missed):
    with open(path, "w", encoding="utf-8", newline="") as plik:
        writer = csv.writer(plik)
        writer.writerow(["module", "missed"])
        for module, ile in missed.items():
            writer.writerow([module, ile])


def show_problems(path):
    with open(path, "r", encoding="utf-8", newline="") as plik:
        reader = csv.DictReader(plik)
        for wiersz in reader:
            if int(wiersz["missed"]) >= 2:
                print(wiersz["module"])


events = load_events("argo_log.txt")
print(events)
print(f"Liczba krotek: {len(events)}")
missed = count_missed(events)
save_report("argo_report.csv", missed)
show_problems("argo_report.csv")
