```markdown
# Calculator Usage
## Introduction
The calculator project provides a simple command-line calculator that can perform multiplication and division operations.

## Getting Started
To use the calculator, navigate to the project directory and run the `calculator.py` script.

## Available Operations
The calculator supports the following operations:

* Multiplication: `multiply` or `*`
* Division: `divide` or `/`

## Usage Examples
### Multiplication
To multiply two numbers, use the `multiply` or `*` operator:
```bash
$ python calculator.py multiply 2 3
Result: 6
```
Alternatively, you can use the `*` operator:
```bash
$ python calculator.py * 2 3
Result: 6
```
### Division
To divide two numbers, use the `divide` or `/` operator:
```bash
$ python calculator.py divide 6 2
Result: 3.0
```
Alternatively, you can use the `/` operator:
```bash
$ python calculator.py / 6 2
Result: 3.0
```
## Error Handling
The calculator will handle the following error cases:

* Invalid operation: If an invalid operation is specified, the calculator will display an error message.
* Division by zero: If the user attempts to divide by zero, the calculator will display an error message.

## Running Tests
To run the tests, execute the `tests.py` script:
```bash
$ python tests.py
```