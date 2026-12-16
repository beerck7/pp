stock = {"HDMI": 3, "USB": 2}

stock["HDMI"] = stock.get("HDMI", 0) + 2
stock["Ethernet"] = stock.get("Ethernet", 0) + 4

for nazwa, liczba in stock.items():
    print(nazwa, liczba)
