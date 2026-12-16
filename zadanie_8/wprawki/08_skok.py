dane = [[18, 19, 24, 21, 25], [25, 21, 18], [20]]

for lista in dane:
    max_wzrost = 0
    pomiar_l = 0
    pomiar_r = 0

    for i in range(0, len(lista) - 1):
        wzrost = lista[i + 1] - lista[i]
        if wzrost > max_wzrost:
            max_wzrost = wzrost
            pomiar_l = lista[i]
            pomiar_r = lista[i + 1]

    if max_wzrost == 0:
        print("No increase")
    else:
        print(f"Najwiekszy wzrost: {max_wzrost}, z {pomiar_l} do {pomiar_r}")
