L = []

L.append(2)
L.append('a')
L.append(4)
L.append([1,2])

print(L)
print(len(L))
print(L[0])

print(L[1:3])
print(L[3][0])  # 1
print(L[3][1])  # 2

L_2 = [2,'a'] + [5,6 , [7,8]]
print(L_2)