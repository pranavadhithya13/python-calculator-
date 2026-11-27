# Python Calculator
# My second GitHub project

def calculator():
    print("=== Python Calculator ===")
    print("Operations: +  -  *  /")
    print("Type 'q' to quit.")

    while True:
        first = input("\nEnter first number: ")

        if first.lower() == "q":
            print("Thanks for using my calculator!")
            break

        operation = input("Enter operation (+, -, *, /): ")
        second = input("Enter second number: ")

        try:
            num1 = float(first)
            num2 = float(second)

            if operation == "+":
                result = num1 + num2
            elif operation == "-":
                result = num1 - num2
            elif operation == "*":
                result = num1 * num2
            elif operation == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation. Try +, -, *, or /.")
                continue

            print("Result:", result)

        except ValueError:
            print("Invalid input. Please enter numbers.")


if __name__ == "__main__":
    calculator()