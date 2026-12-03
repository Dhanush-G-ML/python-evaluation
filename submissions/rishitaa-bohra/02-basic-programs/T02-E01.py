def fizzbuzz(n):
    result=[]
    for i in range(n+1):
        op=i
        if i%3==0:
            op="Fizz"
        if i%5==0:
            op="Buzz"
            if i%3==0:
                op="FizzBizz"
        result.append(op)
    return result

n=int(input())
fizzbuzz(n)