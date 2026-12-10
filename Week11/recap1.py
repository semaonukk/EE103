
def passed(L):
    test = []
    for i in L:
        if i>=50:
            test.append(i)

    return test

def passed_comprehension(L):
    result = [i for i in L if i>=50]
    return result

def curve(L, bonus=5):
    result = [min(i+bonus, 100) for i in L ]
    return result

grades = [45, 78, 92, 33, 60, 85, 51, 99]

print(passed(grades))
print(passed_comprehension(grades))
print(curve(grades))