number=int(input("Enter number: "))
if number%3==0 and number%5==0:
    print(f"Your number is {number} and it is divisible by 3 and 5")
elif number%3==0:
    print(f"Your number is {number} and it is divisible by 3")
elif number%5==0:
    print(f"Your number is {number} and it is divisible by 5")
else:
    print(f"Your number is {number} and it is not divisible by 3 or 5") 