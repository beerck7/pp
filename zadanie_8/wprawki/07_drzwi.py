dzienniki = [["CLOSED", "CLOSED", "OPEN", "CLOSED", "OPEN"], []]

for states in dzienniki:
    indeks = -1
    for i in range(0, len(states)):
        if states[i] == "OPEN":
            indeks = i
            break

    if indeks == -1:
        print("Door never opened")
    else:
        print(indeks)
