def multiply_all(numbers):
    result = 1

    try:
        for n in numbers:
            result *= int(n)

        return result
    
    except(ValueError, TypeError):
        print("Invalid input!")
        return None

print(multiply_all([3,4,5,6]))
print(multiply_all(["3","4","hello","6"]))
print(multiply_all(["3", "4", "5", "6"]))

# task2:
print("******")
print("Task 2:")


def divide(a,b):
    try:
        return a/b

    except ZeroDivisionError:
        return float("inf")

print(divide(3,0))
print(divide(3,2))

#task3:

def print_half(L):
    for x in L:
        try:
            print(x/2)
        except Exception:
            print("Invalid input!")
            continue

print_half([2,4,6,8])
print_half([2,4,"hello",6,8])

print("******")

L1 = [4, 5, 6]
L2 = [1, "2", 3]


for a, b in zip(L1, L2):
    print(a,b)

print("******")
print("*********")

def pairwise_mult(L1, L2):
    for x in L1 + L2:
        assert isinstance(x, int), "All elements must be integers"

    result=[]

    for a, b in zip(L1, L2):
        if isinstance(a, str) or isinstance(b, str):
            raise ValueError("String values are not allowed!")

        result.append(a*b)

    return result


print(pairwise_mult(L1, L2))