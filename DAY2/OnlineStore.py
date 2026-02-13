Products=eval(input("Enter the dictionary"))

sort_by=input("Key/Price:").strip().upper()

if sort_by=='KEY':
    sorted_dict=dict(sorted(Products.items()))
elif sort_by=="PRICE":
    sorted_dict=dict(sorted(Products.items(),key=lambda item:item[1]))
else:
    sorted_dic=Products
    print("Invalid sort option")
print("Sorted Dictionary:",sorted_dict)    
