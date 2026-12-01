while True:
    print("--- Calculator ---")
    print("1) Add \n2) Subtract \n3) Multiply \n4) Divide \n5) Quit")
    try:
        choice=int(input())
        if choice>5 or choice<1:
            raise ValueError
    except ValueError:
        print("Invalid choice")
        continue
    if choice==5:
        print("Goodbye")
        break 
    try:
        num1=int(input())
        num2=int(input()) #not taking this if num1 is not an int
        if choice==1:
            print("Result: "+str(num1+num2))
            continue
        if choice==2:
            print("Result: "+str(num1-num2))
            continue
        if choice==3:
            print("Result: "+str(num1*num2))
            continue
        if choice==4:
            print("Result: "+str(num1/num2))
            continue
    except ValueError:
        print("Not a number")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    
