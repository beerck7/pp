# wyniki = [("Ola", 5), ("Jan", 8), ("Ola", 4), ("Ewa", 3), ("Jan", 1)]
# punkty = {}
# for name,wynik in wyniki:
#     punkty[name] = punkty.get(name,0)+wynik
# najlepszy = max(punkty.values())
# for name,wynik in punkty.items():
#     if wynik == najlepszy:
#         print(name, wynik)


# def load_readings(path):
#     wynik = []
#     with open(path, "r", encoding="utf-8") as plik:
#         for numer, linia in enumerate(plik, start=1):
#             linia = linia.strip()
#             if linia == "":
#                 continue
#             try:
#                 nazwa, pomiar = linia.split(";")
#                 wynik.append((nazwa, int(pomiar)))
#             except ValueError:
#                 print(f"Bledny wiersz {numer}")
#     return wynik


# print(load_readings("pomiary.txt"))
            
# def average_by_module(readings):
#     sumy = {}
#     liczniki = {}
#     for nazwa, pomiar in readings:
#         sumy[nazwa] = sumy.get(nazwa, 0 )+ pomiar
#         liczniki[nazwa] = liczniki.get(nazwa, 0 ) +1

#     srednie = {}
#     for nazwa in sumy:
#         srednie[nazwa] = sumy[nazwa] / liczniki[nazwa]
#     return srednie


# readings = [("probe", 78), ("camera", 85), ("probe", 92)]
# print(average_by_module(readings))


# def ocen(kod):
#     match kod:
#         case 0:
#             return "OK"
#         case 1 | 2:
#             return "WARNING"
#         case 3:
#             return "ERROR"
#         case _:
#             return "UNKNOWN"
# kody = [0, 2, 3, 7]
# for kod in kody:
#     print(f"{kod} - {ocen(kod)}")


import csv

# with open("oceny.csv", "w", encoding="utf-8", newline="") as plik:
#     writer = csv.writer(plik)
#     writer.writerow(["imie", "ocena"])   # nagłówek
#     writer.writerow(["Ola", 5])          # jeden wiersz = jedna lista

# with open("oceny.csv", "r", encoding="utf-8", newline="") as plik:
#     for row in csv.DictReader(plik):
#         print(row["imie"], int(row["ocena"]))

# srednie = {"probe": 85.0, "camera": 60.5, "relay": 91.0}

# def save_report(path, srednie):
#     with open(path, "w", encoding="UTF-8", newline="") as plik:
#         writer = csv.writer(plik)
#         writer.writerow(["module","average"])
#         for modul,average in srednie.items():
#             writer.writerow([modul, average])

# def show_high(path, limit):
#     with open(path, "r", encoding="utf-8", newline="") as plik:
#         for row in csv.DictReader(plik):
#             if float(row["average"]) >= limit:
#                 print(row["module"], float(row["average"]))

# srednie = {"probe": 85.0, "camera": 60.5, "relay": 91.0}
# save_report("raport.csv", srednie)
# show_high("raport.csv", 80)

# def load_tests(path):
#     lista = []
#     with open(path, "r", encoding="utf-8", newline="") as plik:
#         for number, linia in enumerate(plik, start = 1):
#             linia = linia.strip()
#             if linia == "":
#                 continue
#             try:
#                 modul, status = linia.split(";")
#             except ValueError:
#                 print(f"Invalid line {number}")
#                 continue
#             if status not in ("OK", "FAIL"):
#                 print(f"Invalid line {number}")
#                 continue
#             lista.append((modul, status))
#     return lista

# def count_failures(tests):
#     fails = {}
#     for name, value in tests:
#         if value.upper() == "FAIL":
#             fails[name] = fails.get(name, 0) + 1
#     return fails

# def main():
#     try:
#         tests = load_tests("testy.txt")
#     except FileNotFoundError:
#         print("File not found")
#         return
#     fails = count_failures(tests)
#     for name, liczba in fails.items():
#         print(name, liczba)


# if __name__ == "__main__":
#     main()

# def failure_rates(tests):
#     wszystkie = {}
#     faile = {}
#     for name, value in tests:
#         wszystkie[name] = wszystkie.get(name,0) +1
#         if value == "FAIL":
#             faile[name] = faile.get(name, 0) + 1
#         # 1. dodaj 1 do wszystkie[name] (zawsze)
#         # 2. jeśli value to "FAIL", dodaj 1 do faile[name]

#     procenty = {}
#     for name in wszystkie:
#         procenty[name] = faile.get(name, 0) / wszystkie[name] *100
#         # 3. procenty[name] = faile / wszystkie * 100
#     return procenty


# def summarize_events(events):
#     summary = {"INFO": 0, "WARNING": 0, "ERROR": 0, "UNKNOWN": 0}

#     for module, code in events:
#         match code:
#             case 0:
#                 category = "INFO"
#             case 1 | 2:
#                 category = "WARNING"
#             case 3:
#                 category = "ERROR"
#             case 4 | 5:
#                 category = "CRITICAL"
#             case _:
#                 category = "UNKNOWN"
#         summary[category] += 1

#     return summary



# def find_messages(path, module_name):
#     wynik = {}
#     with open(path, "r", encoding="utf-8") as plik:
#         for linia in plik:
#             if linia.strip() == "":                      # pomija puste wiersze
#                 continue
#             pola = linia.split(";")
#             modul = pola[0].strip().lower()              # "PROBE" -> "probe"
#             komunikat = pola[1].strip()
#             if modul == module_name.strip().lower():     # to samo po drugiej stronie
#                 wynik[modul] = wynik.get(modul, 0) +1
#     return wynik

# ile = {}
# for s in ["OK", "FAIL", "OK"]:
#     ile[s] = ile.get(s,0) + 1


    


# odczyty = [("A", 68), ("B", 72), ("A", 75), ("B", 71), ("C", 60)]


# def max_by_device(odczyty):
#     maks = {}
#     for nazwa, temp in odczyty:
#         if nazwa not in maks or temp>maks[nazwa]:
#             maks[nazwa] = temp
#     return maks


# print(max_by_device(odczyty))
# # {'A': 75, 'B': 72, 'C': 60}

# def alarms(odczyty, limit):
#     lista = []
#     for nazwa, temp in odczyty:
#         if temp >= limit and nazwa not in lista:
#             lista.append(nazwa)
#     return lista


odczyty = [("A", 70), ("B", 72), ("A", 75), ("B", 71), ("C", 60)]


def count_alarms(odczyty, limit):
    slownik = {}
    for nazwa, temp in odczyty:
        if temp > limit:
            slownik[nazwa] = slownik.get(nazwa, 0) + 1
    return slownik
    # 2. pętla po liście krotek: nazwa, temp
        # 3. jeśli temp przekracza limit
            # 4. dodaj 1 pod tą nazwą
    # 5. zwróć słownik


print(count_alarms(odczyty, 70))
# {'B': 2, 'A': 1}