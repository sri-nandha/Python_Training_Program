n=int(input("enter a numer"))
square=n*n #2025
digits=len(str(n))
right=square%(10**digits)#25
left=square//(10**digits)#20
if left+right==n:
    print("Keprikar Number")
else:
    print("Not Keprikar Number")

