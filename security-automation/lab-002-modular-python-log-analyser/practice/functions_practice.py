def add_numbers(x, y):
    return x + y


def multiply_numbers(x, y):
    return x * y

def subtract_numbers(x, y):
    return x - y

def divide_numbers(x, y):
    return x/y

def calculate_percentage(value, total):
    return (value/total)*100

addition = add_numbers(10, 5)

multiplication = multiply_numbers(addition, 2)

subtraction = subtract_numbers(multiplication, 10)

division = divide_numbers(multiplication, 6)

percentage = calculate_percentage(35,250)
print("Addition:", addition)
print("Multiplication:", multiplication)
print("Subtraction:", subtraction)
print("Division:", division)
print(f"Failed authentication attempts: {percentage:.2f}%")
