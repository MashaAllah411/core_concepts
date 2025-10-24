 #LIST DATATYPE

arr=[1,2,3,4,4,5] 

arr.append(2)
print(arr)
print()#[1, 2, 3, 4, 4, 5, 2]

arr.extend([2,33,44,5])
print(arr)
print()#[1, 2, 3, 4, 4, 5, 2, 2, 33, 44, 5]

arr.pop()
print(arr)#It will remove the last item from the list or we can give index to remove the particular item
print()#[1, 2, 3, 4, 4, 5, 2, 2, 33, 44]

arr.remove(33)
print(arr)#It removes the 33 number from the list
print()#[1, 2, 3, 4, 4, 5, 2, 2, 44]
#Note if the value not found in the list it will raise exception of VALUEERRO so try to write in try except block.

arr2=arr.index(4,1,len(arr))#Item to be searched for, starting index, ending index
print(arr2)
print()#3

arr.clear()
print(arr)#So it will literally clear the items in the list and return an empty list
print()#[]
#-----------------------------------------------------------------------

#Insert 

arr.insert(2,-11)
print(arr)
print()#[1, 2, -11, 3, 4, 4, 5, 2, 2, 33, 44]

arr.insert(-100,"hai")
print(arr)
print()#['hai', 1, 2, -11, 3, 4, 4, 5, 2, 2, 33, 44]

arr.insert(100,"hai")
print(arr)
print()#['hai', 1, 2, -11, 3, 4, 4, 5, 2, 2, 33, 44, 'hai']

#-----------------------------------------------------------------------
#Copy

temp1=["hai","hello"]
temp2=temp1.copy()#stores in differnt memory location
print(temp1 is temp2)

#-----------------------------------------------------------------------


#count,sort,sorted,reverse,sum,max,min


