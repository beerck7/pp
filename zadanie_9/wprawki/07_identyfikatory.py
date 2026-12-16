def is_valid_module_id(module_id):
    if len(module_id) != 6:
        return False
    if not module_id.startswith("MOD-"):
        return False
    if module_id[4] not in "0123456789":
        return False
    if module_id[5] not in "0123456789":
        return False
    return True


with open("module_ids.txt", "r", encoding="utf-8") as plik:
    numer = 0
    for linia in plik:
        numer += 1
        linia = linia.strip()
        if linia == "":
            continue
        if not is_valid_module_id(linia):
            print(f"Wiersz {numer}: {linia}")
