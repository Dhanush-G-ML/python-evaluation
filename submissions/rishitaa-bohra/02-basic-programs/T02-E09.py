roman_values = {
    "M": 1000,
    "CM": 900,
    "D": 500,
    "CD": 400,
    "C": 100,
    "XC": 90,
    "L": 50,
    "XL": 40,
    "X": 10,
    "IX": 9,
    "V": 5,
    "IV": 4,
    "I": 1
}

def to_roman(n):
    if n>3999 or n<1:
        return "out of range"
    roman=""
    for s,v in roman_values.items():
        while n>=v:
            roman=roman+s
            n=n-v
    return roman
        

def from_roman(n):
    n=n.upper()
    num=0
    try:
        for i in range(len(n)-1):
            current_val=roman_values[n[i]]
            next_val=roman_values[n[i+1]]
            if current_val>=next_val:
                num=num+current_val
            else:
                num=num-current_val
        num=num+roman_values[n[-1]]
    except KeyError:
        return "Invalid Roman numeral"
    if num < 1 or num > 3999:
        return "Out of range"
    if to_roman(num) != n:
        return "Invalid Roman numeral"

    return num

print(to_roman(3000))
print(from_roman("MCMXCIV"))