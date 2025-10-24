   #STRING DATATYPE

char="i love python"

print(type(char))
print()#<class 'str>

print(char.lower())
print()#i love python

print(char.upper())
print()#I LOVE PYTHON

print(char.isupper())
print()#False

print(char.islower())
print()#True

print(char.isdigit())
print()#False

print(char.isalpha())#If an String contains Space means it will return as False
print()#False

print(char.isalnum())
print()#False

print(char.title())
print()#I Love Python

print(char.casefold())
print()#I Love Python

print(char.capitalize())
print()#I love python

print(char.find("p"))#it will find the return the index value
print()#7

print(char.replace("love","like"))
print()#i like python 

print(",".join(x for x in char))#I am just showing u can loop like this
print()#i, ,l,o,v,e, ,p,y,t,h,o,n

print(char.count("o"))
print()#2
#-------------------------------------------------------------------------

#Strip 
char2=" #Hello "
print(char2.strip())#remove the front and last space
print()##Hello

print(char2.strip(" #"))
print()#Hello

print(char2.lstrip())#To remove Space from left side
print()##Hello

print(char2.rstrip())#To remove Space from right side
print()# #Hello

#-------------------------------------------------------------------------

#Split

print(char.split())#converts the string into splited items of list
print()#['i', 'love', 'python']

char3="one two three four five"

print(char3.split(" ",2))
print()#['one', 'two', 'three four five']

#-------------------------------------------------------------------------

temp1="mashaa"
temp2="mas"

print(temp1.startswith(temp2))#True
print(temp1.endswith(temp2))#False

#-------------------------------------------------------------------------


