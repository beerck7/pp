moduly = ["probe", "camera", "antenna"]

with open("active_modules.txt", "w", encoding="utf-8") as plik:
    for modul in moduly:
        plik.write(modul + "\n")
