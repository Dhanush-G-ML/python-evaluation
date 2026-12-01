def grade(score):
    valid=[]

    for i in score:
        try:
            if i>=0 and i<=100:
                valid.append(i)
                if i>=90:
                    print(f"{i} : A")
                elif i>=80 and i<90: 
                    print(f"{i} : B")
                elif i>=70 and i<80:
                    print(f"{i} : C")
                elif i>=60 and i<70:
                    print(f"{i} : D")
                elif i<60:
                    print(f"{i} : F")
        except Exception as e:
            print("Invalid input")

    avg = sum(valid)/len(valid)
    print(f"Average score: {avg}")

def main():
    score = [95, 82, 67, 45, 100, -5, "abc", 73]
    grade(score)

if __name__ == "__main__":
    main()