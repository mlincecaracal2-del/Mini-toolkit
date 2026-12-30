#!/usr/bin/env python3
"""Mini Toolkit: a small command-line utility collection.

A beginner-friendly project containing unit conversion, temperature
conversion, and a basic calculator. Uses only the Python standard library.
"""

from __future__ import annotations


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length between mm, cm, m, and inches."""
    to_meters = {"mm": 0.001, "cm": 0.01, "m": 1.0, "in": 0.0254}
    source, target = from_unit.lower(), to_unit.lower()
    if source not in to_meters or target not in to_meters:
        raise ValueError("Units must be mm, cm, m, or in.")
    return value * to_meters[source] / to_meters[target]


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperatures between Celsius, Fahrenheit, and Kelvin."""
    source, target = from_unit.upper(), to_unit.upper()
    valid = {"C", "F", "K"}
    if source not in valid or target not in valid:
        raise ValueError("Units must be C, F, or K.")

    # Convert the input to Celsius first, then to the requested unit.
    if source == "C":
        celsius = value
    elif source == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero.")

    if target == "C":
        return celsius
    if target == "F":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def calculate(first: float, operator: str, second: float) -> float:
    """Perform one of the four basic arithmetic operations."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ValueError("Division by zero is not allowed.")
        return first / second
    raise ValueError("Operator must be +, -, *, or /.")


def read_number(prompt: str) -> float:
    """Read a number from the terminal with a friendly error message."""
    return float(input(prompt).strip())


def length_menu() -> None:
    value = read_number("Value: ")
    source = input("From unit (mm/cm/m/in): ").strip()
    target = input("To unit (mm/cm/m/in): ").strip()
    result = convert_length(value, source, target)
    print(f"Result: {result:.6g} {target}")


def temperature_menu() -> None:
    value = read_number("Temperature: ")
    source = input("From unit (C/F/K): ").strip()
    target = input("To unit (C/F/K): ").strip()
    result = convert_temperature(value, source, target)
    print(f"Result: {result:.6g} {target.upper()}")


def calculator_menu() -> None:
    first = read_number("First number: ")
    operator = input("Operation (+, -, *, /): ").strip()
    second = read_number("Second number: ")
    print(f"Result: {calculate(first, operator, second):.10g}")


def main() -> None:
    actions = {"1": ("Length converter", length_menu),
               "2": ("Temperature converter", temperature_menu),
               "3": ("Basic calculator", calculator_menu)}
    print("\nMini Toolkit")
    print("A small collection of practical Python utilities.\n")
    while True:
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("q. Quit")
        choice = input("\nChoose an option: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Please choose 1, 2, 3, or q.\n")
            continue
        try:
            action[1]()
        except ValueError as error:
            print(f"Input error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        print()


if __name__ == "__main__":
    main()
