def calculator(prompt):
    while True:
        num = input(prompt)
        if num.isdigit(): # if statement that tells only number or digits is allowed
            return int(num) # return
        print("ONLY NUMBERS ALLOWED")


def addition():
    print("-----ADDITION-----")
    num1 = calculator("enter first number: ")
    num2 = calculator("enter second number: ")
    print(f"= {num1 + num2}")

def subtraction():
    print("------SUBTRACTION-------")
    num1 = calculator("enter first number: ")
    num2 = calculator("enter second number: ")
    print(f"= {num1 - num2}")

def multiplication():
    print("-------MULTIPLICATION--------")
    num1 = calculator("enter first number: ")
    num2 = calculator("enter second number: ")
    print(f"=", num1 * num2) # can also use without braces

def division():
    print("---------DIVISION----------")
    num1 = calculator("enter first number: ")
    num2 = calculator("enter second number: ")
    
    try:
        print(f"=", num1 / num2)
    except ZeroDivisionError:
        print("can't be divided by 0")

while True:

    print("-------------CALCULATOR-------------")
    print("--------------ADDITION-------------")
    print("------------SUBTRACTION------------")
    print("-----------MULTIPLICATION---------")
    print("-------------DIVISION--------------")

    print("'q' or 'quit' to quit the program.")

    calcu = input("enter which of the operator you want to use: ").lower()
    if calcu == 'addition' or calcu == 'a':
        addition() # usage from the function addition
    elif calcu == 'subtraction' or calcu == 's':
        subtraction()
    elif calcu == 'multiplication' or calcu == 'm':
        multiplication()
    elif calcu == 'division' or calcu == 'd':
        division()
    elif calcu == 'q':
        break
    else:
        print("ERROR! not in the selection")





