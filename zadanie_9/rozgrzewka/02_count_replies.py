def count_replies(events, module_name):
    received = 0
    missed = 0
    for module, status in events:
        if module == module_name:
            if status == "OK":
                received += 1
            elif status == "NO REPLY":
                missed += 1
    return (received, missed)


events = [
    ("probe", "NO REPLY"),
    ("antenna", "OK"),
    ("probe", "OK"),
    ("probe", "NO REPLY"),
]

print(count_replies(events, "probe"))
print(count_replies(events, "camera"))
print(count_replies([], "probe"))
