# To read a text file and display the number of vowels, consonants, uppercase, lowercase characters in the file

fh = open("note.txt", "r")
text = fh.read()
vowels = consonants = upper = lower = 0
for i in text:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
    if i.lower() in ["a", "e", "i", "o", "u"]:
        vowels += 1
    elif i.isalpha():
        consonants += 1
print("The total no of upper case letters is ", upper)
print("The total no of lower case letters is ", lower)
print("The total no of vowels is ", vowels)
print("The total no of consonants is ", consonants)
fh.close()
