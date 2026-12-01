from functools import reduce
l = [11, 456, 789, 67, 89, 900, 902, 999]

def greater(a, b):
    if (a>b):
        return a
    return b

print(reduce(greater, l))