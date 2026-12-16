equipment = [
    ("laptop", "IN REPAIR"),
    ("projector", "READY"),
    ("router", "READY"),
    ("printer", "RECEIVED"),
]

for nazwa, status in equipment:
    if status == "READY":
        print(nazwa)
