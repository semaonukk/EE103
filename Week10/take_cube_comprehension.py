def take_cube(L):
    return [n**3 for n in L if n % 2 == 0]

print(take_cube([1, 2, 3, 4, 5, 6, 7, 8, 9]))