s=input("enter the string")
mid=len(s)//2
firstpart=s[ :mid]
secondpart=s[mid:]
#reverse
firstpart=s[:mid]
revfirstpart=firstpart[::-1]
revsecondpart=secondpart[::-1]
result=revfirstpart+revsecondpart
print(result)