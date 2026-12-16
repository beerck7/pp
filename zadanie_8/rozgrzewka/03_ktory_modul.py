for temperatura in [69, 70]:
    for odpowiada in [True, False]:
        if not odpowiada and temperatura >= 70:
            wynik = "Pilne"
        elif not odpowiada or temperatura >= 70:
            wynik = "Sprawdz"
        else:
            wynik = "W normie"

        if not odpowiada or temperatura >= 70:
            wynik2 = "Sprawdz"
        elif not odpowiada and temperatura >= 70:
            wynik2 = "Pilne"
        else:
            wynik2 = "W normie"

        print(f"{temperatura} {odpowiada}: {wynik} | najpierw or: {wynik2}")
