def eliminate_integers(L):
    return [n for n in L if type(n) != int]

L = [3, "hello", 2.5, 7, "Python", 4.2]
print(eliminate_integers(L))