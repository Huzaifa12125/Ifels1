#    program accept numerical value and decide whether it is even or odd

n = float(input("Enter a number: "))
if n > 0 and n % 2 == 0:
    print("Even")
else:
    if n> 0 and n % 2 != 0:
        print("Odd")
    else:
        print("Invalid Input")