def load_events(path):
    events = []
    with open(path, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            
            try:
                module, code = line.split(";")
                events.append((module.strip(), int(code.strip())))
            except ValueError:
                print(f"Invalid line {line_number}")
    return events