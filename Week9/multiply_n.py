def multiply_n(L, n):
    for i in range(len(L)):
        L[i] *= n

Lin = [2, 3, 4]
returned = multiply_n(Lin, 3)
print("Lin:", Lin)                        # [6, 9, 12]
print("return:", returned)  