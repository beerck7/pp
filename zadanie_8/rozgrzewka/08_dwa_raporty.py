dyzur_a = ["probe", "antenna", "probe"]
dyzur_b = ["scanner", "probe", "scanner"]

zbior_a = set()
for modul in dyzur_a:
    zbior_a.add(modul)

zbior_b = set()
for modul in dyzur_b:
    zbior_b.add(modul)

print(f"Rozne moduly na dyzurze A: {len(zbior_a)}")

print("Na obu dyzurach:")
for modul in zbior_a:
    if modul in zbior_b:
        print(modul)
