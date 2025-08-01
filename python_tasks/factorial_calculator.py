def factorial_calculator(n):
    result=1
    for i in range(1,n+1):
        result = result * i
    return result

def factorial_calculator_recursive(n):
    if (n!=0):
        return n*factorial_calculator_recursive(n-1)
    else:
        return 1