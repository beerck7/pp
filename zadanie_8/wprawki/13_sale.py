rooms = {"A": 0, "B": 4, "C": 1}

room = input("Podaj nazwe sali: ")

if room not in rooms:
    print("Unknown room")
elif rooms[room] == 0:
    print("No seats available")
else:
    print(rooms[room])
