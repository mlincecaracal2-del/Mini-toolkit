# Mini Toolkit

A beginner-friendly command-line collection of practical utilities written in Python. The project uses only the Python standard library, so no third-party packages are required.

## Features

- **Length converter:** convert between millimeters (`mm`), centimeters (`cm`), meters (`m`), and inches (`in`).
- **Temperature converter:** convert between Celsius (`C`), Fahrenheit (`F`), and Kelvin (`K`).
- **Basic calculator:** add, subtract, multiply, and divide.
- Input validation and clear error messages for invalid units, unsupported operations, division by zero, and temperatures below absolute zero.

## Requirements

- Python 3.9 or newer

## Run the project

```bash
python3 main.py
```

Follow the menu in the terminal and choose the utility you want to use.

## Example conversions

```python
from main import convert_length, convert_temperature, calculate

print(convert_length(25.4, "mm", "in"))       # 1.0
print(convert_temperature(0, "C", "F"))        # 32.0
print(calculate(12, "*", 3))                   # 36
```

## Project structure

```text
mini-toolkit/
├── main.py       # Application and reusable conversion/calculation functions
├── test_main.py  # Automated unit tests
├── README.md     # Project documentation
└── LICENSE       # MIT license
```

## Run tests

```bash
python3 -m unittest -v
```

## Why this project exists

Mini Toolkit is a small learning project that brings together useful everyday calculations in one simple program. It is designed to be easy to understand, extend, and reuse in other Python projects.

## Possible future improvements

- Add area and volume conversions.
- Add a graphical user interface.
- Support more units and scientific calculations.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
