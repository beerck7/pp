with open("argo_messages.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        if linia.strip() == "":
            continue
        pola = linia.split(";")
        modul = pola[0].strip()
        komunikat = pola[1].strip()
        if komunikat.upper().startswith("WARNING:"):
            print(f"{modul} - {komunikat}")
