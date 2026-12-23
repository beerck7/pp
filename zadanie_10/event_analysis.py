def summarize_events(events):
    summary = {"INFO": 0, "WARNING": 0, "ERROR": 0, "UNKNOWN": 0}

    for module, code in events:
        match code:
            case 0:
                category = "INFO"
            case 1 | 2:
                category = "WARNING"
            case 3:
                category = "ERROR"
            case _:
                category = "UNKNOWN"
        summary[category] += 1

    return summary