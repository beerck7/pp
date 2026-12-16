def normalize_name(name):
    return name.strip().lower()


print(repr(normalize_name(" CAMERA ")))
print(repr(normalize_name("\tMain Antenna\n")))
print(repr(normalize_name(" ")))
