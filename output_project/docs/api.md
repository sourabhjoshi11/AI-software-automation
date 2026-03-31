```markdown
# Calculator API Documentation
## Introduction
The Calculator API is a simple API that provides basic arithmetic operations for multiplication and division.

## Endpoints
### Multiply
#### Description
Multiplies two numbers.

#### Request
* Method: `multiply`
* Parameters:
	+ `num1` (float): The first number.
	+ `num2` (float): The second number.

#### Response
* `result` (float): The product of `num1` and `num2`.

#### Example
```python
# Request
calculator.multiply(5, 3)

# Response
15
```

### Divide
#### Description
Divides the first number by the second number.

#### Request
* Method: `divide`
* Parameters:
	+ `num1` (float): The dividend.
	+ `num2` (float): The divisor.

#### Response
* `result` (float): The quotient of `num1` and `num2`.

#### Example
```python
# Request
calculator.divide(10, 2)

# Response
5.0
```

## Error Handling
The API raises the following exceptions:
* `ZeroDivisionError`: If the divisor is zero.
* `TypeError`: If the input is not a number.

## Usage
To use the Calculator API, create an instance of the `Calculator` class and call the desired method.
```python
from calculator import Calculator

calculator = Calculator()
result = calculator.multiply(5, 3)
print(result)  # Output: 15
```