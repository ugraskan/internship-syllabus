
def divisible_by_7_not_5():
    i = 2000
    results = []
    while (i <= 3200):
        if (i % 7 == 0) and (i % 5 != 0):
            results.append(str(i))
        i += 1
    return (",".join(results))
