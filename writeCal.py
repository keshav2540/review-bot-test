def calculator():
    print("--- Simple Calculator ---")
    print("Operations: +, -, *, /")
    print("Type 'q' as the operation to quit.\n")

    while True:
        operation = input("Enter operation (+, -, *, / or q to quit): ").strip()

        if operation.lower() == 'q':
            print("Goodbye!")
            break

        if operation not in ('+', '-', '*', '/'):
            print("Invalid operation. Please choose +, -, *, or /.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
            continue

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero.\n")
                continue
            result = num1 / num2

        # Print integer if the result has no decimal value, otherwise print float
        if result.is_integer():
            print(f"Result: {int(result)}\n")
        else:
            print(f"Result: {result}\n")

if __name__ == "__main__":
    calculator()
