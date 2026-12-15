def safe_number(text):
    try:
        return float(text)
    except ValueError:
        print("Bad value:", text)
        return None

def clean(texts):
    number = [safe_number(i) for i in texts]
    result = [i for i in number if i is not None]
    return result


print(clean(["1.5","two","4","","0"]))