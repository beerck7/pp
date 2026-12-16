ostatni = input("Podaj czas ostatniego kontaktu: ")
teraz = input("Podaj biezacy czas: ")

print(ostatni + teraz)

try:
    print(teraz - ostatni)
except TypeError:
    print("Nie da sie odjac tekstow")

ostatni = int(ostatni)
teraz = int(teraz)
roznica = teraz - ostatni
print(f"Od ostatniego kontaktu minelo {roznica} sekund")
