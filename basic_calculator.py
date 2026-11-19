print(" demo calculator")

# get user input
numberOne = int(input("enter the first number: "))
operator = input("enter the operator {+, -, *, /}:")
numberTwo = int(input("enter the second number: "))
"""
syntax: 
    match epression:
    case x:
        code Block
    case y:
        code Blocking
    case z:
        code block 
"""
print("result: ")
match operator:
    case "+":
        print(numberOne + numberTwo)
    case "-":
            print(numberOne - numberTwo)
    case "*":
            print(numberOne * numberTwo)
    case "/":
        if numberTwo == 0:
            print("error: division by zero is not a allowed.")
        else:
             print(numberOne / numberTwo)
    case _: #defause case, using underscore (_) as a wildcard
          print("invalid operator")

print("--------------------")
        