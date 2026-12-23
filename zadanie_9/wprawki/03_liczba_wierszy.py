ile = 0
with open("modules.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        ile += 1

print(ile)
