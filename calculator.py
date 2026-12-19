def calculate(expression):
    try:
        # Replace calculator symbols with Python operators
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")

        # Calculate the expression
        result = eval(expression)

        return result

    except ZeroDivisionError:
        return "Cannot divide by zero"

    except:
        return "Error"


def percentage(value):
    try:
        return float(value) / 100
    except:
        return "Error"


def change_sign(value):
    try:
        return -float(value)
    except:
        return "Error"