# T02-E02 - Grade calculator
#
# Read one line containing several scores separated by spaces. Write `grade(score)`: 90 and above is `A`, 80 to 89 `B`, 70 to 79 `C`, 60 to 69 `D`, below 60 `F`. A token is valid only if it is a whole number from 0 to 100; anything else (for example `-5`, `abc`, `4.5`, `101`) is printed as `<token>: invalid` and is excluded from the average. Print `<score>: <grade>` for valid scores, then `Average of valid scores: <value>` with one decimal, or `No valid scores` when there are none.

def grade(score):

    valid=[]
    for i in score:
        try:
            if i>=0 and i<=100:
                valid.append(i)
                if i>=90:
                    print(f"{i}: A")
                elif i>=80 and i<=89:
                    print(f"{i}: B")
                elif i>=70 and i<=79:
                    print(f"{i}: C")
                elif i>=60 and i<=69:
                    print(f"{i}: D")
                elif i<60:
                    print(f"{i}: F")
        except TypeError:
            print(f"{i}: invalid")

    avg = sum(valid)/len(valid)
    print(f"Average of valid scores: {avg}" )

def main():
    scores= [95,82, 67, 45, 100, -5, 'abc', 73]
    grade(scores)

if __name__ == '__main__':
    main()