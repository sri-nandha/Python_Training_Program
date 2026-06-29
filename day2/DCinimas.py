price=float(input("enter price:"))
numberofticket=int(input("enter the nmber of tickets:"))
category=int(input("enter 1 or 0:"))
amount=price*numberofticket
discount=0
#edge case
if numberofticket>15:
    discount+=20
if category==1:
    discount+=5
if discount>0:
    amount=amount-(amount*discount/100)
    #totalprice-discount
    if numberofticket>15 and category==1:
        print("discount aplied-1.maxticket and 2.student")
    elif numberofticket>15:
        print("maximum discount applied")
    else:
        print("student discount only")
else:
    print("no discount")
print("total amunt:",amount)