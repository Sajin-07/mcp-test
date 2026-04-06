def format_result(operation, a, b, result):
    return f"{a} {operation} {b} = {result}"

def validate_number(value):
    try:
        return int(value)
    except ValueError:
        return None
