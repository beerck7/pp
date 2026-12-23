sensor = [18, -1, 21, 99, 22, -1]
nowa_lista = []
rejected = 0

for i in range(0, len(sensor)):
    if sensor[i] >= 0 and sensor[i] <= 50:
        nowa_lista.append(sensor[i])
    else:
        rejected += 1

print(nowa_lista)
print(f"Rejected readings: {rejected}")
