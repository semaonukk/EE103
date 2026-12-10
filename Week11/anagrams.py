# Task 8(a)
def letter_counts(word):
    word = word.lower()
    word = word.replace(" ", "")
    result = {}

    for i in word:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result


# Task 8(b)
def is_anagram(word1, word2):
    return letter_counts(word1) == letter_counts(word2)


print(letter_counts("circuit"))
print(is_anagram("listen", "silent"))
print(is_anagram("python", "typhoon"))