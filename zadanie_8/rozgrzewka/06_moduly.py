events = [
    (0, "antenna", "OK"),
    (3, "probe", "NONE"),
    (6, "antenna", "OK"),
    (9, "scanner", "NONE"),
]

for sekunda, modul, status in events:
    if status == "NONE":
        print(sekunda, modul)

events[1] = (4, "probe", "NONE")
print(events)

for sekunda, modul, status in events:
    if status == "NONE":
        print(sekunda, modul)
