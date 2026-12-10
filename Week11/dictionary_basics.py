course_credits = {
    "EE103": 4,
    "MATH145": 5,
    "PHYS121": 4,
    "ENG101": 3
}

print(course_credits["EE103"])
print(course_credits["MATH145"])

course_credits["CHEM121"]=3
course_credits["ENG101"] = 4

del course_credits["PHYS121"]

print(course_credits)

print("EE103" in course_credits)
print("PHYS121" in course_credits)

#course = input("Enter a course code: ")
#if course in course_credits:
    #print(course_credits[course])

for key,value in course_credits.items():
    print(f"{key}: {value} credits")


print(sum(course_credits.values()))
