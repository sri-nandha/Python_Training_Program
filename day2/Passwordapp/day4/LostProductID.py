products=input('enter the list of product ID:').split()
all_ids=set(products)
duplicates=set()
for id in products:
    if products.count(id)>1:
        duplicates.add(id)
lost_ids=all_ids-duplicates
print("lost product ID:",lost_ids)