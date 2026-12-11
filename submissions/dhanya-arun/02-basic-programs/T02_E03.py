# T02-E03 - Temperature table
#
# Print a table of temperatures from -20 to 40 degrees Celsius in steps of 10. Write `c_to_f(c)` and `c_to_k(c)` (Kelvin = Celsius + 273.15). Each row has Celsius right-aligned in width 5, Fahrenheit right-aligned in width 9 with one decimal, Kelvin right-aligned in width 9 with two decimals. Print a header row with the column names `C`, `F`, `K` using the same widths.

def c_to_f(c):
    return (c * 9 / 5) + 32

def c_to_k(c):
    return c + 273.15
 
print(f"{'C':>5}{'F':>9}{'K':>9}")

for c in range(-20, 41, 10):
    print(f"{c:>5}{c_to_f(c):>9.1f}{c_to_k(c):>9.2f}")