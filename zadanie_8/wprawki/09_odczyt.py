odczyt = ("entrance", 12, True)

print(odczyt[0])

nazwa, minuta, powodzenie = odczyt

if powodzenie:
    print(minuta, nazwa, "OK")
else:
    print(minuta, nazwa, "ERROR")
