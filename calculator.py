def calculate(a, b, op, mode='dec'):
    if mode == 'hex':
        a = int(a, 16)
        b = int(b, 16)

    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        result = a // b
    elif op == '**':
        result = a ** b
    else:
        return "Invalid operator"

    if mode == 'hex':
        return hex(result)
    return result


mode = input("Mode (dec/hex): ")

if mode == 'hex':
    a = input("Enter first hex number: ")
    b = input("Enter second hex number: ")
else:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

op = input("Enter operator (+, -, *, /, **): ")

print("Result:", calculate(a, b, op, mode))
