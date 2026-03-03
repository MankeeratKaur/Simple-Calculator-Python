# Simple Calculator Functions
#1 
def add(a,b):
    return a+b
#2
def subtract(a,b):
    return a-b
#3
def multiply(a,b):
    return a*b
#4
def divide(a,b):
    if b == 0:
        print("SYNTAX ERROR!!")
        return none
    else:
        return a/b
#5
def negate(a):
    return -a
#6
def percentage(a):
    return a/100
#7
def square(a):
    return a*a
#8
def square_root(a):
    if a < 0:
        print("SYNTAX ERROR!!")
        return None
    else:
        return a**0.5
#9
def power(a,b):
    return a**b

#Input from user
def options():
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Negate")
    print("6. Percentage")
    print("7. Square")
    print("8. Square Root")
    print("9. Power")

def input_choice():
    choice = int(input("Enter desired operation from 1-9:"))
    return choice
def input_values():
    a = float(input("Enter first number:"))
    b = float(input("Enter second number:"))
    return a,b
def input_single_value():
    a = float(input("Enter the number:"))
    return a

#EXECUTION
options()
choice = input_choice()

if choice in [1,2,3,4,9]:
    a,b = input_values()
    if choice == 1:
        print("RESULT:", add(a,b))
    elif choice == 2:
        print("RESULT:", subtract(a,b))
    elif choice == 3:
        print("RESULT:", multiply(a,b))
    elif choice == 4:
        result = divide(a,b)
        if result is not None:
            print("RESULT:", result)
    elif choice == 9:
        print("RESULT:", power(a,b))

elif choice in [5,6,7,8]:
    a = input_single_value()
    if choice == 5:
        print("RESULT:", negate(a))
    elif choice == 6:
        print("RESULT:", percentage(a))
    elif choice == 7:
        print("RESULT:", square(a))
    elif choice == 8:
        result = square_root(a)
        if result is not None:
            print("RESULT:", result)