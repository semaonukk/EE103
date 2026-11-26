L = [4, 2, 7]
new_sorted = sorted(L)
print("after sorted(L), L:", L)          # [4, 2, 7]
print("new_sorted:", new_sorted)         # [2, 4, 7]
L.sort()
print("after L.sort():", L)              # [2, 4, 7]
L.reverse()
print("after L.reverse():", L)           # [7, 4, 2]
