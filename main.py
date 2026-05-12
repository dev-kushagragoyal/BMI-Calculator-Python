import time as t

weight = int(input("Enter your weight in Kgs: "))
print()


print("In which unit you know your height")
print()


print('''
    1 == Feet (ft') | Inch (in'') 
    2 == Inch (in'')  
    3 == Metre (m)
    4 == Centi metre (cm)
    5 == Millimeter (mm)
    ''')
print()


choice = int(input("Enter your choice : "))
print( )

if choice == 1:

    print("Please enter your height in FEET and INCHES only")
    print()

    feet = input("Enter your height in feet : ")
    print()

    inch = input("Enter your height in inch : ")
    print()

    metre_1 = float(feet) * 0.3048
    metre_2 = float(inch) * 0.0254

    final_metre = metre_1 + metre_2

elif choice == 2:

    print("Please enter your height in INCHES only")
    print()

    inch = input("Enter your height in inch : ")
    print()

    final_metre = float(inch) * 0.0254

elif choice == 3:

    print("Please enter your height in METERS only")
    print()

    metre = input("Enter your height in metre : ")
    print()

    final_metre = float(metre)

elif choice == 4:
    
    print("Please enter your height in CENTI METRES only")
    print()

    centimetre = input("Enter your height in centimetre : ")
    print()

    final_metre = float(centimetre) * 0.01

elif choice == 5:
    print("Please enter your height in MILI METRE  only")
    print()

    milimetre = input("Enter your height in milimetre : ")
    print()

    final_metre = float(milimetre) * 0.001

else:
    print("Wrong option selected")
    print()


metre_sqaure = final_metre * final_metre
Bmi = weight/metre_sqaure

print("Calculating results...")
print()
t.sleep(2)
print("Consider your BMI to 1 decimal place only")
print()
print("Your BMI is : ",Bmi)
print()


# Underweight
if Bmi < 18.5:

    print("You are underweight")
    print()

    t.sleep(2)
    print("Do you want suggestions : ")
    print()

    print('''
        1 == Yes
        2 == No
    ''')
    print()

    choice_1 = int(input("Enter your choice : "))
    print()

    if choice_1 == 1:
        print("Here are your suggestions...")
        print()
        t.sleep(2)

        print("1.Eat high fibre foods.")
        print()
        t.sleep(1)
        print("2.Eat regular meals.")
        print()
        t.sleep(1)
        print("3.Do not skip breakfast.")
        print()
        t.sleep(1)
        print("4.Do something healthy every day that makes you feel good.")
        print()
        t.sleep(1)
        print("5.Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()

    elif choice_1 == 2:
        print("Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()
    else:
        print("Wrong option selected")


# Healthy
elif  Bmi >= 18.5 and Bmi <= 24.9 :

    print("You are healthy")
    print()

    t.sleep(2)
    print("Do you want suggestions : ")
    print()

    print('''
        1 == Yes
        2 == No
    ''')
    print()

    choice_1 = int(input("Enter your choice : "))
    print()

    if choice_1 == 1:

        print("Here are your suggestions...")
        print()
        t.sleep(2)

        print("1.Be physically active every day.")
        print()
        t.sleep(1)
        print("2.Get enough sleep and eat breakfast.")
        print()
        t.sleep(1)
        print("3.Eat plenty of fruit and vegetable.")
        print()
        t.sleep(1)
        print("4.Do something healthy every day that makes you feel good.")
        print()
        t.sleep(1)
        print("5.Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()

    elif choice_1 == 2:
        print("Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()
    else:
        print("Wrong option selected")


# Overweight
elif Bmi >= 25.0 and Bmi<= 29.9:

    print("You are overweight")
    print()
    
    t.sleep(2)
    print("Do you want suggestions : ")
    print()

    print('''
        1 == Yes
        2 == No
    ''')
    print()

    choice_1 = int(input("Enter your choice : "))
    print()

    if choice_1 == 1:
        print("Here are your suggestions...")
        print()
        t.sleep(2)

        print("1.Drink water instead of soda or juice.")
        print()
        t.sleep(1)
        print("2.Get enough sleep and eat breakfast.")
        print()
        t.sleep(1)
        print("3.Eat regular meals.")
        print()
        t.sleep(1)
        print("4.Do something healthy every day that makes you feel good.")
        print()
        t.sleep(1)
        print("5.Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()

    elif choice_1 == 2:
        print("Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()
    else:
        print("Wrong option selected")


# Obese
elif Bmi >= 30.0:

    print("Your are obese")
    print()

    t.sleep(2)   
    print("Do you want suggestions : ")
    print()

    print('''
        1 == Yes
        2 == No
    ''')

    choice_1 = int(input("Enter your choice : "))
    print()

    if choice_1 == 1:
        print("Here are your suggestions...")
        print()
        t.sleep(2)

        print("1.Get more active.")
        print()
        t.sleep(1)
        print("2.Switch to low-fat (1 percent or less) milk, cheese, and yogurt.")
        print()
        t.sleep(1)
        print("3.Do Regular exercise.")
        print()
        t.sleep(1)
        print("4.Do something healthy every day that makes you feel good.")
        print()
        t.sleep(1)
        print("5.Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()

    elif choice_1 == 2:
        print("Keep smiling...")
        print()
        t.sleep(1)
        print("Thanks")
        print()
    else:
        print("Wrong option selected")


else:
    print("You enterd the wrong data")
