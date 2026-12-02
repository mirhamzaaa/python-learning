# thsi is the program to check the temprature and print the temprature in celcius and also print if it is hot, warm, cool or cold
temprature = int(input("Enter the temprature in celcius: "))
if temprature > 30 :
    print("this temprature are above than 30 so it will be hot....")
elif temprature >20 :
    print(f"this tempratur is above than 20 so it will be waarm {temprature} celcius")
elif temprature < 20 :
    print(f"this tempratur is less than 20 so it will be cool {temprature} celcius")
elif temprature < 10 :
    print(f"this tempratur is less than 10 so it will be cold {temprature} celcius")
else:
    print(f"this tempratur is {temprature} celcius")