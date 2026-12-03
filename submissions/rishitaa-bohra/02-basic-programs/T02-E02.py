def grade(score):
    total=0
    invalid_count=0
    for s in score:
        if s.isdigit():
            marks=int(s)
            if marks>=0 and marks<=100:
                if marks >= 90:
                    r="A"
                elif marks >= 80:
                    r="B"
                elif marks >= 70:
                    r="C"
                elif marks >= 60:
                    r="D"
                else:
                    r="F"
                total=total+marks
        else:
               r="invalid"
               invalid_count=invalid_count+1
        print(s,":",r)
    print("Average of valid scores: ",total/(len(score)-invalid_count))


l="95 82 67 45 100 -5 abc 73".split()
grade(l)