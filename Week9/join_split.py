L = ['a', 'b', 'c']
print("4b:", ''.join(L))                   # abc
print("4c:", '_'.join(L))                  # a_b_c
L = [1, 2, 3]
try:
    print(''.join(L))
except TypeError as exc:
    print("4e expected TypeError:", exc)
greet_anna = 'Hello Anna'
parts = greet_anna.split()
print("4g:", parts)                       # ['Hello', 'Anna']
print("4h:", ' '.join(parts))              # Hello Anna