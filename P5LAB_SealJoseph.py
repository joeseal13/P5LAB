# Joseph Seal
# 04/26/2026
# P5LAB
# Self-checkout simulator that calculates and displays change using functions

import random

# Function to calculate and display change
def disperse_change(change):
    # Convert to cents to avoid float issues
    cents = int(round(change * 100))

    dollars = cents // 100
    cents = cents % 100

    quarters = cents // 25
    cents = cents % 25

    dimes = cents // 10
    cents = cents % 10

    nickels = cents // 5
    cents = cents % 5

    pennies = cents

    print("\nChange to be returned:")
    print(f"Dollars: {dollars}")
    print(f"Quarters: {quarters}")
    print(f"Dimes: {dimes}")
    print(f"Nickels: {nickels}")
    print(f"Pennies: {pennies}")


def main():
    # Generate random total owed
    total_owed = round(random.uniform(0.01, 100.00), 2)
    print(f"Total owed: ${total_owed}")

    # Get user input
    cash_given = float(input("Enter amount of cash you will put into the machine: $"))

    # Calculate change
    change = cash_given - total_owed

    # Validate input
    if change < 0:
        print("Not enough money provided.")
    else:
        print(f"Change owed: ${round(change, 2)}")
        disperse_change(change)


# Call main function
main()
