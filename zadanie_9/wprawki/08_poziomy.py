def count_levels(path):
    liczniki = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    with open(path, "r", encoding="utf-8") as plik:
        for linia in plik:
            poziom = linia.strip().upper()
            if poziom in liczniki:
                liczniki[poziom] += 1
    return liczniki


print(count_levels("levels.txt"))
