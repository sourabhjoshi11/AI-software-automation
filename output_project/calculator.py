
class Calculator:
    def multiply(self, num1: float, num2: float) -> float:
        """Return the product of two numbers."""
        return num1 * num2

    def divide(self, num1: float, num2: float) -> float:
        """Return the quotient of two numbers."""
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return num1 / num2


def main():
    calculator = Calculator()
    while True:
        print("Simple Calculator")
        print("1. Multiply")
        print("2. Divide")
        print("3. Quit")
        choice = input("Choose an operation: ")
        if choice == "1":
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            print(f"{num1} * {num2} = {calculator.multiply(num1, num2)}")
        elif choice == "2":
            num1 = float(input("Enter the dividend: "))
            num2 = float(input("Enter the divisor: "))
            try:
                print(f"{num1} / {num2} = {calculator.divide(num1, num2)}")
            except ZeroDivisionError as e:
                print(str(e))
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please choose a valid operation.")


if __name__ == "__main__":
    main()