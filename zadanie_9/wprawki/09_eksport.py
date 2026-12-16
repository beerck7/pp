import csv


def export_alerts(input_path, output_path, limit):
    with open(input_path, "r", encoding="utf-8") as wejscie:
        with open(output_path, "w", encoding="utf-8", newline="") as wyjscie:
            writer = csv.writer(wyjscie)
            writer.writerow(["module", "reading"])
            for linia in wejscie:
                pola = linia.strip().split(";")
                modul = pola[0]
                pomiar = int(pola[1])
                if pomiar >= limit:
                    writer.writerow([modul, pomiar])


export_alerts("readings.txt", "alerts.csv", 80)
