def is_prime(num :int) -> bool:
    for i in range(2, num):
        if num%i == 0:
            return False
    else:
        return True

def prime_counter(num:int) -> int:
    primes = []
    for i in range(2, num+1):
        if is_prime(i):
            primes.append(i)
    return len(primes)

