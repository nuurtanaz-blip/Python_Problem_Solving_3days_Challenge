product_ids = input("Enter the list of product IDs: ").split()

unique_ids = set(product_ids)#converting list to set

duplicates = set([x for x in product_ids if product_ids.count(x) > 1])

lost_ids = unique_ids - duplicates

print("Lost Product IDs:", lost_ids)
result=Initial_set-Duplicate_set  
print(result)

