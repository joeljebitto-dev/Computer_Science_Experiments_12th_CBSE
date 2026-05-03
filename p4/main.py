"""
To write a menu driven program code in Python and perform the following:

1. Insertion sort for the given list of numbers.
2. Bubble sort for the given list of numbers.
"""


def insertion_sort(nums: list[int]):
    for i in range(1, len(nums)):
        j = i
        v = nums[i]
        while j > 0 and nums[j - 1] > v:
            nums[j] = nums[j - 1]
            j -= 1
        nums[j] = v
    return nums


def bubble_sort(nums: list[int]):
    for i in range(len(nums)):
        for j in range(len(nums) - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums


def input_list():
    print("Enter Numbers Separated by a space")
    while True:
        try:
            arr = []
            nums_s = input("Enter The Numbers : ")
            b = ""
            for i in nums_s:
                if i == " " and b != "":
                    arr.append(int(b))
                    b = ""
                else:
                    b += i
            if b != "":
                arr.append(int(b))
            return arr
        except ValueError:
            print("\n enter valid values \n")


def pick_operation():
    print("** Pick The Type Of Sort **")
    print("1. Bubble Sort")
    print("2. Insertion Sort")
    while True:
        try:
            op = int(input("Enter Your Choice (1/2) : "))
            if op == 1 or op == 2:
                return op
            else:
                print("\n Enter From the options \n")
        except ValueError:
            print("\n Enter An Integer \n")


def main_menu():
    nums = input_list()
    op = pick_operation()
    if op == 1:
        print(f"Sorted Using Bubble Sort : {bubble_sort(nums)} ")
    elif op == 2:
        print(f"Sorted Using Insertion Sort : {insertion_sort(nums)}")


if __name__ == "__main__":
    main_menu()
