def word_frequencies(text):
    text = text.lower()

    for i in ".,!?":
        text = text.replace(i, "")

    words = text.split()
    result = {}

    for i in words:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result


# Task 6
def most_frequent(freq):
    words = []
    count = max(freq.values())

    for key, value in freq.items():
        if value == count:
            words.append(key)

    return (words, count)


# Task 7
def words_at_least(freq, n):
    result = []

    for key, value in freq.items():
        if value >= n:
            result.append(key)

    return sorted(result)


text = "Engineering is about solving problems. Good engineers test their code, and good code solves problems. Test early, test often, and solve the problem!"

freq = word_frequencies(text)

print(freq["test"], freq["good"], freq["about"])
print(most_frequent(freq))
print(words_at_least(freq, 2))


