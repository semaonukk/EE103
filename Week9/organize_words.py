def organize_words(sen):
    words = sen.split()
    alphabetical = sorted(words)
    reverse_alphabetical = words.copy()
    reverse_alphabetical.sort(reverse=True)
    reverse_appearance = words.copy()
    reverse_appearance.reverse()
    return alphabetical, reverse_alphabetical, reverse_appearance

print(organize_words("look at this photograph"))