def sum(params):
    result = 0
    for value in params:
        if isinstance(value, bool):
            raise ValueError("Value can not be Boolean")
        result += value
    return  result