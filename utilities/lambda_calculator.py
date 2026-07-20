add = lambda a, b: a + b
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b
divide = lambda a, b: a / b if b != 0 else "Cannot divide by zero"

if __name__ == "__main__":
    print("Lambda Addition (10, 5):", add(10, 5))
    print("Lambda Subtraction (10, 5):", subtract(10, 5))
    print("Lambda Multiplication (10, 5):", multiply(10, 5))
    print("Lambda Division (10, 5):", divide(10, 5))