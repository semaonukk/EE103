numbers = [3, 6, 9, 12, 15, 18]

# a) Even numbers
even_numbers = [x for x in numbers if x % 2 == 0]

# b) Squares of odd numbers
odd_squares = [x**2 for x in numbers if x % 2 != 0]

# c) Enumerate
for index, value in enumerate(numbers):
    print(index, value)

print("Even numbers:", even_numbers)
print("Odd squares:", odd_squares)