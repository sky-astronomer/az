import math
print("Welcome to my scientific claculator")
while True:
    print("What would you like to calculate? ")
    print("1. Power")
    print("2. cosine")
    print("3. sine")
    print("4. logarithm")
    print("5. square root")
    print("6. exit")
    user_input=int(input("please enter an option from the above: "))
    if user_input==1:
        num1=int(input("enter the base number: "))
        num2=int(input("enter the power: "))
        print("The answer is: ", math.pow(num1,num2))
    if user_input==2:
        angle=float(input("Enter the angle: "))
        print("The result is: ", math.cos(math.radians(angle)))
    if user_input==3:
        user=int(input("Enter the distance"))
        print("the results is: ", math.sin(math.radians(user)))
    if user_input==4:
            inp=int(input("Enter the number"))
            print("the results is: ", math.log(inp))
    if user_input==5:
                ser=int(input("Enter the number"))
                print("the results is: ", math.sqrt(ser))
    if user_input==6:
          print("You have pressed exit, therefore the calculator shall stop functioning")
          break