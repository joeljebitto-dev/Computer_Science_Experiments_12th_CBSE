"""
To write a menu driven program to perform the following

1.To count the numbers of given character in a string using user defined functions
2.To check weather the given string is a palindrome or not
"""


def choose_function():
    print("1. Count the number of a specific character in the given string.")
    print("2. Check whether the given string is a palindrome or not.\n")
    err_msg = "\nInvalid input. Please enter a number between 1 and 2.\n"
    while True:
        try:
            ch = int(input("enter your choice (1-2) : "))
            if ch == 1:
                return 1
            elif ch == 2:
                return 2
            else:
                print(err_msg)
        except ValueError:
            print(err_msg)


def is_palindrome(string):
    return string.lower() == string[::-1].lower()


def input_char():
    while True:
        ch = input("enter the character which must be counted : ")
        if len(ch) == 1:
            return ch
        else:
            print("Enter A Proper Value")


def count_char(string, char):
    c = 0
    for i in string:
        if i == char:
            c += 1
    return c


def main_menu():
    string = input("enter the string : ")
    operation = choose_function()
    if operation == 1:
        ch = input_char()
        print(
            f"the no of time '{ch}' present in '{string}' is {count_char(string, ch)}"
        )
    elif operation == 2:
        if is_palindrome(string):
            print(f"'{string}' is a palindrome")
        else:
            print(f"'{string}' is not a palindrome")


if __name__ == "__main__":
    main_menu()
