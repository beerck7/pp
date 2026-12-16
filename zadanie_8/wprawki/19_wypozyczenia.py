stock = {"laptop": 2, "projector": 1}

transactions = [
    ("laptop", -1),
    ("projector", -1),
    ("projector", -1),
    ("laptop", 1),
]

for item, change in transactions:
    nowy_stan = stock[item] + change
    if nowy_stan < 0:
        print("Loan rejected")
    else:
        stock[item] = nowy_stan
    print(item, stock[item])

print(stock)
