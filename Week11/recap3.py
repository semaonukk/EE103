def safe_int(text):
    try:
        n = int(text)
        return n
    except ValueError:
        print("invalid number:",text)
        return None

print(safe_int("42"))
print(safe_int("4.2"))
print(safe_int("abc"))

def parse_scores(text):
    result = []
    for i in text:
        n = safe_int(i)
        if n != None:
            result.append(n)

    return result

def average(L):
    try:
        return sum(L)/ len(L)
    except ZeroDivisionError:
        return 0.0


print(parse_scores(["90", "eighty", "75", "", "100"]))

print(average([10, 20, 30]))
print(average([]))
print(average([5]))
print(average([-10, 10]))