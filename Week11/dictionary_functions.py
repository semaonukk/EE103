def get_credits(credits, courses):
    result = []
    for i in courses:
        if i in credits:
            result.append(credits[i])
        else:
            result.append(0)
    return result



credits = {"EE103": 4, "MATH145": 5, "PHYS121": 4, "ENG101": 3}

print(get_credits(credits, ["MATH145", "EE999", "EE103"]))

def invert_dict(d):
    result = {}

    for key, value in d.items():
        result[value]=key

    return result


def filter_by_value(d, minimum):
    result = {}
    for key, value in d.items():
        if value >= minimum:
            result[key]= value
        
    return result

print(filter_by_value(credits, 4))
print(credits)


def count_words_nested(words):
    result = {}
    for key in words:
        value = 0
        for i in words:
            if i == key:
                value+=1
            result[key]= value
                
        
    return result

def count_words(words):
    result = {}

    for i in words:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result
print(count_words(["apple", "banana", "apple", "apple", "banana"]))
print(count_words_nested(["apple", "banana", "apple", "apple", "banana"]))
            


