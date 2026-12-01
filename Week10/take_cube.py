L= list(range(1,10))

def take_cube(L):
    result = []
    for n in L:
        if n % 2 == 0:
            result.append(n**3)
    return result

print(take_cube(L))
print(take_cube([2,3,1]))