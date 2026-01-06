"""Prompt for two numbers and print their sum."""

def read_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def main():
    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")
    total = first + second
    if total.is_integer():
        total = int(total)
    print(f"Sum: {total}")


if __name__ == "__main__":
    main()
