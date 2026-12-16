def sum_of_three(a, b, c):
    """Return the sum of three numbers."""
    return a + b + c


def main():
    print("Calculate the Sum of 3 Numbers")
    print("-" * 30)

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        num3 = float(input("Enter third number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    total = sum_of_three(num1, num2, num3)
    print(f"Sum: {num1} + {num2} + {num3} = {total}")


if __name__ == "__main__":
    main()
