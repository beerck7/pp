# 1. Interpretacja kodów diagnostycznych

# System diagnostyczny ARGO przypisuje każdemu zdarzeniu kod liczbowy określający jego znaczenie.

# | Kod                | Znaczenie |
# | 0                  | OK        |
# | 1, 2               | WARNING   |
# | 3, 4               | ERROR     |
# | 5                  | CRITICAL  |
# | Pozostałe wartości | UNKNOWN   |
# Napisz funkcję decode_status(code), która przyjmuje liczbę całkowitą i zwraca napis odpowiadający podanemu kodowi. Do wyboru odpowiedniego wyniku wykorzystaj instrukcję match. Kody o tym samym znaczeniu obsłuż w jednym bloku case.

# Dla poniższej listy wyświetl każdy kod oraz jego znaczenie.

# python
# codes = [0, 3, 1, 7, 5, 2, -1]
# Oczekiwany wynik:

# 0 - OK
# 3 - ERROR
# 1 - WARNING
# 7 - UNKNOWN
# 5 - CRITICAL
# 2 - WARNING
# -1 - UNKNOWN


# def decode_status(code):
#     match code:
#         case 0:
#             return "OK"
#         case 1|2:
#             return "WARNING"
#         case 3|4:
#             return "ERROR"
#         case 5:
#             return "CRITICAL"
#         case _:
#             return "UNKNOWN"
        
# codes = [0, 3, 1, 7, 5, 2, -1]

# for code in codes:
#     print(f"{code} - {decode_status(code)}")
    
    
# 2. Wczytywanie poprawnej wartości

# Operator systemu ARGO ustala maksymalną liczbę prób nawiązania połączenia z modułem. Wartość ta musi być liczbą całkowitą z przedziału od 1 do 10 włącznie.

# Napisz funkcję read_attempts(), która pobiera wartość od użytkownika i zwraca ją jako liczbę całkowitą.

# Jeśli podanej wartości nie można zamienić na liczbę całkowitą, wyświetl Invalid number.
# Jeśli liczba znajduje się poza dopuszczalnym przedziałem, wyświetl Value out of range.
# W obu przypadkach ponownie poproś użytkownika o podanie wartości. Wykorzystaj instrukcję try i obsłuż wyjątek ValueError.

# Przykładowy przebieg programu:

# Enter attempts: five
# Invalid number
# Enter attempts: 12
# Value out of range
# Enter attempts: 3
# Number of attempts: 3
# Ostatni komunikat wyświetl w kodzie wywołującym funkcję.



# def read_attempts():
#     while True:
#         value = input("Enter attempts: ")
#         try:
#             attempts = int(value)
#         except ValueError:
#             print("Invalid number")
#             continue

#         if attempts < 1 or attempts > 10:
#             print("Value out of range")
#         else:
#             return attempts


# attempts = read_attempts()
# print(f"Number of attempts: {attempts}")

# 3. Własny moduł do analizy pomiarów

# Utwórz moduł measurements.py zawierający dwie funkcje:

# average(readings) – zwraca średnią arytmetyczną pomiarów znajdujących się na liście. Dla pustej listy zwraca None.
# count_outside(readings, low, high) – zwraca liczbę pomiarów znajdujących się poza przedziałem domkniętym [low, high]. .
# Następnie utwórz plik main.py, zaimportuj w nim moduł measurements za pomocą import i wywołaj obie funkcje dla poniższych danych.

# readings = [18, 25, 30, 42, 15, 20]

# Przyjmij, że dopuszczalny przedział pomiarów wynosi od 18 do 30 włącznie.

# Oczekiwany wynik:

# Average: 25.0
# Outside range: 2

# Kod testujący funkcje umieść w funkcji main() w pliku main.py.


# import measurements

# readings = [18, 25, 30, 42, 15, 20]

# print(f"Average: {measurements.average(readings)}")
# print(f"Outside of range: {measurements.count_outside(readings, 18,30)}")

# 4. Obsługa poleceń operatora

# System ARGO przechowuje listę aktualnie aktywnych modułów.

# modules = ["probe", "camera", "antenna", "relay"]

# Napisz funkcję execute_command(modules, command), która w zależności od otrzymanego polecenia wykonuje odpowiednią operację.

# | Polecenie | Działanie                                                    |
# | LIST      | Wyświetla nazwy wszystkich modułów, każdą w osobnym wierszu. |
# | COUNT     | Wyświetla liczbę modułów.                                    |
# | FIRST     | Wyświetla nazwę pierwszego modułu.                           |
# | LAST      | Wyświetla nazwę ostatniego modułu.                           |
# | CLEAR     | Usuwa wszystkie elementy z przekazanej listy.                |
# Jeżeli lista jest pusta, polecenia LIST, FIRST i LAST powinny powodować wyświetlenie komunikatu No active modules. Dla nieznanego polecenia wyświetl Unknown command.

# Do obsługi poleceń wykorzystaj instrukcję match. Zignoruj wielkość liter oraz białe znaki na początku i końcu polecenia.

# Przetestuj funkcję, wykonując kolejno wszystkie polecenia z poniższej listy na tej samej liście modułów.

# commands = ["count", " FIRST ", "last", "test", "clear", "LIST", "COUNT"]

# Oczekiwany wynik:

# 4
# probe
# relay
# Unknown command
# No active modules
# 0

# def execute_command(modules, command):
#     command = command.strip().lower()
#     match command:
#         case "list":
#             if len(modules) == 0:
#                 print("No active modules")
#             else:
#                 for module in modules:
#                     print(module)
#         case "count":
#             print(len(modules))
#         case "first":
#             if len(modules) == 0:
#                 print("No active modules")
#             else:
#                 print(modules[0])
#         case "last":
#             if len(modules) == 0:
#                 print("No active modules")
#             else:
#                 print(modules[-1])
#         case "clear":
#             modules.clear()
#         case _:
#             print("Unknown command")


# commands = ["count", " FIRST ", "last", "test", "clear", "LIST", "COUNT"]
# modules = ["probe", "camera", "antenna", "relay"]

# for command in commands:
#     execute_command(modules, command)

# 5. Odczyt uszkodzonych danych pomiarowych

# Plik voltages.txt zawiera pomiary napięcia zapisane po jednym w każdym wierszu. W wyniku zakłóceń transmisji część danych została uszkodzona.

# 12.5
# ERROR
# 11.8

# 13.2
# 12,4
# -0.5
# N/A
# Napisz funkcję load_voltages(path), która odczyta plik i zwróci listę poprawnie wczytanych liczb zmiennoprzecinkowych.

# Pomiń puste wiersze oraz wiersze zawierające tylko białe znaki.
# Każdą pozostałą wartość spróbuj zamienić na liczbę za pomocą float().
# W przypadku wystąpienia wyjątku ValueError wyświetl numer wiersza oraz błędną wartość i kontynuuj odczyt pliku.
# Numeruj wiersze od 1, uwzględniając również puste wiersze.

# W kodzie wywołującym funkcję obsłuż wyjątek FileNotFoundError. Jeśli plik nie istnieje, wyświetl komunikat File not found.

# Dla podanych danych oczekiwany wynik to:

# Invalid reading in line 2: ERROR
# Invalid reading in line 6: 12,4
# Invalid reading in line 8: N/A
# [12.5, 11.8, 13.2, -0.5]
# Sprawdź również działanie programu po zmianie nazwy pliku wejściowego na nazwę nieistniejącego pliku.


# def load_voltages(path):
#     voltages = []
#     with open(path, encoding="utf-8") as file:
#         for line_number, line in enumerate(file, start=1):
#             value = line.strip()
#             if not value:
#                 continue
#             try:
#                 voltages.append(float(value))
#             except ValueError:
#                 print(f"Invalid reading in line: {line_number}: {value}")
#     return voltages


# def main():
#     try:
#         voltages = load_voltages("voltages.txt")
#     except FileNotFoundError:
#         print("File not found")
#     else:
#         print(voltages)
    
    
# if __name__ == "__main__":
#     main()

# 6. Statystyki transmisji danych

# Plik transmissions.csv zawiera informacje o liczbie wysłanych pakietów oraz liczbie pakietów, których odbiór został potwierdzony.

# module,sent,received
# probe,100,95
# camera,80,80
# antenna,0,0
# relay,50,ERROR
# sensor,40,30
# Napisz funkcję calculate_losses(path), która odczyta dane za pomocą i zwróci słownik, w którym kluczem jest nazwa modułu, a wartością procent utraconych pakietów.

# Procent utraconych pakietów oblicz według wzoru:

# loss=sent−receivedsent⋅100

# Podczas przetwarzania każdego wiersza obsłuż dwa rodzaje wyjątków:

# ValueError – jeśli którejś z wartości liczbowych nie można zamienić na liczbę całkowitą, wyświetl nazwę modułu i komunikat Invalid data.
# ZeroDivisionError – jeśli nie można obliczyć procentu utraconych pakietów z powodu dzielenia przez zero, wyświetl nazwę modułu i komunikat No packets sent.
# W obu przypadkach pomiń dany moduł i kontynuuj przetwarzanie pliku. Dodanie wyniku do słownika umieść w bloku else instrukcji try.

# Możesz założyć, że każdy moduł występuje w pliku tylko raz, a poprawnie zapisane liczby spełniają warunek 0 <= received <= sent.

# Dla podanych danych oczekiwany wynik to:

# antenna - No packets sent
# relay - Invalid data
# {'probe': 5.0, 'camera': 0.0, 'sensor': 25.0}


import csv
from pathlib import Path


def calculate_losses(path):
    losses = {}
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            module = row["module"]
            try:
                sent = int(row["sent"])
                received = int(row["received"])
                loss = (sent - received) * 100 / sent
            except ValueError:
                print(f"{module} - Invalid data")
            except ZeroDivisionError:
                print(f"{module} - No packets sent")
            else:
                losses[module] = loss
    return losses


def main():
    path = Path(__file__).parent / "transmissions.csv"
    try:
        print(calculate_losses(path))
    except FileNotFoundError:
        print("File not found")


if __name__ == "__main__":
    main()
    