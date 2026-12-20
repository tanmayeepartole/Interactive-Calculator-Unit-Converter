# Project 01: Interactive Calculator & Unit Converter

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculator():
    a = get_number("Enter first number: ")
    operator = input("Choose operation (+, -, *, /): ").strip()
    b = get_number("Enter second number: ")

    if operator == "+":
        print("Result:", a + b)
    elif operator == "-":
        print("Result:", a - b)
    elif operator == "*":
        print("Result:", a * b)
    elif operator == "/":
        if b == 0:
            print("Error: cannot divide by zero.")
        else:
            print("Result:", a / b)
    else:
        print("Invalid operator.")

def unit_converter():
    print("\n1. Kilometres to miles")
    print("2. Celsius to Fahrenheit")
    choice = input("Choose conversion: ").strip()
    value = get_number("Enter value: ")

    if choice == "1":
        print(f"{value} km = {value * 0.621371:.2f} miles")
    elif choice == "2":
        print(f"{value}°C = {(value * 9 / 5) + 32:.2f}°F")
    else:
        print("Invalid choice.")

def currency_converter():
    # Example rate only. Update this value using a current exchange rate.
    INR_PER_USD = 83.5
    print("\n1. INR to USD")
    print("2. USD to INR")
    choice = input("Choose conversion: ").strip()
    amount = get_number("Enter amount: ")

    if amount < 0:
        print("Amount cannot be negative.")
    elif choice == "1":
        print(f"₹{amount:.2f} = ${amount / INR_PER_USD:.2f}")
    elif choice == "2":
        print(f"${amount:.2f} = ₹{amount * INR_PER_USD:.2f}")
    else:
        print("Invalid choice.")

def main():
    while True:
        print("\n--- Calculator & Converter ---")
        print("1. Calculator")
        print("2. Unit converter")
        print("3. Currency converter (example rate)")
        print("4. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            currency_converter()
        elif choice == "4":
            print("Thank you for using the program!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
