data = (10,20 ,(30,40),50,60)
print("length :", len(data))
print("positive indexing :", data[2][1])
print("negative indexing :", data[-3][1])

a, b = data[:2]

print("Before swapping: ", a,b)

a ,b = b,a

print("After swapping:", a,b)
