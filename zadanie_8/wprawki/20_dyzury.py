event_log = [
    ("A", "router", "FAIL"),
    ("A", "camera", "OK"),
    ("A", "router", "FAIL"),
    ("B", "router", "OK"),
    ("B", "router", "FAIL"),
    ("B", "camera", "FAIL"),
]

odczyty = {}
awarie = {}
awarie_a = set()
awarie_b = set()

for dyzur, urzadzenie, status in event_log:
    odczyty[urzadzenie] = odczyty.get(urzadzenie, 0) + 1
    if status == "FAIL":
        awarie[urzadzenie] = awarie.get(urzadzenie, 0) + 1
        if dyzur == "A":
            awarie_a.add(urzadzenie)
        if dyzur == "B":
            awarie_b.add(urzadzenie)

for urzadzenie, liczba in odczyty.items():
    if awarie.get(urzadzenie, 0) == 1:
        print(f"{urzadzenie}: {liczba} readings, 1 failure")
    else:
        print(f"{urzadzenie}: {liczba} readings, {awarie.get(urzadzenie, 0)} failures")

print("Awaria na obu dyzurach:")
for urzadzenie in odczyty:
    if urzadzenie in awarie_a and urzadzenie in awarie_b:
        print(urzadzenie)
