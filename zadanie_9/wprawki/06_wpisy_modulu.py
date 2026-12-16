def find_messages(path, module_name):
    wynik = []
    with open(path, "r", encoding="utf-8") as plik:
        for linia in plik:
            pola = linia.split(";")
            modul = pola[0].strip()
            komunikat = pola[1].strip()
            if modul == module_name:
                wynik.append(komunikat)
    return wynik


print(find_messages("messages.txt", "probe"))
print(find_messages("messages.txt", "relay"))
