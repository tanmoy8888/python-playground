number = int(input("Enter a number :: "))

if number > 0 :
    if number%2 ==0 :
        print("It is an even number")
    else:
        print("This is a odd number")
elif number < 0 :
    print("Number is negative.")
else:
    print("Please enter a valid number.")