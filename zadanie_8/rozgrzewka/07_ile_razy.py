nazwy = ["probe", "antenna", "probe", "probe", "scanner"]
liczniki = {}

for nazwa in nazwy:
    liczniki[nazwa] = liczniki.get(nazwa, 0) + 1

for nazwa, ile in liczniki.items():
    print(nazwa, ile)

print(liczniki)
print(f"camera: {liczniki.get('camera', 0)}")
print(liczniki)
