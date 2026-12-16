deposits = 0
total_points = 0

liczba = int(input("Podaj liczbe punktow: "))
while liczba != 0:
    deposits += 1
    total_points += liczba
    liczba = int(input("Podaj liczbe punktow: "))

print(f"Deposits: {deposits}")
print(f"Total points: {total_points}")
