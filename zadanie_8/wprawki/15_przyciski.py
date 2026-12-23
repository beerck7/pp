dane = [
    ["help", "next", "help", "back", "next", "help"],
    ["help", "next", "help", "back", "next"],
]

for buttons in dane:
    counts = {}
    for button in buttons:
        counts[button] = counts.get(button, 0) + 1

    najwiecej = 0
    for button, liczba in counts.items():
        if liczba > najwiecej:
            najwiecej = liczba

    for button, liczba in counts.items():
        if liczba == najwiecej:
            print(button, liczba)
    print()
