section("Task 9a - range and append")
L = [1, 2, 3, 4]
for i in range(len(L)):
    L.append(i)
    print("i =", i, "L =", L)


# TASK 9b: iterating directly over L while appending never ends.
# Safety: stop after six iterations instead of running an infinite loop.
section("Task 9b - mutation in for loop, safety bounded")
L = [1, 2, 3, 4]
i = 0
for e in L:
    L.append(i)
    print("iteration", i, "element:", e, "L:", L)
    i += 1
    if i >= 6:
        print("Stopped safely after 6 iterations (without break: infinite).")
        break


# TASK 9c: concatenation, extend, append
section("Task 9c - forming lists")
L1 = [2, 1, 3]
L2 = [4, 5, 6]
L3 = L1 + L2
print("L3:", L3)
L1.extend([0, 6])
print("L1 after extend:", L1)
L1.append([0, 6])
print("L1 after append:", L1)
L2.extend([[1, 2], [3, 4]])
print("L2 after extend:", L2)


# TASK 9d: L = L + L creates a new list; the for loop still iterates
# through the *original* 4-element list, resulting in 4 doublings.
section("Task 9d - rebinding inside loop")
L = [1, 2, 3, 4]
for e in L:
    L = L + L
    print("new length:", len(L))         # 8, 16, 32, 64


# TASK 9e: clear() keeps the list object, L2=[] rebinds its name.
section("Task 9e - object identity")
L1 = [4, 5, 6]
old_id_L1 = id(L1)
L1.append(8)
after_append_id_L1 = id(L1)
L1.clear()
after_clear_id_L1 = id(L1)
print("L1 ids unchanged:", old_id_L1 == after_append_id_L1 == after_clear_id_L1)

L2 = [4, 5, 6]
old_obj = L2  # keeps old list alive so identities stay distinguishable
old_id_L2 = id(L2)
L2.append(8)
L2 = []
print("L2 object replaced:", old_id_L2 != id(L2))
