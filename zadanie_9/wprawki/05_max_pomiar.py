def load_temperatures(path):
    temperatury = []
    with open(path, "r", encoding="utf-8") as plik:
        for linia in plik:
            linia = linia.strip()
            if linia == "":
                continue
            temperatury.append(int(linia))
    return temperatury


temperatury = load_temperatures("temperatures.txt")

if len(temperatury) == 0:
    print("No readings")
else:
    print(max(temperatury))
