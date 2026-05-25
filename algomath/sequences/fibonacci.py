def fibonnaci(value_range:int) -> list[int]:

    fib = []
    if value_range < 0 :
        raise ValueError("n must be non-negative")
    if value_range == 0:
        return [0]

    if value_range  == 1 :
        return [1]

    a,b = 0,1

    for i in range(value_range):
        if i ==0:
            fib.append(a)
        elif i ==1 :
            fib.append(b)
        else:
            next_value = a+b
            fib.append(next_value)
            a, b = b, next_value
    return fib
