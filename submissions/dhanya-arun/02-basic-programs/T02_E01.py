# T02-E01 - FizzBuzz
#
# Read a whole number `n` (one line, no prompt text). Write a function `fizzbuzz(n)` that returns a list of strings for the numbers 1 to `n`: `"Fizz"` for multiples of 3, `"Buzz"` for multiples of 5, `"FizzBuzz"` for multiples of both, otherwise the number itself as text. Print one item per line.

def fizzbuzz(n):
    for i in range(0, n+1):
        if i%3==0 and i%5==0:
            print("FizzBuzz")
        elif i%3==0:
            print("Fizz")
        elif i%5==0:
            print("Buzz")
        else:
            print(i)

def main():
    n = int(input())
    fizzbuzz(n)

if __name__ == '__main__':
    main()