def average(readings):
    if not readings:
        return None
    return sum(readings) / len(readings)


def count_outside(readings, low, high):
    count = 0
    for reading in readings:
        if reading < low or reading > high:
            count += 1
    return count