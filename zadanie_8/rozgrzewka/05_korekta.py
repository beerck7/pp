dziennik = ["OK", "NONE", "BRAK", "OK"]

print(f"Pierwszy: {dziennik[0]}")
print(f"Ostatni: {dziennik[-1]}")
print(f"Liczba wpisow: {len(dziennik)}")

ile_none = 0
for status in dziennik:
    if status == "NONE":
        ile_none += 1
print(f"NONE przed korekta: {ile_none}")

dziennik[2] = "OK"
dziennik.append("NONE")
print(dziennik)

ile_none = 0
for status in dziennik:
    if status == "NONE":
        ile_none += 1
print(f"NONE po korekcie: {ile_none}")
