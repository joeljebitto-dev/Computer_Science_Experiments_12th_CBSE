# To write a python program to display the capitalized words, maximum length word in the text file
import string


def clean_word(word):
    return word.strip(string.punctuation)


def longest_words(words):
    if not words:
        return [], 0

    max_len = 0
    longest = []

    for word in words:
        if len(word) > max_len:
            max_len = len(word)
            longest = [word]
        elif len(word) == max_len:
            longest.append(word)

    return longest, max_len


def capitalized_words(words):
    cp = []

    for word in words:
        if word and word[0].isupper():
            cp.append(word)

    return cp


if __name__ == "__main__":
    with open("note.txt", "r") as fh:
        words = fh.read().split()

    words = [clean_word(word) for word in words]
    words = [word for word in words if word != ""]

    cp_words = capitalized_words(words)
    l_words, max_length = longest_words(words)

    if cp_words:
        print(f"Capitalized words ({len(cp_words)}): ", end="")
        print(", ".join(cp_words))
    else:
        print("Capitalized words (0): None")

    if l_words:
        print(f"Longest word length: {max_length}")
        print("Longest word(s):", ", ".join(l_words))
    else:
        print("Longest word length: 0")
        print("Longest word(s): None")
