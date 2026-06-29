a=int(input())
b=int(input())
c=int(input())
d=int(input())
if a>=b and a>=c and a>=d:
    print(a)
elif b>=c and b>=d:
    print(b)
elif c>=d:
    print(c)
else:
    print(d)