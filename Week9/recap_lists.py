data = [5, 10, 15, 20, [9, 7], 25]

# a) Length
print("Length:", len(data))

# b) Append
data.append(30)

# c) Insert
data.insert(2, 12)

# d) Remove nested list
data.remove([9, 7])

# e) Replace first element
data[0] = 100

# f) Pop last element
removed = data.pop()

# g) Ascending and descending sort
ascending = data.copy()
ascending.sort()

descending = data.copy()
descending.sort(reverse=True)

print("Data:", data)
print("Removed:", removed)
print("Ascending:", ascending)
print("Descending:", descending)
