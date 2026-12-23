records = [("Atlas", 25), ("Bridge", 40), ("Atlas", 35), ("Bridge", 20), ("Spark", 15)]
projects = {}

for nazwa, minuty in records:
    projects[nazwa] = projects.get(nazwa, 0) + minuty

for nazwa, minuty in projects.items():
    if minuty >= 60:
        print(nazwa, minuty)
