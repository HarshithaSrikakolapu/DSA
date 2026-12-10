from math import sqrt
def brute(n):
    factors=[]
    for i in range(1,n+1):
        if n%i==0:
            factors.append(i)
    return factors

def better(n):
    factors=[]
    for i in range(1,n//2+1):
        if n%i==0:
            factors.append(i)
    factors.append(n)
    return factors

def optimal (n):
    factors=[]
    for i in range(1,int(sqrt(n))+1):
        if n%i==0 and i not in factors:
            factors.append(i)
            if i!=n//i and n//i not in factors:
                factors.append(n//i)
    return factors

n=int(input("Enter a number:"))
print(f"Brute Force:{brute(n)}")
print(f"Better:{better(n)}")
print(f"Optimal:{optimal(n)}")