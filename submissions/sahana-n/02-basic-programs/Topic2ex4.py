def is_prime(n):
 
    if n < 2:
        return f"{n} is not prime"
 
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return f"{n} is not prime"
 
    return f"{n} is prime"
 
 
def primes_up_to(limit):
    primes = []
 
    for n in range(2, limit + 1):
        if is_prime(n) == f"{n} is prime":
            primes.append(n)
 
    return primes
 
 
primes = primes_up_to(50)
 
print("Primes up to 50:", primes)
print("Count:", len(primes))
 
 
nums = [29, 1, 49, 97, 0, 2]
 
for n in nums:
    print(is_prime(n))
 