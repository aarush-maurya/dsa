def factorial(num :int) -> int:
    if num == 2:
        return 2
    else:
        return num*factorial(num-1)
#solved using recursion, though 