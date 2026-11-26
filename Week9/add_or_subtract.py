def add_or_subtract(odd_even, numbers):
    for i, value in enumerate(odd_even):
        if value % 2 == 0:
            numbers[i] += value
        else:
            numbers[i] -= value
    return numbers

numbers = [10, 10, 10]
result = add_or_subtract([2, 3, 4], numbers)
print("numbers:", numbers)               # [12, 7, 14]
print("same object:", result is numbers) # True