import csv


def find_high_failure_rates(path, threshold):
    wynik = []
    with open(path, "r", encoding="utf-8", newline="") as plik:
        reader = csv.DictReader(plik)
        for wiersz in reader:
            tested = int(wiersz["tested"])
            failed = int(wiersz["failed"])
            if tested == 0:
                continue
            procent = failed / tested * 100
            if procent >= threshold:
                wynik.append((wiersz["module"], procent))
    return wynik


print(find_high_failure_rates("test_results.csv", 25))
