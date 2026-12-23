dane = [
    [("Amy", 5), ("Alex", 8), ("Amy", 4), ("Sam", 3), ("Alex", 1)],
    [],
]

for rounds in dane:
    wyniki = {}
    for gracz, punkty in rounds:
        wyniki[gracz] = wyniki.get(gracz, 0) + punkty

    if len(wyniki) == 0:
        print("No results")
    else:
        for gracz, punkty in wyniki.items():
            print(gracz, punkty)

        najlepszy = 0
        for gracz, punkty in wyniki.items():
            if punkty > najlepszy:
                najlepszy = punkty

        print("Zwyciezcy:")
        for gracz, punkty in wyniki.items():
            if punkty == najlepszy:
                print(gracz)
    print()
