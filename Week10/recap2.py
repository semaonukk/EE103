import copy

L1 = ['Anna', 'Bell', ('age', 40), ['gender', 'female']]

L2 = L1                  # Aliasing
L3 = L1[:]               # Shallow copy
L4 = copy.deepcopy(L1)   # Deep copy

# Top-level modification
L1[0] = 'Maria'

# Nested-list modification
L1[3][1] = 'other'

print("L1:", L1)
print("L2:", L2)
print("L3:", L3)
print("L4:", L4)