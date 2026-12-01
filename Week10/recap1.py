full_name = input("Enter your full name: ")
student_id = input("enter your student ID: ")
instructor = (full_name, student_id)

read_full_name = instructor[0]

list_full_name = read_full_name.split()
print(list_full_name)
full_name_sorted = sorted(list_full_name)
print(full_name_sorted)

list_full_name.reverse()
print(" ".join(list_full_name))


print("Instructor:", instructor)
print("Sorted name:", full_name_sorted)
print("Reversed name:", " ".join(list_full_name))


