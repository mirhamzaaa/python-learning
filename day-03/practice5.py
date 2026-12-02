#  hello this is hamza from neelum valley and this is the program to check the marks of a student and print the grade of the student according to the marks...
marks=int(input("Enter your marks: "))
if marks>=90 and marks<=100:
    print(f"Your marks are {marks} and your grade is A+")   
elif marks>=80 and marks<90:
    print(f"Your marks are {marks} and your grade is A")
elif marks>=70 and marks<80:    
    print(f"Your marks are {marks} and your grade is B")
elif marks>=60 and marks<70:
    print(f"Your marks are {marks} and your grade is C")    
elif marks>=50 and marks<60:
    print(f"Your marks are {marks} and your grade is D")
else:
    print(f"your mrarks are below than our passing criteria and your failllll")