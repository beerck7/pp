urzadzenia = [("A", 120, 90), ("B", 80, 85), ("C", 100, 100)]

for nazwa, przed, po in urzadzenia:
    if po < przed:
        print(nazwa, przed - po)
