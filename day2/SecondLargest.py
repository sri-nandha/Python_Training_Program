a=int(input("enter"))
b=int(input("enter"))
c=int(input("enter"))
if(a>=b and a<=c) or (a<=b and a>=c):
    print(a)
elif(b>=a and b<=c) or (b<=a and b>=c):
    print(b)
else:
    print(c)