# Q8.Lets create a Simple Calculator that performs arithmetic operations. Create a function calculator(a,b,operation) that performs addition,substraction,multiplication,or division based on the operation parameters .
# [operation parameter can have values '+','-','*','/'].

def calculator(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"


# taking input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter the operator (+, -, *, /): ")

print(calculator(a, b, op))


