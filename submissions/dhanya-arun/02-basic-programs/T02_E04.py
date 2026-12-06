# T02-E04 - Prime check
#
# Write `is_prime(n)` (numbers below 2 are not prime) and `primes_up_to(limit)`. Read one line of numbers separated by spaces and print `<n> is prime` or `<n> is not prime` for each. Then print `Primes up to 50:` followed by the list, and `Count:` followed by how many there are.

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
 
nums = [29, 1, 49, 97, 0, 2]
 
for n in nums:
    print(is_prime(n))
 
primes = primes_up_to(50)

print("Count:", len(primes))
print("Primes up to 50:", primes)