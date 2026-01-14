# match case

# it used to handle multiple cases at a same time
# handle multiple operations at a same time

# syntax

# match choice:
#     case 1:
#     case 2:
#     case 3:
#     case_: deafult case

day=int(input("Enter A day ...."))
print(type(day))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
        
        # default case
    case _:    
        print("Invalid Day No....")
        
        # *********************************************************

number1=int(input("Enter NO 1:"))
number2=int(input("Enter No 2:"))

operator=input("Choose Any One of These : + , - , / , * , % , =")

match operator:
    case "+":
        print(f"Addition Is {number1} + {number2} = {number1+number2}")
    case "-":
        print(f"Subtraction Is {number1} - {number2} = {number1-number2}")
    case "/":
        print(f"Division Is {number1} / {number2} = {number1/number2}")
    case "*":
        print(f"Subtraction Is {number1} *{number2} = {number1*number2}")
    case "%":
        print(f"Mudulus Is {number1} % {number2} = {number1%number2}")
    case "//":
        print(f"Modulus Is {number1} // {number2} = {number1//number2}")
    case _:
        print("Choose valid Operation....")
    
        
        # **************************************************
day = input("Enter a day: ").lower()

if day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
    print(day, "is a Weekday")
elif day in ["saturday", "sunday"]:
    print(day, "is a Weekend")
else:
    print("Invalid day! Please enter a valid weekday name.")


        