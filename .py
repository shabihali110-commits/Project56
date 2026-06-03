def freq(value, d):
    count = 0

    for v in d.values():
        if v == value:
            count += 1

    return count


# Example dictionary
d = {
    "a": 2,
    "b": 3,
    "c": 2,
    "d": 5,
    "e": 2
}

value = 2

print("Frequency =", freq(value, d))