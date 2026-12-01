def divisible5(n):
    if(n%5 == 0):
        return True
    return False

a = [1, 2, 34, 45, 56, 67, 78, 89, 90]

f = list(filter(divisible5, a))
print(f)