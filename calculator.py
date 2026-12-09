def calculator():
    print("\n=== Interactive Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose operation (1-4): ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", num1 + num2)
        elif choice == "2":
            print("Result:", num1 - num2)
        elif choice == "3":
            print("Result:", num1 * num2)
        elif choice == "4":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
            else:
                print("Result:", num1 / num2)
        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid numbers.")


def unit_converter():
    print("\n=== Unit Converter ===")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")

    choice = input("Choose conversion (1-6): ")

    try:
        value = float(input("Enter value: "))

        if choice == "1":
            result = value * 0.621371
        elif choice == "2":
            result = value / 0.621371
        elif choice == "3":
            result = (value * 9 / 5) + 32
        elif choice == "4":
            result = (value - 32) * 5 / 9
        elif choice == "5":
            result = value * 2.20462
        elif choice == "6":
            result = value / 2.20462
        else:
            print("Invalid choice.")
            return

        print("Converted value:", round(result, 2))

    except ValueError:
        print("Please enter a valid number.")


def main():
    while True:
        print("\n===== Calculator & Unit Converter =====")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            print("Thank you for using the application!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

