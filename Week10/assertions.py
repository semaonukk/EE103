def years_to_days(age_text):
    try:
        age= int(age_text)
    except ValueError:
        print("Invalid input!")
        return None

    assert age >= 0, "Age cannot be negative"

    return age * 365

print(years_to_days("20"))
print(years_to_days("-5"))
print(years_to_days("hello"))