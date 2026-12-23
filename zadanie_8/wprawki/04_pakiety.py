total_late = 0

for i in range(1, 6):
    czas = int(input(f"Podaj czas pakietu {i}: "))
    if czas > 100:
        print(f"Late packet: {i}")
        total_late += 1

print(f"Total late packets: {total_late}")
