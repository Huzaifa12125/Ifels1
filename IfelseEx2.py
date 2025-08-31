#     program accept numerical value and decide whether it is positive, negative or zero

n = float(input("Enter a number: "))
if n > 0:
    print("Positive")
else:
    if n < 0:
        print("Negative")
    else:
        print("Zero")