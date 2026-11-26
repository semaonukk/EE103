def analyze_numbers(L):
    length = len(L)
    total = sum(L)
    squares = [x**2 for x in L]

    return length, total, squares

result = analyze_numbers([2,3,4])
print(result)

count, total, squared = analyze_numbers([2,3,4])

print("count: ",count)
print("total :", total)
print("squares: ", squared)