def count_above(readings, limit):
    ile = 0
    for pomiar in readings:
        if pomiar > limit:
            ile += 1
    return ile


print(count_above([18, 25, 30, 25, 32], 25))
print(count_above([], 25))
