#a=[1,3,2,6,6,5,2,4,4,9,8]
#a.remove(8)
#a.append(10)
#a.sort()
#a.reverse()
#b=list(set(a))
#print(b)

#a=["apple","apple","banana","banana","mango","mango","goat","finish"]
#a.remove("apple")
#a.append("biscuit")
#a.sort()
#a.reverse()
#b=list(set(a))
#print(b)
#b=list(range(1,11))
#b=list(range(len(a)))
#print(b)

#replacement of element inside list

#a[index] = value
##print(a)

#n={"bread":50,"sugar":30,"milo":40}
#deleting bread from the dictionary
#del n ["bread"]
#updating the price of bread in the dictionary
#n["bread"]=70
#adding new data to the dictionary
#n["milk"]=80
#selecting an item from the dictionary
#print(n["bread"])

# to select the name of the item that the price is 50 in the dictionary
#You want to find the item whose price is 50.

#You need to loop through the dictionary:

#n={"bread":50,"sugar":30,"milo":40}
#for item, price in n.items():
#    if price == 50:
#        print(item)

#If there could be multiple items with price 50:
#[i for i, p in n.items() if p == 50]


#my_dict = {"name": "Inioluwa"}
#my_dict.update({"age": 15, "school": "High School"})
#print(my_dict)

#d = {}
#d["name"] = "Inioluwa"
#d["age"] = 15
#print(d)