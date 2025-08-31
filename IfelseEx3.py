#     program accept a value and decide whether it is palindrome or not



value = (input("Enter any value: "))
if value == value[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")