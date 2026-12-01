#remove odds
L = [1, 2, 3, 4, 5, 6, 7]

for i in L:
    if i % 2 != 0:
        L.remove(i)

def remove_odds(L):
    result = []
    for n in L:
        if n % 2 == 0:
            result.append(n)
    
    return result

L= list(range(1,100))
print(remove_odds(L))

def scale_list(L, coefficient):
    result = []
    for n in L:
        result.append(n * coefficient)
    return result
   

print(scale_list(L, 2))