
# Project 1: Interactive Calculator & Unit Converter

def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# 1. Basic Calculator
def calculator():
    print("\n--- Basic Calculator ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose operation (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        print("Invalid choice! Try again.")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    else:
        if num2 == 0:
            print("Error! Cannot divide by zero.")
            return
        result = num1 / num2

    print("Result:", result)


# 2. Kilometer to Miles
def km_to_miles():
    print("\n--- Kilometer to Miles ---")
    km = get_number("Enter distance in kilometers: ")

    if km < 0:
        print("Distance cannot be negative.")
        return

    miles = km * 0.621371
    print("Distance in miles:", round(miles, 2))


# 3. Celsius to Fahrenheit
def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")
    celsius = get_number("Enter temperature in Celsius: ")

    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


# 4. Currency Converter (USD to INR)
def currency_converter():
    print("\n--- Currency Converter ---")
    usd = get_number("Enter amount in USD: ")

    if usd < 0:
        print("Amount cannot be negative.")
        return

    rate = get_number("Enter current USD to INR exchange rate: ")

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    inr = usd * rate
    print("Amount in INR: ₹", round(inr, 2))


# Main Menu
def main():
    while True:
        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("       & UNIT CONVERTER")
        print("================================")
        print("1. Basic Calculator")
        print("2. Kilometer to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Currency Converter (USD to INR)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            km_to_miles()

        elif choice == "3":
            celsius_to_fahrenheit()

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            print("Thank you for using our program!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()
