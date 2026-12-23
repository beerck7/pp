readings = [
    (0, "A", 68),
    (1, "B", 72),
    (2, "A", 70),
    (3, "B", 75),
    (4, "A", 69),
]

zgloszone = []
for minuta, urzadzenie, temperatura in readings:
    if temperatura >= 70 and urzadzenie not in zgloszone:
        print(urzadzenie, minuta)
        zgloszone.append(urzadzenie)
