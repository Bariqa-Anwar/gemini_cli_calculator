import operator

def calculate(expression):
    """
    This function takes a mathematical expression as a string and returns the result.
    """
    ops = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
        '**': operator.pow
    }
    try:
        parts = []
        num_str = ""
        i = 0
        while i < len(expression):
            if expression[i].isdigit() or expression[i] == '.':
                num_str += expression[i]
                i += 1
            else:
                if num_str:
                    parts.append(float(num_str))
                    num_str = ""
                
                # Check for two-character operators first
                two_char_op = expression[i:i+2]
                if two_char_op in ops:
                    parts.append(two_char_op)
                    i += 2
                elif expression[i] in ops: # Check for single-character operators
                    parts.append(expression[i])
                    i += 1
                else:
                    raise ValueError("Invalid character in expression")
        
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
