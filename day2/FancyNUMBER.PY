num=input()
increasing=True
decreasing=Truefor i in range(len(num)-1):
for i in range (len(num)-1):
    #isincreasing
    if int(num[i+1])!=int(num[i])+1:
    increasing=False
    if int(num[i+1])!=int(num[i])-1:
    decreasing=False
if incresing:
    print("increasing fancy numbe")


