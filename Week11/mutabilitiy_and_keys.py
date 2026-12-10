# Task 14

a = {"x": 1}
b = a
c = a.copy()

a["x"] = 99

# Prediction:
# {'x': 99} {'x': 99} {'x': 1}
# b is an alias of a, while c is a shallow copy.

print(a, b, c)


# Task 15

d1 = {(1, 2): "tuple key"}
print(d1)

try:
    d2 = {[1, 2]: "list key"}
    print(d2)

except TypeError:
    print("Lists cannot be dictionary keys")

