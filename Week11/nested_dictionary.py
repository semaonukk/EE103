lab = {
    "Ali": {"quiz": [7, 9, 8], "lab": [10, 9], "final": 72},
    "Ece": {"quiz": [10, 8, 9], "lab": [9, 10], "final": 88},
    "Mert": {"quiz": [5, 6, 7], "lab": [8, 7], "final": 54}
}


# Task 9
print(lab["Ece"]["quiz"][1])


# Task 10
def student_average(data, name, what):
    scores = data[name][what]
    return sum(scores) / len(scores)


print(student_average(lab, "Ali", "quiz"))


# Task 11
def class_average(data, what):
    scores = []

    for name in data:
        scores += data[name][what]

    return round(sum(scores) / len(scores), 2)


print(class_average(lab, "quiz"))


# Task 12
def add_student(data, name):
    if name in data:
        print("Student already exists")
    else:
        data[name] = {
            "quiz": [],
            "lab": [],
            "final": None
        }


add_student(lab, "Ayse")
print(lab)

add_student(lab, "Ali")


# Task 13
def final_report(data):
    result = {}

    for name in data:
        if data[name]["final"] is None:
            continue

        quiz_avg = student_average(data, name, "quiz")
        lab_avg = student_average(data, name, "lab")
        final = data[name]["final"]

        overall = (quiz_avg * 10 * 0.30
                   + lab_avg * 10 * 0.20
                   + final * 0.50)

        overall = round(overall, 1)

        if overall >= 85:
            letter = "A"
        elif overall >= 70:
            letter = "B"
        elif overall >= 55:
            letter = "C"
        else:
            letter = "F"

        result[name] = (overall, letter)

    return result


print(final_report(lab))