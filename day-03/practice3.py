#  hii this is Hamza 
#  this program is for practice of python and this is the  program of day 3 and today we are dicussing about conditonal statements.
number=int(input("Enter your number: "))
if number>0 or number==0:
    print(f"Your number is positive {number}")
elif number<0:
    print(f"Your number is negative {number}")
elif number%2==0 or number>0:
    print(f"Your number is even {number}")
elif number%2!=0 :
    print(f"Your number is odd {number}")
else:
    print("Your number is not valid")