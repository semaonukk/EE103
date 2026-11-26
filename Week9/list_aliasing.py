L1 = [1,2,3]
L2 = L1
L3 = L1[:]
L2[0]= 100
L3[1]=200
print("L1 =", L1)
print("L2 =", L2)
print("L3= ", L3)

print(L1 is L2)
print(L1 is L3)