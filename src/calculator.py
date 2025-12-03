import operator

def calculate(expression):
    """
    This function takes a mathematical expression as a string and returns the result.
    """
    ops = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv
    }
    try:
        parts = []
        num_str = ""
        for char in expression:
            if char.isdigit() or char == '.':
                num_str += char
            elif char in ops:
                if num_str:
                    parts.append(float(num_str))
                    num_str = ""
                parts.append(char)
        if num_str:
            parts.append(float(num_str))

        if len(parts) != 3:
            raise ValueError("Invalid expression")

        num1, op, num2 = parts
        return ops[op](num1, num2)

    except (ValueError, ZeroDivisionError) as e:
        if isinstance(e, ZeroDivisionError):
            return float('inf')
        raise ValueError("Invalid expression") from e
    except Exception as e:
        raise ValueError("Invalid expression") from e
