def arm(n):
    sum=0
    l=len(str(n))
    while n>0:
        rem=n%10
        sum+=rem**l
        n//=10
    return sum
n=int(input("Enter a number: "))
if n==arm(n):
    print(f"{n} is an Armstrong number")
else:
    print(f"{n} is not an Armstrong number")
        